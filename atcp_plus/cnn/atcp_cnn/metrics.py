"""Params / FLOPs(MACs) / latency / memory / energy / file size."""
from __future__ import annotations
import io, statistics, threading, time
import torch
import torch.nn as nn


def count_params(model: nn.Module) -> int:
    return sum(p.numel() for p in model.parameters())


@torch.no_grad()
def count_macs(model: nn.Module, input_shape=(1, 3, 32, 32)) -> int:
    """Multiply-accumulates of Conv2d + Linear for one sample."""
    total = [0]
    hooks = []

    def conv_hook(m, i, o):
        total[0] += o.numel() // o.shape[0] * (m.in_channels // m.groups) * m.kernel_size[0] * m.kernel_size[1]

    def lin_hook(m, i, o):
        total[0] += m.in_features * m.out_features

    for m in model.modules():
        if isinstance(m, nn.Conv2d): hooks.append(m.register_forward_hook(conv_hook))
        elif isinstance(m, nn.Linear): hooks.append(m.register_forward_hook(lin_hook))
    was = model.training; model.eval()
    p = next(model.parameters())
    model(torch.zeros(input_shape, device=p.device, dtype=p.dtype))
    model.train(was)
    for h in hooks: h.remove()
    return int(total[0])


def model_size_mb(model: nn.Module) -> float:
    buf = io.BytesIO(); torch.save(model.state_dict(), buf)
    return buf.tell() / 1e6


@torch.no_grad()
def bench_latency(model: nn.Module, device: str, batch: int = 1, iters: int = 100, warmup: int = 20,
                  input_shape=(3, 32, 32), threads: int | None = None) -> dict:
    """Median / p10 / p90 latency in ms per *batch* (and per image). Synchronises on CUDA."""
    if threads is not None and device == "cpu":
        torch.set_num_threads(threads)
    model = model.to(device).eval()
    x = torch.randn(batch, *input_shape, device=device)
    for _ in range(warmup):
        model(x)
    if device.startswith("cuda"):
        torch.cuda.synchronize(); torch.cuda.reset_peak_memory_stats()
    ts = []
    for _ in range(iters):
        t = time.perf_counter(); model(x)
        if device.startswith("cuda"): torch.cuda.synchronize()
        ts.append((time.perf_counter() - t) * 1e3)
    ts.sort()
    out = {"lat_ms_median": statistics.median(ts), "lat_ms_p10": ts[int(0.1 * len(ts))],
           "lat_ms_p90": ts[int(0.9 * len(ts)) - 1], "lat_ms_per_img": statistics.median(ts) / batch}
    if device.startswith("cuda"):
        out["peak_mem_mb"] = torch.cuda.max_memory_allocated() / 1e6
    return out


class GpuEnergy:
    """Integrates NVML power draw while a block runs. Needs `pip install nvidia-ml-py` and an NVIDIA GPU.
    Reports board energy (J) -- includes idle draw, so always compare dense vs pruned in the same session."""
    def __init__(self, interval: float = 0.02):
        self.interval, self.joules, self.ok = interval, float("nan"), False

    def __enter__(self):
        try:
            import pynvml
            pynvml.nvmlInit(); self._h = pynvml.nvmlDeviceGetHandleByIndex(0); self._nv = pynvml
            self._stop, self._samples = False, []
            def run():
                while not self._stop:
                    self._samples.append((time.perf_counter(), self._nv.nvmlDeviceGetPowerUsage(self._h) / 1000.0))
                    time.sleep(self.interval)
            self._t = threading.Thread(target=run, daemon=True); self._t.start(); self.ok = True
        except Exception:
            self.ok = False
        return self

    def __exit__(self, *a):
        if not self.ok: return
        self._stop = True; self._t.join()
        s = self._samples
        self.joules = sum((s[i + 1][0] - s[i][0]) * 0.5 * (s[i][1] + s[i + 1][1]) for i in range(len(s) - 1)) if len(s) > 1 else float("nan")


def energy_per_image(model, device="cuda", batch=256, seconds=8.0, input_shape=(3, 32, 32)) -> dict:
    model = model.to(device).eval(); x = torch.randn(batch, *input_shape, device=device)
    with torch.no_grad():
        for _ in range(10): model(x)
        torch.cuda.synchronize(); n = 0
        with GpuEnergy() as g:
            t0 = time.perf_counter()
            while time.perf_counter() - t0 < seconds:
                model(x); n += batch
            torch.cuda.synchronize()
    return {"energy_mj_per_img": g.joules / n * 1e3 if g.ok and n else float("nan"), "energy_ok": g.ok}
