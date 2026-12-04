#!/usr/bin/env python
"""Hardware benchmark: dense vs pruned checkpoints (params, MACs, file size, latency, memory, GPU energy, ONNX Runtime CPU).
  python deploy_bench.py --ckpt-dir runs/ckpt_pruned --dense runs/ckpt/vgg16_cifar10_s0.pt --arch vgg16 --out bench.csv
Run it on EVERY machine you want a row for (Colab GPU, a laptop CPU, ...). Always compare rows from the same machine & session."""
from __future__ import annotations
import argparse, glob, os, platform
import pandas as pd
import torch
from atcp_cnn.metrics import bench_latency, count_macs, count_params, energy_per_image, model_size_mb
from atcp_cnn.models import build_model


def onnx_cpu_latency(model, shape, batch=1, iters=100, warmup=20):
    import io, statistics, time
    import numpy as np
    import onnxruntime as ort
    model = model.cpu().eval(); x = torch.randn(batch, *shape)
    buf = io.BytesIO()
    try:
        torch.onnx.export(model, x, buf, input_names=["x"], output_names=["y"], opset_version=17, dynamo=False)
    except TypeError:
        torch.onnx.export(model, x, buf, input_names=["x"], output_names=["y"], opset_version=17)
    so = ort.SessionOptions(); sess = ort.InferenceSession(buf.getvalue(), so, providers=["CPUExecutionProvider"])
    xn = x.numpy()
    for _ in range(warmup): sess.run(None, {"x": xn})
    ts = []
    for _ in range(iters):
        t = time.perf_counter(); sess.run(None, {"x": xn}); ts.append((time.perf_counter() - t) * 1e3)
    return statistics.median(ts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ckpt-dir", default=None); ap.add_argument("--dense", default=None)
    ap.add_argument("--tag", default="", help="only benchmark pruned checkpoints whose file name starts with this, e.g. vgg16_cifar10")
    ap.add_argument("--arch", default="vgg16"); ap.add_argument("--classes", type=int, default=10); ap.add_argument("--img", type=int, default=32)
    ap.add_argument("--devices", nargs="+", default=None); ap.add_argument("--batches", nargs="+", type=int, default=[1, 128])
    ap.add_argument("--iters", type=int, default=100); ap.add_argument("--no-onnx", action="store_true")
    ap.add_argument("--no-energy", action="store_true"); ap.add_argument("--out", default="bench.csv")
    a = ap.parse_args()
    devices = a.devices or (["cuda", "cpu"] if torch.cuda.is_available() else ["cpu"])
    shape = (3, a.img, a.img); models = {}
    if a.dense:
        m = build_model(a.arch, a.classes, a.img); m.load_state_dict(torch.load(a.dense, map_location="cpu")); models["dense"] = m
    if a.ckpt_dir:
        for p in sorted(glob.glob(f"{a.ckpt_dir}/{a.tag}*.pt")):
            models[os.path.basename(p)[:-3]] = torch.load(p, map_location="cpu", weights_only=False)
    host = platform.processor() or platform.machine(); gpu = torch.cuda.get_device_name(0) if torch.cuda.is_available() else "-"
    rows = []
    for name, m in models.items():
        base = dict(model=name, params=count_params(m), macs=count_macs(m.cpu().eval(), (1, *shape)), size_mb=model_size_mb(m), host=host, gpu=gpu,
                    cpu_threads=torch.get_num_threads(), torch=torch.__version__)
        for dev in devices:
            for b in a.batches:
                r = dict(base, device=dev, batch=b, **bench_latency(m, dev, b, a.iters, input_shape=shape))
                if dev == "cuda" and b == max(a.batches) and not a.no_energy:
                    r.update(energy_per_image(m, "cuda", b, input_shape=shape))
                if dev == "cpu" and b == 1 and not a.no_onnx:
                    try: r["onnx_cpu_ms_b1"] = onnx_cpu_latency(m, shape)
                    except Exception as e: r["onnx_error"] = str(e)[:80]
                rows.append(r); print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items() if k in ("model", "device", "batch", "lat_ms_median", "energy_mj_per_img", "onnx_cpu_ms_b1")}, flush=True)
    df = pd.DataFrame(rows)
    if "dense" in set(df.model):
        for (dv, b), g in df.groupby(["device", "batch"]):
            d0 = g[g.model == "dense"].lat_ms_median.iloc[0]
            df.loc[g.index, "speedup_vs_dense"] = d0 / g.lat_ms_median
    df.to_csv(a.out, index=False); print("saved", a.out)


if __name__ == "__main__":
    main()
