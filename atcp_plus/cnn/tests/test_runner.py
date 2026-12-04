import os, subprocess, sys
import pandas as pd


def test_full_pipeline_on_synthetic(tmp_path):
    out = str(tmp_path / "r")
    env = dict(os.environ, PYTHONWARNINGS="ignore")
    run = lambda *a: subprocess.run([sys.executable, *a], check=True, capture_output=True, text=True, env=env)
    run("run_cnn.py", "dense", "--arch", "vggtiny", "--dataset", "synthetic", "--seeds", "0", "1", "2", "--epochs", "3", "--out", out)
    run("run_cnn.py", "tune", "--arch", "vggtiny", "--dataset", "synthetic", "--out", out, "--lrs", "0.01", "0.05", "--tune-epochs", "1",
        "--methods", "qrw+ridge", "magnitude+none")
    run("run_cnn.py", "sweep", "--arch", "vggtiny", "--dataset", "synthetic", "--out", out, "--tier", "standard", "--seeds", "0", "1", "2",
        "--ratios", "0.3", "0.6", "--ft", "0", "1", "--methods", "qrw+ridge", "magnitude+none", "--save-pruned")
    res = pd.read_csv(f"{out}/results_vggtiny_synthetic.csv")
    n1 = len(res)
    assert n1 == 3 * 2 * (2 + 1) * 2          # seeds x ratios x (ft0: bn off/on, ft1) x methods
    assert {"qrw+ridge", "magnitude+none"} == set(res.method) and (res.params < res.dense_params).all()
    run("run_cnn.py", "sweep", "--arch", "vggtiny", "--dataset", "synthetic", "--out", out, "--tier", "standard", "--seeds", "0", "1", "2",
        "--ratios", "0.3", "0.6", "--ft", "0", "1", "--methods", "qrw+ridge", "magnitude+none")       # resume: nothing new
    assert len(pd.read_csv(f"{out}/results_vggtiny_synthetic.csv")) == n1
    run("analyze_cnn.py", "--runs", out, "--out", f"{out}/report")
    assert os.path.exists(f"{out}/report/report.md")
