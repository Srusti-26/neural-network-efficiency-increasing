"""Final statistics + figures for ATCP++ (reads results/<ds>/atcp_plus_results.csv).

PRE-DECLARED families (declared before the test-set run):
  PRIMARY    atcp_plus vs {magnitude,l1norm,taylor}[_layerwise] on the HIGH-compression grid
             (realised params reduction 85/90/93/95 %), 5 datasets x 6 baselines = 30 tests,
             paired Wilcoxon over seeds, Holm-corrected.
  SECONDARY  same on the LOW grid (50/60/70/80 %) -- expected tie; reported, Holm-corrected.
  ABLATION   atcp_plus vs its own ablations / controls (HIGH grid), Holm-corrected separately.
Per seed, a comparison uses only grid points that BOTH curves actually reach.
"""

from __future__ import annotations
import os as _os, pathlib as _pl
_os.chdir(_pl.Path(__file__).resolve().parents[1])      # run from anywhere: paths below are relative to atcp_plus/mlp
import sys
import numpy as np
import pandas as pd
from scipy.stats import wilcoxon
from analysis_plus import curve_acc

DATASETS = ["titanic", "breast_cancer", "banknote", "sonar", "wine"]
HIGH, LOW = [85, 90, 93, 95], [50, 60, 70, 80]
BASE = ["magnitude_layerwise", "l1norm_layerwise", "taylor_layerwise", "magnitude", "l1norm", "taylor"]
ABL = ["atcp_plus_v1", "atcp_plus_nocomp", "atcp_plus_nofloor", "plus_magnitude", "plus_random"]
FINAL = "atcp_plus"
TAG = sys.argv[1] if len(sys.argv) > 1 else "plus"


def holm(p):
    p = np.asarray(p, float); n = len(p); order = np.argsort(p); adj = np.empty(n); run = 0.0
    for r, i in enumerate(order):
        run = max(run, (n - r) * p[i]); adj[i] = min(1.0, run)
    return adj


def paired(c: pd.DataFrame, ds, a, b, grid):
    ca = c[(c.dataset == ds) & (c.method == a)].set_index("seed")[grid]
    cb = c[(c.dataset == ds) & (c.method == b)].set_index("seed")[grid]
    seeds = ca.index.intersection(cb.index)
    diffs = []
    for s in seeds:
        x, y = ca.loc[s].values, cb.loc[s].values
        m = ~np.isnan(x) & ~np.isnan(y)
        if m.any():
            diffs.append(float(np.mean(x[m] - y[m])) * 100)       # accuracy points
    d = np.array(diffs)
    if len(d) < 3:
        return dict(dataset=ds, a=a, b=b, n=len(d), mean_diff=np.nan, wins=0, ties=0, losses=0, p=np.nan)
    p = 1.0 if np.allclose(d, 0) else wilcoxon(d, zero_method="wilcox", alternative="two-sided").pvalue
    return dict(dataset=ds, a=a, b=b, n=len(d), mean_diff=d.mean(), median_diff=np.median(d),
                wins=int((d > 1e-9).sum()), ties=int((np.abs(d) <= 1e-9).sum()), losses=int((d < -1e-9).sum()), p=p)


def family(c, bs, grid, name):
    rows = [paired(c, ds, FINAL, b, grid) for ds in DATASETS for b in bs]
    df = pd.DataFrame(rows); ok = df.p.notna()
    df.loc[ok, "p_holm"] = holm(df.loc[ok, "p"]); df["family"] = name; df["grid"] = str(grid)
    return df


def main():
    import os
    global DATASETS
    DATASETS = [x for x in DATASETS if os.path.exists(f"results/{x}/atcp_{TAG}_results.csv")]
    d = pd.concat([pd.read_csv(f"results/{x}/atcp_{TAG}_results.csv") for x in DATASETS], ignore_index=True)
    cH, cL = curve_acc(d, HIGH), curve_acc(d, LOW)
    prim, sec, abl = family(cH, BASE, HIGH, "PRIMARY"), family(cL, BASE, LOW, "SECONDARY"), family(cH, ABL, HIGH, "ABLATION")
    stats = pd.concat([prim, sec, abl]); stats.to_csv(f"results/{TAG}_stats.csv", index=False)

    L = ["# ATCP++ — final comparison (test splits, 10 seeds)\n",
         "All accuracies are TEST accuracy; curves are interpolated at **realised** parameter reduction. "
         "Differences are in accuracy points (ATCP++ minus competitor), paired by seed.\n"]
    def table(df, title):
        L.append(f"\n## {title}\n")
        L.append("| dataset | vs | n | mean diff | median | W/T/L | Wilcoxon p | Holm p |\n|---|---|---|---|---|---|---|---|")
        for _, r in df.iterrows():
            L.append(f"| {r.dataset} | {r.b} | {r.n} | {r.mean_diff:+.2f} | {r.get('median_diff', np.nan):+.2f} | "
                     f"{r.wins}/{r.ties}/{r.losses} | {r.p:.3f} | {r.p_holm:.3f} |")
        sig = df[df.p_holm < 0.05]
        L.append(f"\n**Significant after Holm (<0.05): {len(sig)} of {df.p.notna().sum()}.**")
    table(prim, "PRIMARY — HIGH compression (85–95 % realised params reduction), vs baselines")
    table(sec, "SECONDARY — LOW/MID compression (50–80 %), vs baselines")
    table(abl, "ABLATIONS & CONTROLS — HIGH compression")

    # mean curve table
    L.append("\n## Mean accuracy (%) at realised params reduction, per dataset\n")
    cA = curve_acc(d, [60, 80, 90, 95])
    for ds in DATASETS:
        t = (cA[cA.dataset == ds].groupby("method")[[60, 80, 90, 95]].mean() * 100).round(1)
        t = t.loc[[m for m in [FINAL] + ABL + BASE + ["random"] if m in t.index]]
        L.append(f"\n**{ds}**\n\n| method | 60% | 80% | 90% | 95% |\n|---|---|---|---|---|")
        for m, r in t.iterrows():
            L.append(f"| {m} | " + " | ".join("—" if np.isnan(v) else f"{v:.1f}" for v in r.values) + " |")

    # collapse rate (accuracy more than 10 pts below the dense model of the same seed) at target >= 90
    base_acc = d[d.method == "baseline"].set_index(["dataset", "seed"]).accuracy
    x = d[(d.method != "baseline") & (d.prune_pct >= 90)].copy()
    x["drop"] = [base_acc.loc[(a, b)] - acc for a, b, acc in zip(x.dataset, x.seed, x.accuracy)]
    x["collapse"] = x["drop"] > 0.10
    cr = x.groupby("method").collapse.mean().mul(100).round(1)
    L.append("\n## Collapse rate (test acc > 10 pts below its own dense model), targets ≥ 90 %, all datasets/seeds\n")
    L.append("| method | collapse % |\n|---|---|")
    for m, v in cr.sort_values().items():
        L.append(f"| {m} | {v} |")

    # cost at a common operating point
    y = d[(d.method != "baseline") & (d.prune_pct == 90)].groupby("method").agg(
        params_red=("params_reduction_pct", "mean"), flops=("flops", "mean"), ms=("inference_ms", "mean")).round(2)
    L.append("\n## Cost at target 90 % (mean over datasets/seeds)\n\n| method | realised params reduction % | FLOPs | latency ms |\n|---|---|---|---|")
    for m, r in y.iterrows():
        L.append(f"| {m} | {r.params_red} | {r.flops:.0f} | {r.ms} |")

    open(f"results/{TAG}_master_comparison.md", "w").write("\n".join(L) + "\n")
    print("\n".join(L[:6])); print("...written results/{TAG}_master_comparison.md")


if __name__ == "__main__":
    main()
