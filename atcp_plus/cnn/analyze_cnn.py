#!/usr/bin/env python
"""Pre-declared analysis of the CNN sweep.  python analyze_cnn.py --runs runs --out report
Primary comparison: ATCP++ (qrw+ridge) vs every other method, per (arch, dataset, fine-tune epochs [+BN recalibration]).
Accuracy curves are interpolated at EQUAL realised MACs reduction (grid below) and compared per seed (paired).
Statistics: paired t-test over seeds (+ Wilcoxon when n>=6), bootstrap 95% CI of the mean difference, Holm correction within each
group. With fewer than 3 seeds only descriptive numbers are produced (no p-values) -- by design."""
from __future__ import annotations
import argparse, glob, os
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

OURS = "qrw+ridge"
GRID = [40, 50, 60, 70, 80]


def holm(p):
    p = np.asarray(p, float); n = len(p); o = np.argsort(p); adj = np.empty(n); run = 0.0
    for r, i in enumerate(o):
        run = max(run, (n - r) * p[i]); adj[i] = min(1.0, run)
    return adj


def curve(g, method, seed):
    c = g[(g.method == method) & (g.seed == seed)].sort_values("macs_red")
    if len(c) < 2: return None
    x = c.macs_red.values; y = c.test_acc.values
    ux = np.unique(x); uy = np.array([y[x == v].mean() for v in ux])
    return ux, uy


def paired(g, a, b):
    diffs = []
    for s in sorted(set(g.seed)):
        ca, cb = curve(g, a, s), curve(g, b, s)
        if ca is None or cb is None: continue
        lo, hi = max(ca[0].min(), cb[0].min()), min(ca[0].max(), cb[0].max())
        pts = [t for t in GRID if lo <= t <= hi]
        if not pts:                                         # curves do not overlap on the grid: compare at the overlap midpoint
            if lo > hi: continue
            pts = [(lo + hi) / 2]
        diffs.append(100 * np.mean([np.interp(t, *ca) - np.interp(t, *cb) for t in pts]))
    d = np.array(diffs); n = len(d)
    out = dict(n=n, mean=d.mean() if n else np.nan, sd=d.std(ddof=1) if n > 1 else np.nan,
               wins=int((d > 1e-9).sum()), losses=int((d < -1e-9).sum()), p_t=np.nan, p_w=np.nan, ci_lo=np.nan, ci_hi=np.nan)
    if n >= 3:
        out["p_t"] = 1.0 if np.allclose(d, d[0]) and abs(d[0]) < 1e-12 else stats.ttest_1samp(d, 0.0).pvalue
        rng = np.random.default_rng(0); bs = [rng.choice(d, n).mean() for _ in range(5000)]
        out["ci_lo"], out["ci_hi"] = np.percentile(bs, [2.5, 97.5])
    if n >= 6 and not np.allclose(d, 0):
        out["p_w"] = stats.wilcoxon(d).pvalue
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--runs", default="runs"); ap.add_argument("--out", default="report")
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    files = glob.glob(f"{a.runs}/results_*.csv")
    if not files: raise SystemExit("no results_*.csv found")
    df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    L = ["# ATCP++ CNN results\n", f"Ours = `{OURS}`. Differences are accuracy points (ours minus competitor), paired by seed, at equal realised MACs reduction "
         f"(grid {GRID}%).  Fewer than 3 seeds -> no p-values.\n"]
    allrows = []
    for (arch, ds), g0 in df.groupby(["arch", "dataset"]):
        L.append(f"\n# {arch} on {ds}  (seeds: {[int(x) for x in sorted(g0.seed.unique())]}; dense test acc {g0.dense_acc.mean()*100:.2f}%)\n")
        groups = g0.groupby(["ft_epochs", "bn_recal"])
        fig, axes = plt.subplots(1, len(groups), figsize=(4.6 * len(groups), 3.8), squeeze=False)
        for ax, ((E, bn), g) in zip(axes[0], groups):
            name = f"ft={int(E)}" + (" + BN recalibration" if bn else "")
            L.append(f"\n## {name}\n\nMean test accuracy (%) by ratio, [MACs reduction %]:\n\n| method | " + " | ".join(f"r={r}" for r in sorted(g.ratio.unique())) + " |\n|---|" + "---|" * g.ratio.nunique())
            for m in [OURS] + sorted(set(g.method) - {OURS}):
                cells = []
                for r in sorted(g.ratio.unique()):
                    x = g[(g.method == m) & (g.ratio == r)]
                    cells.append("-" if x.empty else f"{x.test_acc.mean()*100:.1f} [{x.macs_red.mean():.0f}%]")
                L.append(f"| {m} | " + " | ".join(cells) + " |")
                cm = g[g.method == m].groupby("ratio").agg(x=("macs_red", "mean"), y=("test_acc", "mean")).sort_values("x")
                ax.plot(cm.x, cm.y * 100, "-o" if m == OURS else "--.", lw=2.6 if m == OURS else 1.1, label=m, color="C3" if m == OURS else None)
            ax.set_title(f"{arch}/{ds}  {name}", fontsize=9); ax.set_xlabel("MACs reduction (%)"); ax.set_ylabel("test acc (%)"); ax.grid(alpha=.3)
            rows = [dict(arch=arch, dataset=ds, group=name, vs=m, **paired(g, OURS, m)) for m in sorted(set(g.method) - {OURS})]
            tab = pd.DataFrame(rows)
            if tab.p_t.notna().any():
                tab["p_holm"] = np.nan; ok = tab.p_t.notna(); tab.loc[ok, "p_holm"] = holm(tab.loc[ok, "p_t"])
            L.append("\nPaired comparison, ours minus competitor (accuracy points):\n\n| vs | n | mean diff | 95% CI | W/L | p (t) | Holm p |\n|---|---|---|---|---|---|---|")
            for _, r in tab.iterrows():
                ci = "-" if np.isnan(r.ci_lo) else f"[{r.ci_lo:+.2f}, {r.ci_hi:+.2f}]"
                L.append(f"| {r.vs} | {r.n} | {r['mean']:+.2f} | {ci} | {r.wins}/{r.losses} | {'-' if np.isnan(r.p_t) else f'{r.p_t:.4f}'} | {'-' if 'p_holm' not in r or np.isnan(r.p_holm) else f'{r.p_holm:.4f}'} |")
            if "p_holm" in tab:
                L.append(f"\n**Holm-significant (<0.05): ours better in {int(((tab.p_holm<.05)&(tab['mean']>0)).sum())}, competitor better in {int(((tab.p_holm<.05)&(tab['mean']<0)).sum())} of {int(tab.p_holm.notna().sum())}.**")
            allrows.append(tab)
        axes[0][0].legend(fontsize=6); plt.tight_layout(); plt.savefig(f"{a.out}/curves_{arch}_{ds}.png", dpi=130); plt.close(fig)
    pd.concat(allrows).to_csv(f"{a.out}/paired_stats.csv", index=False)
    open(f"{a.out}/report.md", "w").write("\n".join(L) + "\n"); print("\n".join(L[:30])); print("... written", a.out)


if __name__ == "__main__":
    main()
