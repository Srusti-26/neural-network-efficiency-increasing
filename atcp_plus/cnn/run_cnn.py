#!/usr/bin/env python
"""ATCP++ CNN experiments.  Stages:  dense -> tune -> sweep   (then analyze_cnn.py, deploy_bench.py)

  python run_cnn.py dense --arch vgg16 --dataset cifar10 --seed 0
  python run_cnn.py tune  --arch vgg16 --dataset cifar10 --seed 0
  python run_cnn.py sweep --arch vgg16 --dataset cifar10 --tier quick
Everything is resumable: re-running a stage skips finished work (results are appended to CSV / JSON after every run).
Protocol rules (do not change): test split is used ONLY for final numbers; learning rates are chosen on the validation split;
the ATCP++ hyper-parameters (ridge=1e-3, floor=8%, selection=qrw) are frozen and identical on every architecture/dataset.
"""
from __future__ import annotations
import argparse, json, os, time
import numpy as np
import pandas as pd
import torch

from atcp_cnn.data import get_data
from atcp_cnn.metrics import count_macs, count_params
from atcp_cnn.models import build_model
from atcp_cnn.prune import prune_model
from atcp_cnn.train import bn_recalibrate, evaluate, train_epochs

METHODS = ["qrw+ridge", "qrw+none", "magnitude+none", "magnitude+ridge", "taylor+none", "taylor+ridge",
           "hrank+none", "hrank+ridge", "thinet+none", "thinet+ridge", "random+ridge", "tp_magnitude", "tp_taylor"]
TIERS = {   # seeds, ratios (fraction of channels removed per layer), fine-tune epochs
    "smoke":    dict(seeds=[0], ratios=[0.5], ft=[0, 1]),
    "quick":    dict(seeds=[0], ratios=[0.5, 0.7], ft=[0, 1]),
    "standard": dict(seeds=[0, 1, 2], ratios=[0.5, 0.7, 0.85], ft=[0, 1, 5]),
    "full":     dict(seeds=[0, 1, 2, 3, 4], ratios=[0.3, 0.5, 0.7, 0.85, 0.9], ft=[0, 1, 5, 20]),
}
DENSE_DEFAULT = {"vgg16": dict(epochs=40, lr=0.05), "vgg11": dict(epochs=40, lr=0.05),
                 "resnet56": dict(epochs=60, lr=0.1), "resnet20": dict(epochs=60, lr=0.1)}


def dev() -> str:
    return "cuda" if torch.cuda.is_available() else "cpu"


def paths(a):
    os.makedirs(f"{a.out}/ckpt", exist_ok=True); tag = f"{a.arch}_{a.dataset}"
    return dict(tag=tag, ckpt=lambda s: f"{a.out}/ckpt/{tag}_s{s}.pt", dense=lambda s: f"{a.out}/dense_{tag}_s{s}.json",
                lr=f"{a.out}/best_lr_{tag}.json", res=f"{a.out}/results_{tag}.csv", pruned=f"{a.out}/ckpt_pruned")


def load_dense(a, s, data):
    m = build_model(a.arch, data["num_classes"], data["img"]); m.load_state_dict(torch.load(paths(a)["ckpt"](s), map_location="cpu"))
    return m.to(dev()).eval()


def seed_all(s):
    torch.manual_seed(s); np.random.seed(s); torch.cuda.manual_seed_all(s)


def stage_dense(a):
    P = paths(a); d = dev(); data = get_data(a.dataset, a.data_root, a.batch, a.workers, img=a.img)
    for s in a.seeds:
        if os.path.exists(P["ckpt"](s)): print(f"[dense] seed {s}: exists, skip"); continue
        seed_all(s); m = build_model(a.arch, data["num_classes"], data["img"]).to(d)
        if d == "cuda": m = m.to(memory_format=torch.channels_last)
        cfg = DENSE_DEFAULT.get(a.arch, dict(epochs=30, lr=0.05)); ep = a.epochs or cfg["epochs"]; lr = a.lr or cfg["lr"]
        t = time.time()
        train_epochs(m, data["train"], d, ep, lr, schedule="onecycle", log=lambda i, n, l: print(f"  ep {i}/{n} loss {l:.3f}", flush=True) if i % 5 == 0 or i == n else None)
        va, _ = evaluate(m, data["val"], d); te, _ = evaluate(m, data["test"], d)
        torch.save({k: v.cpu() for k, v in m.state_dict().items()}, P["ckpt"](s))
        json.dump(dict(val_acc=va, test_acc=te, params=count_params(m), macs=count_macs(m, (1, 3, data["img"], data["img"])), epochs=ep,
                       train_s=time.time() - t), open(P["dense"](s), "w"))
        print(f"[dense] {a.arch}/{a.dataset} seed {s}: val {va:.4f} test {te:.4f} ({time.time()-t:.0f}s)", flush=True)


def prune_and_eval(a, data, dense, method, ratio, ft, bn_recal, lr, seed, d):
    """-> dict of metrics for one (method, ratio, ft-epochs) cell. Fine-tuning uses train split only; returns val & test acc."""
    seed_all(1000 * seed + int(ratio * 100) + ft)
    t0 = time.time()
    if method.startswith("tp_"):
        from atcp_cnn.tp_baseline import tp_prune
        pm = tp_prune(dense, method, ratio, data["calib"], d, (3, data["img"], data["img"]))
    else:
        sel, comp = method.split("+")
        pm, _ = prune_model(dense, sel, ratio, comp == "ridge", data["calib"], d, seed=seed)
    t_prune = time.time() - t0
    if ft == 0 and bn_recal:
        bn_recalibrate(pm, data["calib"], d)
    t1 = time.time()
    if ft > 0:
        train_epochs(pm, data["train"], d, ft, lr, schedule="cosine")
    t_ft = time.time() - t1
    va, _ = evaluate(pm, data["val"], d); te, _ = evaluate(pm, data["test"], d)
    shape = (1, 3, data["img"], data["img"])
    return pm, dict(val_acc=va, test_acc=te, params=count_params(pm), macs=count_macs(pm, shape), t_prune=t_prune, t_ft=t_ft)


def stage_tune(a):
    P = paths(a); d = dev(); data = get_data(a.dataset, a.data_root, a.batch, a.workers, img=a.img)
    best = json.load(open(P["lr"])) if os.path.exists(P["lr"]) else {}
    dense = load_dense(a, a.seeds[0], data)
    for m in a.methods:
        if m in best: continue
        scores = {}
        for lr in a.lrs:
            _, r = prune_and_eval(a, data, dense, m, a.tune_ratio, a.tune_epochs, False, lr, a.seeds[0], d)
            scores[lr] = r["val_acc"]; print(f"[tune] {m} lr={lr}: val {r['val_acc']:.4f}", flush=True)
        best[m] = max(scores, key=scores.get); json.dump(best, open(P["lr"], "w"), indent=1)


def stage_sweep(a):
    P = paths(a); d = dev(); data = get_data(a.dataset, a.data_root, a.batch, a.workers, img=a.img)
    T = TIERS[a.tier]; seeds = a.seeds or T["seeds"]; ratios = a.ratios or T["ratios"]; fts = a.ft or T["ft"]
    lrs = json.load(open(P["lr"])) if os.path.exists(P["lr"]) else {}
    if not lrs: print("WARNING: no tuned learning rates found -> using --default-lr for every method (run the `tune` stage!)")
    done = set()
    if os.path.exists(P["res"]):
        r = pd.read_csv(P["res"]); done = set(zip(r.seed, r.method, r.ratio, r.ft_epochs, r.bn_recal))
    os.makedirs(P["pruned"], exist_ok=True)
    for s in seeds:
        if not os.path.exists(P["ckpt"](s)): print(f"seed {s}: dense checkpoint missing -> run `dense` first"); continue
        dense = load_dense(a, s, data); dinfo = json.load(open(P["dense"](s)))
        for ratio in ratios:
            for ft in fts:
                for m in a.methods:
                    for bn in ([False, True] if ft == 0 else [False]):
                        key = (s, m, ratio, ft, bn)
                        if key in done: continue
                        lr = lrs.get(m, a.default_lr)
                        pm, r = prune_and_eval(a, data, dense, m, ratio, ft, bn, lr, s, d)
                        row = dict(arch=a.arch, dataset=a.dataset, seed=s, method=m, ratio=ratio, ft_epochs=ft, bn_recal=bn, lr=lr,
                                   dense_acc=dinfo["test_acc"], dense_params=dinfo["params"], dense_macs=dinfo["macs"], **r,
                                   params_red=100 * (1 - r["params"] / dinfo["params"]), macs_red=100 * (1 - r["macs"] / dinfo["macs"]))
                        pd.DataFrame([row]).to_csv(P["res"], mode="a", header=not os.path.exists(P["res"]), index=False)
                        if a.save_pruned and s == seeds[0] and ft == max(fts) and ratio in a.save_pruned_ratios:
                            torch.save(pm.cpu(), f"{P['pruned']}/{P['tag']}_{m.replace('+','-')}_r{ratio}_ft{ft}.pt")
                        print(f"[sweep] s{s} r{ratio} ft{ft} bn{int(bn)} {m:16s} test {r['test_acc']:.4f} macs-{row['macs_red']:.1f}%", flush=True)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("stage", choices=["dense", "tune", "sweep"])
    ap.add_argument("--arch", default="vgg16"); ap.add_argument("--dataset", default="cifar10")
    ap.add_argument("--seeds", nargs="+", type=int, default=None); ap.add_argument("--out", default="runs")
    ap.add_argument("--data-root", default="./data"); ap.add_argument("--batch", type=int, default=128)
    ap.add_argument("--workers", type=int, default=2); ap.add_argument("--img", type=int, default=32)
    ap.add_argument("--epochs", type=int, default=None); ap.add_argument("--lr", type=float, default=None)
    ap.add_argument("--methods", nargs="+", default=METHODS)
    ap.add_argument("--tier", default="quick", choices=list(TIERS)); ap.add_argument("--ratios", nargs="+", type=float, default=None)
    ap.add_argument("--ft", nargs="+", type=int, default=None)
    ap.add_argument("--lrs", nargs="+", type=float, default=[0.003, 0.01, 0.03, 0.1])
    ap.add_argument("--tune-ratio", type=float, default=0.7); ap.add_argument("--tune-epochs", type=int, default=3)
    ap.add_argument("--default-lr", type=float, default=0.01)
    ap.add_argument("--save-pruned", action="store_true"); ap.add_argument("--save-pruned-ratios", nargs="+", type=float, default=[0.5, 0.7])
    a = ap.parse_args()
    if a.seeds is None: a.seeds = [0] if a.stage != "sweep" else None
    {"dense": stage_dense, "tune": stage_tune, "sweep": stage_sweep}[a.stage](a)


if __name__ == "__main__":
    main()
