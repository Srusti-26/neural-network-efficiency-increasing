"""ATCP++ channel pruning for CNNs: selection + ridge compensation, plus the baselines it is compared to.

Selection rules (all produce the set of channels to KEEP for one chain):
  magnitude  L1 norm of the conv filter                       (Li et al. 2017, data-free)
  bnscale    |BatchNorm gamma|                                  (slimming-style score without sparsity training)
  taylor     |mean(activation * gradient)|                     (Molchanov et al. 2017)
  hrank      mean rank of the feature maps                     (Lin et al. 2020)
  thinet     greedy removal minimising the energy of the removed contribution to the next layer (Luo et al. 2017)
  qrw        ATCP++: pivoted Cholesky/QR on the covariance of next-layer INPUTS, columns scaled by outgoing-weight norm
  random     control
Compensation ('ridge'): each removed channel's contribution to the next layer is re-expressed on the survivors by ridge
regression on calibration activations (== least-squares output reconstruction, He et al. 2017, with intercept & ridge).
"""
from __future__ import annotations
import copy
import math
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from .models import Chain, get, put

SELECTORS = ["magnitude", "bnscale", "taylor", "hrank", "thinet", "qrw", "random"]


# ---------------------------------------------------------------- statistics
def _in_channels(nxt: nn.Module, hw: int) -> int:
    return nxt.in_channels if isinstance(nxt, nn.Conv2d) else nxt.in_features // hw


def _w3(nxt: nn.Module, hw: int) -> torch.Tensor:
    """Next-layer weight as (O, C, positions)."""
    if isinstance(nxt, nn.Conv2d):
        return nxt.weight.data.reshape(nxt.out_channels, nxt.in_channels, -1)
    return nxt.weight.data.reshape(nxt.out_features, -1, hw)


def _rows(X: torch.Tensor, C: int, hw: int) -> torch.Tensor:
    if X.dim() == 4:
        return X.permute(0, 2, 3, 1).reshape(-1, C)
    return X.reshape(X.shape[0], C, hw).permute(0, 2, 1).reshape(-1, C)


@torch.no_grad()
def collect_gram(model, chain: Chain, loader, device):
    """Streaming Gram matrix G=X^T X, channel sums s and row count n of the INPUT of the next layer."""
    nxt = get(model, chain.nxt); C = _in_channels(nxt, chain.hw)
    G = torch.zeros(C, C, dtype=torch.float64, device=device); s = torch.zeros(C, dtype=torch.float64, device=device)
    n = [0]

    def hook(m, args):
        R = _rows(args[0].detach().float(), C, chain.hw)
        G.add_((R.T @ R).double()); s.add_(R.sum(0).double()); n[0] += R.shape[0]

    h = nxt.register_forward_pre_hook(hook)
    model.eval()
    for x, _ in loader:
        model(x.to(device))
    h.remove()
    return G, s, n[0]


# ---------------------------------------------------------------- selectors
def pivoted_cholesky_order(S: np.ndarray, k: int) -> np.ndarray:
    """Greedy pivoting on a PSD matrix = Businger-Golub column pivoting of a factor of S."""
    C = S.shape[0]; d = np.diag(S).copy(); L = np.zeros((C, min(k, C))); order: list[int] = []
    avail = np.ones(C, bool); scale = max(d.max(), 1e-30)
    for t in range(min(k, C)):
        dd = np.where(avail, d, -np.inf); j = int(np.argmax(dd))
        if dd[j] <= 1e-12 * scale:                                  # nothing left to explain: fill by energy
            rest = [i for i in np.argsort(-np.diag(S), kind="stable") if avail[i]]
            order += [int(i) for i in rest[: k - len(order)]]
            break
        order.append(j); avail[j] = False
        L[:, t] = (S[:, j] - L[:, :t] @ L[j, :t]) / math.sqrt(d[j])
        d -= L[:, t] ** 2
    return np.array(order[:k], dtype=int)


def select_qrw(G, s, n, W3, k) -> np.ndarray:
    Gn, sn = G.cpu().numpy(), s.cpu().numpy()
    cov = (Gn - np.outer(sn, sn) / n) / n
    w = W3.pow(2).sum((0, 2)).sqrt().cpu().double().numpy()
    return np.sort(pivoted_cholesky_order(cov * np.outer(w, w), k))


def thinet_keep(Gram: np.ndarray, k: int) -> np.ndarray:
    """Greedy removal set T minimising ||sum_{i in T} y_i||^2 from the contribution Gram matrix."""
    C = Gram.shape[0]; avail = np.ones(C, bool); T: list[int] = []; srow = np.zeros(C); dg = np.diag(Gram)
    for _ in range(C - k):
        cost = 2 * srow + dg; cost[~avail] = np.inf
        j = int(np.argmin(cost)); T.append(j); avail[j] = False; srow += Gram[:, j]
    return np.flatnonzero(avail)


@torch.no_grad()
def thinet_scores_gram(model, chain: Chain, loader, device, n_img: int = 64, n_samp: int = 4096, seed: int = 0):
    """Gram matrix of per-input-channel contributions y_c to the next layer's pre-activation (sampled positions)."""
    nxt = get(model, chain.nxt); C = _in_channels(nxt, chain.hw); W3 = _w3(nxt, chain.hw)
    cap = []
    h = nxt.register_forward_pre_hook(lambda m, a: cap.append(a[0].detach().float()))
    model.eval(); got = 0
    for x, _ in loader:
        model(x.to(device)); got += len(x)
        if got >= n_img: break
    h.remove()
    X = torch.cat(cap)[:n_img]
    rng = torch.Generator().manual_seed(seed); Ys = []; idx = None
    for c in range(C):
        if isinstance(nxt, nn.Conv2d):
            y = F.conv2d(X[:, c:c + 1], nxt.weight[:, c:c + 1], None, nxt.stride, nxt.padding, nxt.dilation)
        else:
            Xc = X.reshape(X.shape[0], C, -1)[:, c, :]                      # (B, hw)
            y = Xc @ W3[:, c, :].T                                          # (B, O)
        y = y.reshape(-1)
        if idx is None:
            idx = torch.randperm(len(y), generator=rng)[: min(n_samp, len(y))].to(y.device)
        Ys.append(y[idx].double())
    Y = torch.stack(Ys)                                                      # (C, S)
    return (Y @ Y.T).cpu().numpy()


def taylor_scores(model, chain: Chain, loader, device, max_batches: int = 4) -> np.ndarray:
    act = get(model, chain.act); C = get(model, chain.conv).out_channels
    acc = torch.zeros(C, device=device, dtype=torch.float64); cnt = 0
    store = {}

    def fwd(m, i, o):
        store["a"] = o
        o.register_hook(lambda g: store.__setitem__("g", g))

    h = act.register_forward_hook(fwd)
    model.eval()
    for b, (x, y) in enumerate(loader):
        if b >= max_batches: break
        with torch.enable_grad():
            model.zero_grad(set_to_none=True)
            loss = F.cross_entropy(model(x.to(device)), y.to(device)); loss.backward()
        a, g = store["a"].detach(), store["g"]
        acc += (a * g).mean((2, 3)).abs().sum(0).double(); cnt += a.shape[0]
    h.remove(); model.zero_grad(set_to_none=True)
    return (acc / max(cnt, 1)).cpu().numpy()


@torch.no_grad()
def hrank_scores(model, chain: Chain, loader, device, n_img: int = 64) -> np.ndarray:
    act = get(model, chain.act); cap = []
    h = act.register_forward_hook(lambda m, i, o: cap.append(o.detach().float()))
    model.eval(); got = 0
    for x, _ in loader:
        model(x.to(device)); got += len(x)
        if got >= n_img: break
    h.remove()
    O = torch.cat(cap)[:n_img]
    return torch.linalg.matrix_rank(O).float().mean(0).cpu().numpy()


# ---------------------------------------------------------------- compensation + surgery
@torch.no_grad()
def ridge_compensation(G, s, n, keep: np.ndarray, W3: torch.Tensor, ridge: float):
    """Return (W3_new [O,|K|,P], bias_shift [O]) so that A_R ~ A_K M + c is folded into the next layer."""
    C = G.shape[0]
    K = torch.as_tensor(keep, device=G.device); Rm = torch.ones(C, dtype=torch.bool, device=G.device); Rm[K] = False
    R = torch.nonzero(Rm).flatten()
    if len(R) == 0:
        return W3[:, K, :].clone(), torch.zeros(W3.shape[0], device=W3.device)
    k = len(K)
    Gaug = torch.zeros(k + 1, k + 1, dtype=torch.float64, device=G.device)
    Gaug[:k, :k] = G[K][:, K]; Gaug[:k, k] = s[K]; Gaug[k, :k] = s[K]; Gaug[k, k] = n
    reg = ridge * torch.diagonal(Gaug)[:k].mean()
    Gaug[:k, :k] += reg * torch.eye(k, dtype=torch.float64, device=G.device)
    Gaug += 1e-10 * torch.eye(k + 1, dtype=torch.float64, device=G.device)
    rhs = torch.cat([G[K][:, R], s[R].unsqueeze(0)], 0)                      # (k+1, |R|)
    B = torch.linalg.solve(Gaug, rhs).to(W3.dtype)
    M, c = B[:-1], B[-1]                                                      # (k,|R|), (|R|)
    WR = W3[:, R, :]
    Wn = W3[:, K, :] + torch.einsum("orp,kr->okp", WR, M)
    shift = torch.einsum("orp,r->o", WR, c)
    return Wn, shift


@torch.no_grad()
def apply_surgery(model, chain: Chain, keep: np.ndarray, W3_new: torch.Tensor, shift: torch.Tensor | None):
    conv, bn, nxt = get(model, chain.conv), get(model, chain.bn), get(model, chain.nxt)
    dev = conv.weight.device; K = torch.as_tensor(keep, device=dev); k = len(K)
    nc = nn.Conv2d(conv.in_channels, k, conv.kernel_size, conv.stride, conv.padding, conv.dilation, 1, conv.bias is not None).to(dev)
    nc.weight.copy_(conv.weight[K])
    if conv.bias is not None: nc.bias.copy_(conv.bias[K])
    nb = nn.BatchNorm2d(k, bn.eps, bn.momentum, bn.affine, bn.track_running_stats).to(dev)
    nb.weight.copy_(bn.weight[K]); nb.bias.copy_(bn.bias[K])
    nb.running_mean.copy_(bn.running_mean[K]); nb.running_var.copy_(bn.running_var[K]); nb.num_batches_tracked.copy_(bn.num_batches_tracked)
    nc.train(conv.training); nb.train(bn.training)
    put(model, chain.conv, nc); put(model, chain.bn, nb)
    if isinstance(nxt, nn.Conv2d):
        nn_ = nn.Conv2d(k, nxt.out_channels, nxt.kernel_size, nxt.stride, nxt.padding, nxt.dilation, 1, nxt.bias is not None).to(dev)
        nn_.weight.copy_(W3_new.reshape(nxt.out_channels, k, *nxt.kernel_size))
        if nxt.bias is not None:
            nn_.bias.copy_(nxt.bias)
            if shift is not None: nn_.bias.add_(shift)
        elif shift is not None:                                                # conv without bias: fold into the BN after it
            get(model, chain.nxt_bn).running_mean.sub_(shift)
    else:
        nn_ = nn.Linear(k * chain.hw, nxt.out_features, nxt.bias is not None).to(dev)
        nn_.weight.copy_(W3_new.reshape(nxt.out_features, k * chain.hw))
        if nxt.bias is not None:
            nn_.bias.copy_(nxt.bias)
            if shift is not None: nn_.bias.add_(shift)
    nn_.train(nxt.training)
    put(model, chain.nxt, nn_)


# ---------------------------------------------------------------- driver
def keep_count(C: int, ratio: float, floor_frac: float = 0.08, min_keep: int = 2) -> int:
    return int(max(min_keep, math.ceil(floor_frac * C), round(C * (1.0 - ratio))))


def prune_model(model: nn.Module, sel: str, ratio: float, comp: bool, calib_loader, device: str,
                ridge: float = 1e-3, floor_frac: float = 0.08, seed: int = 0) -> tuple[nn.Module, dict]:
    """Prune every chain of `model` by `ratio` (fraction of channels removed per chain, floored). Sequential: each chain
    is scored/compensated on the already-pruned upstream network. Returns a pruned COPY and info."""
    assert sel in SELECTORS, sel
    model = copy.deepcopy(model).to(device).eval()
    rng = np.random.default_rng(seed); kept = {}; kept_idx = {}
    for chain in model.chains():
        conv = get(model, chain.conv); nxt = get(model, chain.nxt); C = conv.out_channels
        k = keep_count(C, ratio, floor_frac)
        if k >= C:
            kept[chain.name] = C; kept_idx[chain.name] = np.arange(C); continue
        W3 = _w3(nxt, chain.hw)
        stats = collect_gram(model, chain, calib_loader, device) if (comp or sel == "qrw") else None
        if sel == "magnitude":
            sc = conv.weight.data.abs().sum((1, 2, 3)).cpu().numpy()
        elif sel == "bnscale":
            sc = get(model, chain.bn).weight.data.abs().cpu().numpy()
        elif sel == "taylor":
            sc = taylor_scores(model, chain, calib_loader, device)
        elif sel == "hrank":
            sc = hrank_scores(model, chain, calib_loader, device)
        elif sel == "random":
            sc = rng.random(C)
        if sel in ("magnitude", "bnscale", "taylor", "hrank", "random"):
            keep = np.sort(np.argsort(-sc, kind="stable")[:k])
        elif sel == "thinet":
            keep = thinet_keep(thinet_scores_gram(model, chain, calib_loader, device, seed=seed), k)
        else:
            keep = select_qrw(*stats, W3, k)
        if comp:
            Wn, shift = ridge_compensation(*stats, keep, W3, ridge)
        else:
            Wn, shift = W3[:, torch.as_tensor(keep, device=W3.device), :].clone(), None
        apply_surgery(model, chain, keep, Wn, shift)
        kept[chain.name] = int(k); kept_idx[chain.name] = np.asarray(keep)
    return model, {"kept": kept, "kept_idx": kept_idx}
