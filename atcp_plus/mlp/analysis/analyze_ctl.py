import os as _os, pathlib as _pl
_os.chdir(_pl.Path(__file__).resolve().parents[1])      # run from anywhere: paths below are relative to atcp_plus/mlp
import os, numpy as np, pandas as pd
import analyze_plus as A
from analysis_plus import curve_acc
DS=["titanic","breast_cancer","banknote","sonar","wine","digits"]
ds=[x for x in DS if os.path.exists(f"results/{x}/atcp_lowft2_results.csv")]
d=pd.concat([pd.read_csv(f"results/{x}/atcp_{t}_results.csv") for x in ds for t in ["lowft","lowft2"]],ignore_index=True)
CTL=["ctl_magnitude_lr16","ctl_taylor_lr16","ctl_l1_lr16","plus_random"]
HIGH=[85,90,93,95]; A.DATASETS=ds; out=[]
L=["# Selection vs compensation: ATCP++ (QR selection) vs the SAME pipeline with simpler scores (20 fresh seeds)\n"]
for E in [0,1,3]:
    dE=d[(d.ft_epochs==E)|(d.method=="baseline")]
    c=curve_acc(dE,HIGH); fam=A.family(c,CTL,HIGH,f"E={E}"); fam["E"]=E; out.append(fam)
    L.append(f"\n## fine-tune epochs = {E}\n\n| dataset | vs | mean diff | W/T/L | p | Holm p |\n|---|---|---|---|---|---|")
    for _,r in fam.iterrows(): L.append(f"| {r.dataset} | {r.b} | {r.mean_diff:+.2f} | {r.wins}/{r.ties}/{r.losses} | {r.p:.4f} | {r.p_holm:.4f} |")
    L.append(f"\n**Holm-significant for QR: {int(((fam.p_holm<.05)&(fam.mean_diff>0)).sum())} of {int(fam.p.notna().sum())}; for the simpler score: {int(((fam.p_holm<.05)&(fam.mean_diff<0)).sum())}.**")
pd.concat(out).to_csv("results/ctl_stats.csv",index=False); open("results/ctl_master_comparison.md","w").write("\n".join(L)+"\n")
s=pd.concat(out)
for E in [0,1,3]:
    g=s[s.E==E]; print(f"E={E}"); print(g.pivot(index="dataset",columns="b",values="mean_diff").round(2).to_string()); print("sig QR+:",int(((g.p_holm<.05)&(g.mean_diff>0)).sum()),"simple+:",int(((g.p_holm<.05)&(g.mean_diff<0)).sum()),"of",int(g.p.notna().sum()))
