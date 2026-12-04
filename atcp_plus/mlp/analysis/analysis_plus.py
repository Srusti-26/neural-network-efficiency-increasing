"""Fair comparison helpers: accuracy vs REALISED parameter reduction.

Same pruning target != same compression (layer-wise methods and floors change
how many parameters really go). Every comparison therefore interpolates each
seed's accuracy-vs-realised-reduction curve onto a common grid and only compares
methods where both curves actually reach that compression."""

from __future__ import annotations
import os as _os, pathlib as _pl
_os.chdir(_pl.Path(__file__).resolve().parents[1])      # run from anywhere: paths below are relative to atcp_plus/mlp
import numpy as np
import pandas as pd

GRID = [50, 60, 70, 80, 85, 90, 93, 95]


def curve_acc(df: pd.DataFrame, grid=GRID) -> pd.DataFrame:
    """rows: (dataset, method, seed) x columns: grid points -> interpolated accuracy (NaN if unreachable)."""
    out = []
    for (ds, m, seed), g in df[df.method != "baseline"].groupby(["dataset", "method", "seed"]):
        g = g.sort_values("params_reduction_pct")
        x = g.params_reduction_pct.values
        y = g.accuracy.values
        # collapse duplicate x (same realised compression from different targets): take mean acc
        ux = np.unique(x)
        uy = np.array([y[x == v].mean() for v in ux])
        row = {"dataset": ds, "method": m, "seed": seed}
        for t in grid:
            row[t] = float(np.interp(t, ux, uy)) if ux.min() <= t <= ux.max() else np.nan
        out.append(row)
    return pd.DataFrame(out)


if __name__ == "__main__":
    import sys, glob
    pd.set_option("display.width", 220)
    files = sys.argv[1:]
    d = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    c = curve_acc(d)
    for ds, g in c.groupby("dataset"):
        t = g.groupby("method")[GRID].mean().round(3)
        print(f"\n== {ds}  (mean interpolated acc at realised params-reduction %, NaN = unreachable)")
        print(t.to_string())
