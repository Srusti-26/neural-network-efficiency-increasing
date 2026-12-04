"""Low / zero fine-tuning regime (20 fresh seeds 300-319, 6 datasets, ft epochs 0/1/3).
Per epoch setting E, PRIMARY family: atcp_plus vs {magnitude,l1norm,taylor}_layerwise, taylor  (each at lr x1 and lr x32),
HIGH grid (85/90/93/95 % realised reduction), paired Wilcoxon, Holm within E (6 datasets x 8 comparators = 48 tests).
Also reports raw accuracy at the ~90 % and ~95 % operating points."""
import os as _os, pathlib as _pl
_os.chdir(_pl.Path(__file__).resolve().parents[1])      # run from anywhere: paths below are relative to atcp_plus/mlp

import os, numpy as np, pandas as pd
import analyze_plus as A
from analysis_plus import curve_acc

import sys
DS = sys.argv[1:] or ["pima"]
BASES = ["magnitude_layerwise", "l1norm_layerwise", "taylor_layerwise", "taylor"]
COMP = BASES + [b + "@lr32" for b in BASES]
HIGH = [85, 90, 93, 95]
ds = [x for x in DS if os.path.exists(f"results/{x}/atcp_heldout_lowft_results.csv")]
d = pd.concat([pd.read_csv(f"results/{x}/atcp_heldout_lowft_results.csv") for x in ds], ignore_index=True)
L = ["# Low / zero fine-tuning regime — ATCP++ vs baselines (HELD-OUT datasets, test, 20 fresh seeds 400-419)\n",
     "Accuracy interpolated at realised parameter reduction; diff = ATCP++ minus competitor (accuracy points). "
     "ft epochs = total fine-tune epochs after pruning (0 = accuracy straight after pruning).\n"]
rows_all = []
for E in [0, 1, 3]:
    dE = d[(d.ft_epochs == E) | (d.method == "baseline")]
    c = curve_acc(dE, HIGH)
    A.DATASETS = ds
    fam = A.family(c, COMP if E > 0 else BASES, HIGH, f"E={E}")
    fam["E"] = E; rows_all.append(fam)
    L.append(f"\n## fine-tune epochs = {E}\n")
    L.append("| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |\n|---|---|---|---|---|---|---|---|")
    for _, r in fam.iterrows():
        L.append(f"| {r.dataset} | {r.b} | {r.n} | {r.mean_diff:+.2f} | {r.get('median_diff', np.nan):+.2f} | {r.wins}/{r.ties}/{r.losses} | {r.p:.4f} | {r.p_holm:.4f} |")
    ok = fam.p.notna()
    L.append(f"\n**Holm-significant for ATCP++: {int(((fam.p_holm<.05)&(fam.mean_diff>0)).sum())} of {int(ok.sum())}; for a baseline: {int(((fam.p_holm<.05)&(fam.mean_diff<0)).sum())}.**")
    cA = curve_acc(dE, [90, 95])
    L.append(f"\nMean test accuracy (%) at realised reduction 90 / 95:\n\n| dataset | method | 90% | 95% |\n|---|---|---|---|")
    for dsn in ds:
        g = (cA[cA.dataset == dsn].groupby("method")[[90, 95]].mean() * 100).round(1)
        for m in ["atcp_plus", "atcp_plus_nocomp"] + BASES + [b + "@lr32" for b in BASES if E > 0]:
            if m in g.index:
                L.append(f"| {dsn} | {m} | {g.loc[m, 90]:.1f} | {g.loc[m, 95]:.1f} |")
pd.concat(rows_all).to_csv("results/heldout_lowft_stats.csv", index=False)
open("results/heldout_lowft_master_comparison.md", "w").write("\n".join(L) + "\n")
print("\n".join(l for l in L if l.startswith("**Holm") or l.startswith("## ")))
