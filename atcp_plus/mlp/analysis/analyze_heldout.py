"""Final confirmatory analysis (20 fresh seeds 200-219, 6 datasets). Families declared BEFORE the run:
  PRIMARY    atcp_plus vs {magnitude,l1norm,taylor}_layerwise@lr32 and taylor@lr32  (baselines at their
             validation-optimal fine-tune lr), HIGH grid (85/90/93/95 % realised reduction): 24 tests
  SECONDARY  (a) vs the same baselines under the ORIGINAL protocol (lr 1e-3): 36 tests
             (b) PRIMARY comparison on the LOW grid (50/60/70/80 %): 24 tests
  ABLATION   atcp_plus vs {atcp_plus_lr1, atcp_plus_omp, atcp_plus_nocomp, plus_random}: 24 tests
Paired two-sided Wilcoxon over seeds, Holm within each family."""

from __future__ import annotations
import os as _os, pathlib as _pl
_os.chdir(_pl.Path(__file__).resolve().parents[1])      # run from anywhere: paths below are relative to atcp_plus/mlp
import os
import numpy as np
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import analyze_plus as A
from analysis_plus import curve_acc

import sys
DATASETS = sys.argv[1:] or ["pima"]
TUNED = ["magnitude_layerwise@lr32", "l1norm_layerwise@lr32", "taylor_layerwise@lr32", "taylor@lr32"]
ORIG = ["magnitude_layerwise", "l1norm_layerwise", "taylor_layerwise", "magnitude", "l1norm", "taylor"]
ABL = ["atcp_plus_lr1", "atcp_plus_omp", "atcp_plus_nocomp", "plus_random"]
HIGH, LOW = [85, 90, 93, 95], [50, 60, 70, 80]


def fam(c, ds_list, bs, grid, name):
    A.DATASETS = ds_list
    return A.family(c, bs, grid, name)


def main():
    ds_list = [x for x in DATASETS if os.path.exists(f"results/{x}/atcp_heldout_results.csv")]
    d = pd.concat([pd.read_csv(f"results/{x}/atcp_heldout_results.csv") for x in ds_list], ignore_index=True)
    cH, cL = curve_acc(d, HIGH), curve_acc(d, LOW)
    prim = fam(cH, ds_list, TUNED, HIGH, "PRIMARY (tuned baselines, HIGH)")
    secA = fam(cH, ds_list, ORIG, HIGH, "SECONDARY-a (original-protocol baselines, HIGH)")
    secB = fam(cL, ds_list, TUNED, LOW, "SECONDARY-b (tuned baselines, LOW)")
    abl = fam(cH, ds_list, ABL, HIGH, "ABLATION (HIGH)")
    pd.concat([prim, secA, secB, abl]).to_csv("results/heldout_stats.csv", index=False)

    L = ["# ATCP++ v3 — HELD-OUT datasets (never used in development)\n",
         f"Datasets: {', '.join(ds_list)}; 20 fresh seeds (400-419), frozen settings, no tuning on these datasets. TEST accuracy, interpolated at "
         "**realised** parameter reduction; differences = ATCP++ minus competitor in accuracy points, paired by seed. "
         "ATCP++ uses fine-tune lr x16; each baseline uses its validation-optimal lr (x32) in PRIMARY.\n"]

    def table(df, title):
        L.append(f"\n## {title}\n")
        L.append("| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |\n|---|---|---|---|---|---|---|---|")
        for _, r in df.iterrows():
            L.append(f"| {r.dataset} | {r.b} | {r.n} | {r.mean_diff:+.2f} | {r.get('median_diff', np.nan):+.2f} | "
                     f"{r.wins}/{r.ties}/{r.losses} | {r.p:.4f} | {r.p_holm:.4f} |")
        ok = df.p.notna()
        L.append(f"\n**Holm-significant (<0.05) in favour of ATCP++: {int(((df.p_holm < .05) & (df.mean_diff > 0)).sum())} of {int(ok.sum())}; "
                 f"in favour of the competitor: {int(((df.p_holm < .05) & (df.mean_diff < 0)).sum())}.**")
    table(prim, "PRIMARY — vs baselines with tuned fine-tuning, HIGH compression (85–95 %)")
    table(secA, "SECONDARY (a) — vs baselines under the original protocol, HIGH compression")
    table(secB, "SECONDARY (b) — vs tuned baselines, LOW/MID compression (50–80 %)")
    table(abl, "ABLATIONS & VARIANTS, HIGH compression")

    # per-dataset summary of the primary comparison
    L.append("\n## Primary summary per dataset (mean over the 4 tuned baselines)\n\n| dataset | mean diff | best single baseline diff | worst |\n|---|---|---|---|")
    for ds, g in prim.groupby("dataset"):
        L.append(f"| {ds} | {g.mean_diff.mean():+.2f} | {g.mean_diff.min():+.2f} | {g.mean_diff.max():+.2f} |")

    cA = curve_acc(d, [60, 80, 90, 95])
    L.append("\n## Mean test accuracy (%) at realised params reduction\n")
    show = ["atcp_plus", "atcp_plus_omp", "atcp_plus_lr1"] + TUNED + ORIG
    for ds in ds_list:
        t = (cA[cA.dataset == ds].groupby("method")[[60, 80, 90, 95]].mean() * 100).round(1)
        L.append(f"\n**{ds}**\n\n| method | 60% | 80% | 90% | 95% |\n|---|---|---|---|---|")
        for m in show:
            if m in t.index:
                L.append(f"| {m} | " + " | ".join("—" if np.isnan(v) else f"{v:.1f}" for v in t.loc[m].values) + " |")

    base_acc = d[d.method == "baseline"].set_index(["dataset", "seed"]).accuracy
    x = d[(d.method != "baseline") & (d.prune_pct >= 90)].copy()
    x["collapse"] = [(base_acc.loc[(a, b)] - c) > 0.10 for a, b, c in zip(x.dataset, x.seed, x.accuracy)]
    L.append("\n## Collapse rate (>10 pts below own dense model), targets >= 90 %\n\n| method | collapse % |\n|---|---|")
    for m, v in x.groupby("method").collapse.mean().mul(100).round(1).sort_values().items():
        L.append(f"| {m} | {v} |")
    open("results/heldout_master_comparison.md", "w").write("\n".join(L) + "\n")

    # figure: accuracy vs realised compression
    fig, axes = plt.subplots(1, len(ds_list), figsize=(5.5 * len(ds_list), 4.2), squeeze=False); axes = axes.ravel()
    styles = {"atcp_plus": ("ATCP++ (ours)", "C3", "-", 2.6), "magnitude_layerwise@lr32": ("magnitude-LW (tuned lr)", "C0", "--", 1.4),
              "l1norm_layerwise@lr32": ("L1-LW (tuned lr)", "C2", "--", 1.4), "taylor_layerwise@lr32": ("Taylor-LW (tuned lr)", "C1", "--", 1.4),
              "taylor@lr32": ("Taylor flat (tuned lr)", "C4", "--", 1.4), "taylor_layerwise": ("Taylor-LW (orig. protocol)", "C1", ":", 1.2)}
    for ax, ds in zip(axes, ds_list):
        g = d[(d.dataset == ds) & (d.method != "baseline")]
        for m, (lab, col, ls, lw) in styles.items():
            h = g[g.method == m].groupby("prune_pct").agg(x=("params_reduction_pct", "mean"), y=("accuracy", "mean"), s=("accuracy", "sem")).sort_values("x")
            ax.plot(h.x, h.y * 100, ls, color=col, lw=lw, label=lab, marker="o", ms=3)
            if m == "atcp_plus":
                ax.fill_between(h.x, (h.y - h.s) * 100, (h.y + h.s) * 100, color=col, alpha=.15)
        ax.set_title(ds); ax.set_xlabel("realised parameter reduction (%)"); ax.set_ylabel("test accuracy (%)"); ax.grid(alpha=.3)
    axes[0].legend(fontsize=7, loc="lower left")
    plt.tight_layout(); plt.savefig("results/heldout_accuracy_vs_compression.png", dpi=140)
    print("\n".join(L[:3])); print("written")


if __name__ == "__main__":
    main()
