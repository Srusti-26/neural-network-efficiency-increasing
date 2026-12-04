from __future__ import annotations
import copy, math, time
import torch
import torch.nn as nn
import torch.nn.functional as F


@torch.no_grad()
def evaluate(model, loader, device) -> tuple[float, float]:
    model.eval(); correct = n = 0; loss = 0.0
    for x, y in loader:
        x, y = x.to(device), y.to(device)
        o = model(x); loss += F.cross_entropy(o, y, reduction="sum").item()
        correct += (o.argmax(1) == y).sum().item(); n += len(y)
    return correct / n, loss / n


@torch.no_grad()
def bn_recalibrate(model, loader, device, max_batches: int = 8):
    """Reset BatchNorm running statistics from a few forward passes (no labels, no gradient steps)."""
    bns = [m for m in model.modules() if isinstance(m, nn.BatchNorm2d)]
    saved = [m.momentum for m in bns]
    for m in bns: m.reset_running_stats(); m.momentum = None          # cumulative average
    model.train()
    for i, (x, _) in enumerate(loader):
        if i >= max_batches: break
        model(x.to(device))
    for m, mo in zip(bns, saved): m.momentum = mo
    model.eval()


def train_epochs(model, loader, device, epochs: int, lr: float, wd: float = 5e-4, momentum: float = 0.9,
                 schedule: str = "cosine", amp: bool | None = None, log=None) -> float:
    """SGD+Nesterov. schedule: 'cosine' (fine-tuning; lr -> 0) or 'onecycle' (dense training)."""
    if epochs <= 0:
        return float("nan")
    amp = (device.startswith("cuda") if amp is None else amp) and device.startswith("cuda")
    opt = torch.optim.SGD(model.parameters(), lr=lr, momentum=momentum, weight_decay=wd, nesterov=True)
    steps = epochs * len(loader)
    sched = (torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=lr, total_steps=steps, pct_start=0.2)
             if schedule == "onecycle" else torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=steps))
    try:
        scaler = torch.amp.GradScaler('cuda', enabled=amp)
    except (AttributeError, TypeError):
        scaler = torch.cuda.amp.GradScaler(enabled=amp)
    last = float("nan")
    for ep in range(epochs):
        model.train(); tot = n = 0
        for x, y in loader:
            x, y = x.to(device, non_blocking=True), y.to(device, non_blocking=True)
            opt.zero_grad(set_to_none=True)
            with torch.autocast(device_type="cuda", dtype=torch.float16, enabled=amp):
                loss = F.cross_entropy(model(x), y)
            scaler.scale(loss).backward(); scaler.step(opt); scaler.update(); sched.step()
            tot += loss.item() * len(y); n += len(y)
        last = tot / n
        if log: log(ep + 1, epochs, last)
    model.eval()
    return last
