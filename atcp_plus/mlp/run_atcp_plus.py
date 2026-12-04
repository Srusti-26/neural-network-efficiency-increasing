"""Run ATCP++ (and its ablations/controls) on top of the existing results.

Protocol (identical to run_experiment.py for the baselines):
  seed -> same train/test split, same dense model (verified against the saved
  baseline accuracy), same fine-tune budget (EPOCHS_FINETUNE epochs in TOTAL,
  Adam lr 1e-3). Existing results/<dataset>/combined_results.csv is READ ONLY.

  python run_atcp_plus.py --datasets titanic sonar --seeds 42 123
  python run_atcp_plus.py --dev --datasets titanic          # validation-split dev mode
"""
from __future__ import annotations

import argparse
import copy
import time

import numpy as np
import pandas as pd
import torch
from sklearn.model_selection import train_test_split
from torch.utils.data import DataLoader, TensorDataset

import os, sys
from pathlib import Path
REPO = Path(__file__).resolve().parents[2]            # repo root (contains src/)
sys.path.insert(0, str(REPO))
os.chdir(REPO)                                        # the repo's own loaders read data_*.csv relative to the root
OUT = Path(__file__).resolve().parent / "results"      # all new outputs live in atcp_plus/mlp/results

from src import config as cfg
from atcp_plus.mlp.method import DEV_METHODS, PLUS_METHODS, atcp_plus_prune, static_causal_scores
ALL_PLUS = {**PLUS_METHODS, **DEV_METHODS}
from src.causality import compute_neuron_output_causality
from atcp_plus.mlp.datasets_ext import get_loaders_ext as get_loaders, hidden_dims_for
from src.evaluation import compute_flops, evaluate_full
from src.model import MLP
from src.pruning import (compute_l1norm_importance, compute_magnitude_importance,
                         compute_random_importance, compute_taylor_importance,
                         prune_model, prune_model_layerwise)
from src.trainer import train, train_with_activation_logging

DEV_SEEDS = [1001, 1002, 1003, 1004, 1005]
PLUS_PCTS = [50, 70, 80, 90, 95, 98]
BASELINES_FRESH = ["magnitude", "magnitude_layerwise", "l1norm", "l1norm_layerwise",
                   "taylor", "taylor_layerwise", "random"]
# the same four importance baselines with THEIR validation-optimal fine-tune lr (x32), for a fair comparison
BASELINES_TUNED = ["magnitude@lr32", "magnitude_layerwise@lr32", "l1norm@lr32", "l1norm_layerwise@lr32",
                   "taylor@lr32", "taylor_layerwise@lr32"]
DEVICE = torch.device("cpu")


def cell_seed(seed: int, pct: int) -> None:
    torch.manual_seed(1_000_003 * seed + 101 * pct + 7)
    np.random.seed((seed * 1000 + pct) % (2**32 - 1))


def inner_split(train_loader, seed: int, val_frac: float = 0.2):
    X, y = train_loader.dataset.tensors
    Xtr, Xva, ytr, yva = train_test_split(X.numpy(), y.numpy(), test_size=val_frac,
                                          random_state=seed, stratify=y.numpy())
    mk = lambda a, b, sh: DataLoader(TensorDataset(torch.tensor(a), torch.tensor(b)),
                                     batch_size=cfg.BATCH_SIZE, shuffle=sh)
    return mk(Xtr, ytr, True), mk(Xva, yva, False)


def baseline_prune(method: str, model: MLP, pct: int, train_loader, seed: int):
    X, y = train_loader.dataset.tensors
    if method.startswith("magnitude"):
        imp = compute_magnitude_importance(model)
    elif method.startswith("l1norm"):
        imp = compute_l1norm_importance(model)
    elif method.startswith("taylor"):
        imp = compute_taylor_importance(model, X, y)
    elif method == "random":
        imp = compute_random_importance(model, np.random.default_rng(seed * 1000 + pct))
    else:
        raise ValueError(method)
    if method.endswith("_layerwise"):
        m, keep, _ = prune_model_layerwise(copy.deepcopy(model), pct, imp)
    else:
        m, keep = prune_model(copy.deepcopy(model), pct, imp)
    return m, keep


def run_dataset(ds: str, seeds, pcts, methods, include_baselines, dev: bool, out_rows: list, ft_list=None,
                skip_seeds=(), on_seed_done=None):
    ft_list = ft_list or [cfg.EPOCHS_FINETUNE]
    hidden = hidden_dims_for(ds)
    orig = cfg.RESULTS / ds                 # original study results (READ ONLY): baseline reproduction check, causality tables
    rdir = OUT / ds                         # new outputs
    rdir.mkdir(parents=True, exist_ok=True)
    cr = orig / "combined_results.csv"
    saved = None if dev else (pd.read_csv(cr) if cr.exists() else pd.DataFrame(columns=["method", "seed", "accuracy", "n_params"]))
    for seed in seeds:
        if seed in skip_seeds:
            continue
        t0 = time.time()
        cfg.set_seed(seed)
        train_loader, test_loader, i, o, _ = get_loaders(ds)
        if dev:
            train_loader, test_loader = inner_split(train_loader, seed)      # 'test' = validation
        model = MLP(i, hidden, o).to(DEVICE)
        tmp_csv = rdir / f"_act_tmp_{seed}.csv"
        rdir.mkdir(parents=True, exist_ok=True)
        hist = train_with_activation_logging(model, train_loader, test_loader, cfg.EPOCHS_BASELINE,
                                             DEVICE, log_csv_path=tmp_csv, max_log_steps=cfg.GRANGER_SAMPLE)
        base = evaluate_full(model, test_loader, DEVICE, label="baseline", method="baseline",
                             seed=seed, prune_pct=0, train_loss=hist["train_loss"][-1])
        base["flops"] = compute_flops(model)
        if dev:
            cdf = compute_neuron_output_causality(tmp_csv, max_lag=cfg.GRANGER_MAX_LAG,
                                                  save_path=rdir / f"_caus_tmp_{seed}.csv", adaptive_lag=True)
        else:
            rr = saved[(saved.method == "baseline") & (saved.seed == seed)]
            if len(rr):                                   # seed also used in the original study: cross-check the dense baseline
                ref = rr.iloc[0]
                if not (abs(ref["accuracy"] - base["accuracy"]) < 1e-9 and ref["n_params"] == base["n_params"]):
                    print(f"WARNING [{ds} seed {seed}]: dense baseline differs from the repo's saved result "
                          f"({base['accuracy']} vs {ref['accuracy']}); saved results may predate the current preprocessing", flush=True)
                cpath = orig / f"causality_seed{seed}.csv"
                cdf = pd.read_csv(cpath, index_col=0) if cpath.exists() else None      # only needed by the optional causal variant
            else:                                         # NEW confirmation seed: no causal table needed by final methods
                cdf = None
        tmp_csv.unlink(missing_ok=True)
        (rdir / f"_caus_tmp_{seed}.csv").unlink(missing_ok=True)
        causal = static_causal_scores(cdf, hidden) if cdf is not None else None
        base_row = {**base, "dataset": ds, "baseline_params": base["n_params"], "params_reduction_pct": 0.0}
        out_rows.append(base_row)

        for pct in pcts:
          for E in ft_list:
            for method in methods:
                cell_seed(seed, pct * 10 + E)
                if method in ALL_PLUS:
                    pm, info = atcp_plus_prune(model, pct, train_loader, DEVICE, ALL_PLUS[method],
                                               causal, E, cfg.LEARNING_RATE, seed=seed)
                    keep = info["keep_counts"]; tl = info["train_loss"]
                else:
                    base_name, _, lrtag = method.partition("@lr")        # e.g. "taylor_layerwise@lr4"
                    lr_mult = float(lrtag) if lrtag else 1.0
                    pm, kidx = baseline_prune(base_name, model, pct, train_loader, seed)
                    pm.to(DEVICE)
                    h = train(pm, train_loader, test_loader, E, DEVICE, lr=cfg.LEARNING_RATE * lr_mult)
                    keep = [len(k) for k in kidx]; tl = h["train_loss"][-1] if h["train_loss"] else float("nan")
                row = evaluate_full(pm, test_loader, DEVICE, label=f"{method}_{pct}", method=method,
                                    seed=seed, prune_pct=pct, train_loss=tl)
                row["flops"] = compute_flops(pm)
                row["dataset"] = ds
                row["ft_epochs"] = E
                row["baseline_params"] = base["n_params"]
                row["params_reduction_pct"] = round(100 * (1 - row["n_params"] / base["n_params"]), 2)
                for li, k in enumerate(keep):
                    row[f"keep_count_hidden_{li}"] = k
                out_rows.append(row)
        print(f"[{ds}] seed {seed} done in {time.time()-t0:.1f}s (baseline acc {base['accuracy']:.4f})", flush=True)
        if on_seed_done: on_seed_done()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--datasets", nargs="+", default=["titanic", "breast_cancer", "banknote", "sonar", "wine"])
    ap.add_argument("--seeds", nargs="+", type=int, default=None)
    ap.add_argument("--pcts", nargs="+", type=int, default=PLUS_PCTS)
    ap.add_argument("--methods", nargs="+", default=list(PLUS_METHODS))
    ap.add_argument("--no-baselines", action="store_true",
                    help="skip re-running baselines under the fresh-RNG protocol")
    ap.add_argument("--dev", action="store_true", help="validation-split dev mode (no test data)")
    ap.add_argument("--tag", default=None)
    ap.add_argument("--force", action="store_true", help="re-run datasets whose final result file already exists")
    ap.add_argument("--ft-epochs", nargs="+", type=int, default=None)
    a = ap.parse_args()

    seeds = a.seeds or (DEV_SEEDS if a.dev else cfg.SEEDS)
    methods = list(a.methods) + ([] if a.no_baselines else BASELINES_FRESH + BASELINES_TUNED)
    tag = a.tag or ("dev" if a.dev else "plus")
    for ds in a.datasets:
        rows: list[dict] = []
        out = OUT / ds / f"atcp_{tag}_results.csv"
        if out.exists() and not a.force:
            print(f"[{ds}] {out.name} exists -> skipping (use --force to redo)", flush=True); continue
        part = OUT / ds / f"atcp_{tag}_results.partial.csv"
        skip = set()
        if part.exists():                                   # resume: keep finished seeds, redo only the rest
            prev = pd.read_csv(part); rows = prev.to_dict("records")
            skip = set(prev[prev.method == "baseline"].seed.astype(int))
            print(f"[{ds}] resuming: {len(skip)} seeds already done", flush=True)
        save_partial = lambda: pd.DataFrame(rows).to_csv(part, index=False)
        run_dataset(ds, seeds, a.pcts, methods, not a.no_baselines, a.dev, rows, a.ft_epochs, skip, save_partial)
        pd.DataFrame(rows).to_csv(out, index=False)
        part.unlink(missing_ok=True)
        print("saved", out, flush=True)


if __name__ == "__main__":
    main()
