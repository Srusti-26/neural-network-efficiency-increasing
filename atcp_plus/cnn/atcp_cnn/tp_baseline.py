"""Modern structural-pruning baseline: Torch-Pruning (DepGraph, Fang et al. CVPR 2023). Optional dependency."""
from __future__ import annotations
import copy
import torch
import torch.nn as nn
import torch.nn.functional as F


def tp_prune(model: nn.Module, kind: str, ratio: float, calib_loader, device: str, input_shape=(3, 32, 32)) -> nn.Module:
    import torch_pruning as tp
    model = copy.deepcopy(model).to(device).eval()
    example = torch.randn(1, *input_shape, device=device)
    ignored = [m for m in model.modules() if isinstance(m, nn.Linear)]              # keep the classifier's outputs
    if kind == "tp_magnitude":
        imp = tp.importance.MagnitudeImportance(p=1)
    elif kind == "tp_taylor":
        imp = tp.importance.TaylorImportance()
    else:
        raise ValueError(kind)
    kw = dict(importance=imp, pruning_ratio=ratio, ignored_layers=ignored)
    try:
        pruner = tp.pruner.MetaPruner(model, example, max_pruning_ratio=0.92, **kw)
    except TypeError:
        pruner = tp.pruner.MetaPruner(model, example, **kw)
    if kind == "tp_taylor":
        for b, (x, y) in enumerate(calib_loader):
            if b >= 2: break
            F.cross_entropy(model(x.to(device)), y.to(device)).backward()
    pruner.step()
    model.zero_grad(set_to_none=True)
    for p in model.parameters(): p.requires_grad_(True)
    return model
