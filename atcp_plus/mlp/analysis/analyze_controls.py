"""Ablations / controls at 0, 1, 3 fine-tune epochs: ATCP++ minus (no-compensation | random | magnitude | Taylor | L1 | ThiNet-style selection),
all inside the SAME pipeline (floor, uniform allocation, lr x16).   python analyze_controls.py dev|heldout"""
from __future__ import annotations
import os as _os, pathlib as _pl
_os.chdir(_pl.Path(__file__).resolve().parents[1])      # run from anywhere: paths below are relative to atcp_plus/mlp
import os, sys
import pandas as pd
import analyze_plus as A
from analysis_plus import curve_acc

GROUPS = {"dev": (["titanic", "breast_cancer", "banknote", "sonar", "wine", "digits"], ["lowft", "lowft2", "lowft3"]),
          "heldout": (["pima", "vehicle", "ionosphere", "spambase"], ["heldout_lowft"])}
CTL = ["atcp_plus_nocomp", "plus_random", "ctl_magnitude_lr16", "ctl_taylor_lr16", "ctl_l1_lr16", "ctl_thinet_lr16"]
HIGH = [85, 90, 93, 95]
group = sys.argv[1] if len(sys.argv) > 1 else "dev"
dsl, tags = GROUPS[group]
dsl = [x for x in dsl if all(os.path.exists(f"results/{x}/atcp_{t}_results.csv") for t in tags)]
d = pd.concat([pd.read_csv(f"results/{x}/atcp_{t}_results.csv") for x in dsl for t in tags], ignore_index=True)
A.DATASETS = dsl
ctl = [c for c in CTL if c in set(d.method)]
out = []
for E in [0, 1, 3]:
    dE = d[(d.ft_epochs == E) | (d.method == "baseline")]
    fam = A.family(curve_acc(dE, HIGH), ctl, HIGH, f"{group} E={E}"); fam["E"] = E; out.append(fam)
s = pd.concat(out); s.to_csv(f"results/controls_{group}_stats.csv", index=False)
print(s.groupby(["E", "b"]).mean_diff.mean().unstack("E").round(2).to_string())
