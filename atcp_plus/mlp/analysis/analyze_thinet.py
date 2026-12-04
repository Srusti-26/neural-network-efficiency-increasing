"""QR selection vs ThiNet-style selection under the IDENTICAL pipeline (zero / low fine-tuning). Reads lowft + lowft3 results."""
from __future__ import annotations
import os as _os, pathlib as _pl
_os.chdir(_pl.Path(__file__).resolve().parents[1])      # run from anywhere: paths below are relative to atcp_plus/mlp
import os
import pandas as pd
import analyze_plus as A
from analysis_plus import curve_acc

DS = ["titanic", "breast_cancer", "banknote", "sonar", "wine", "digits"]
ds = [x for x in DS if os.path.exists(f"results/{x}/atcp_lowft3_results.csv")]
d = pd.concat([pd.read_csv(f"results/{x}/atcp_{t}_results.csv") for x in ds for t in ["lowft", "lowft3"]], ignore_index=True)
HIGH = [85, 90, 93, 95]; A.DATASETS = ds; out = []
for E in [0, 1, 3]:
    dE = d[(d.ft_epochs == E) | (d.method == "baseline")]
    fam = A.family(curve_acc(dE, HIGH), ["ctl_thinet_lr16"], HIGH, f"E={E}"); fam["E"] = E; out.append(fam)
s = pd.concat(out); s.to_csv("results/thinet_stats.csv", index=False)
for E in [0, 1, 3]:
    g = s[s.E == E]
    print(f"E={E}: ATCP++ (QR selection) minus ThiNet-style selection")
    print(g[["dataset", "mean_diff", "wins", "ties", "losses", "p", "p_holm"]].round(3).to_string(index=False))
