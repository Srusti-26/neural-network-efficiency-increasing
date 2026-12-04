"""ATCP++ : an improved, collapse-safe structural pruning pipeline.

Why this exists (diagnosis from the 10-seed Task A+B results):
  * The causal/chaos signal never beat plain magnitude/L1/Taylor under the same
    allocation, and the hard AND-gate was empty on most seeds.
  * The dominant failure was the layer allocator: a near-binary choice that could
    leave 2 neurons in a layer and make fine-tuning collapse to one class.

ATCP++ keeps what worked (layer-wise allocation, structural rebuild, Granger
signal as one ingredient) and fixes what failed:

  1. HYBRID SCORE   rank-fusion of first-order Taylor sensitivity, L1 weight norm
                    (in+out) and the Granger causal strength -log10(p).
                    Rank fusion = scale-free, no tuned weights.
  2. SAFE ALLOCATION  per-layer rates from layer sensitivity, damped by gamma,
                    with a hard floor on neurons kept per layer, water-filled so
                    the size-weighted mean rate equals the target. No collapse
                    to 2 neurons by construction.
  3. RIDGE COMPENSATION  removed neurons' contribution to the next layer is
                    re-expressed through the surviving neurons (ridge regression
                    on training activations), so the pruned net starts close to
                    the dense function before any fine-tuning.
  4. ITERATIVE SCHEDULE  prune in T gradual steps, re-scoring each step, with the
                    SAME total fine-tune epoch budget as the one-shot baselines.
  5. DISTILLATION   fine-tune against the dense model's softened outputs.

No component uses test data. Hyper-parameters are fixed a priori (PlusConfig
defaults) or chosen on a validation split carved from TRAINING data only.
"""

from __future__ import annotations

import copy
from dataclasses import dataclass, field, replace

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torch.nn.functional as F
from scipy.stats import rankdata

from src.model import MLP
from src.pruning import compute_taylor_importance


# --------------------------------------------------------------------------
# configuration
# --------------------------------------------------------------------------
@dataclass(frozen=True)
class PlusConfig:
    components: tuple = ("taylor", "l1", "causal")   # any of taylor,l1,causal,magnitude
    alloc: str = "sens"        # "sens" (sensitivity-aware) | "uniform"
    gamma: float = 0.5         # damping of the sensitivity preference
    floor_frac: float = 0.08   # min fraction of each layer kept (chosen on a TRAIN-derived
                               # validation split, see dev sweep: >= larger floors everywhere
                               # it is reachable, and reaches the high-compression regime)
    min_keep: int = 2          # absolute floor on neurons kept per layer
    steps: int = 3             # iterative pruning steps (1 = one-shot)
    compensate: bool = True    # ridge compensation
    ridge: float = 1e-3        # relative ridge strength
    distill: bool = True
    distill_alpha: float = 0.5
    distill_temp: float = 2.0
    lr_mult: float = 1.0       # fine-tune lr multiplier (compensated init is already close to dense)
    select: str = "score"      # "score" = rank-fused scores computed once per step on the pre-pruning net;
                               # "qrw_seq" / "omp_seq" = selection done layer by layer INSIDE the
                               # compensation loop, on the already-compensated upstream activations


# FINAL registry (declared BEFORE any test-set run; selection used validation splits
# carved from TRAIN data only, see dev rounds 1-2 in the report).
#   atcp_plus = Taylor score + floor-guarded UNIFORM allocation + ridge compensation,
#               one-shot, plain fine-tune   (simplest variant within noise of the best)
_LEAN = dict(alloc="uniform", steps=1, distill=False)
PLUS_METHODS: dict[str, PlusConfig] = {
    # FINAL (v3). Everything chosen on validation splits of TRAIN data (dev seeds 1001-1010):
    # QR-weighted reconstruction selection, uniform floor-guarded allocation, ridge compensation,
    # fine-tune lr x16 (validation optimum; every baseline got its own validation-optimal lr too).
    "atcp_plus":          PlusConfig(components=("qrw",), lr_mult=16.0, **_LEAN),
    "atcp_plus_omp":      PlusConfig(components=("omp",), lr_mult=16.0, **_LEAN),     # target-aware selector variant
    "atcp_plus_lr1":      PlusConfig(components=("qrw",), lr_mult=1.0, **_LEAN),      # v2: original fine-tune protocol
    # ablations / controls at the same lr as the final method
    "atcp_plus_nocomp":   PlusConfig(components=("qrw",), lr_mult=16.0, compensate=False, **_LEAN),
    "plus_random":        PlusConfig(components=("random",), lr_mult=16.0, **_LEAN),
}


# development-only variants (used on a validation split carved from TRAIN data to
# choose the floor; never selected by test accuracy)
DEV_METHODS: dict[str, PlusConfig] = {
    "dev_floor25": PlusConfig(floor_frac=0.25, min_keep=4),
    "dev_floor15": PlusConfig(floor_frac=0.15, min_keep=3),
    "dev_floor08": PlusConfig(floor_frac=0.08, min_keep=2),
    "dev_floor00": PlusConfig(floor_frac=0.0, min_keep=2),
    # round 2: lean pipeline = uniform allocation + one-shot + no distillation; vary scoring
    "lean_taylor":           PlusConfig(components=("taylor",), alloc="uniform", steps=1, distill=False),
    "lean_taylor_l1":        PlusConfig(components=("taylor", "l1"), alloc="uniform", steps=1, distill=False),
    "lean_taylor_l1_causal": PlusConfig(components=("taylor", "l1", "causal"), alloc="uniform", steps=1, distill=False),
    "lean_magnitude":        PlusConfig(components=("magnitude",), alloc="uniform", steps=1, distill=False),
    "lean_qr":               PlusConfig(components=("qr",), alloc="uniform", steps=1, distill=False),
    "lean_qrw":              PlusConfig(components=("qrw",), alloc="uniform", steps=1, distill=False),
    "lean_qrw_mag":          PlusConfig(components=("qrw", "magnitude"), alloc="uniform", steps=1, distill=False),
    "r4_qrw":        PlusConfig(components=("qrw",), **dict(alloc="uniform", steps=1, distill=False)),
    "r4_qrw_seq":    PlusConfig(select="qrw_seq", alloc="uniform", steps=1, distill=False),
    "r4_omp":        PlusConfig(components=("omp",), alloc="uniform", steps=1, distill=False),
    "r4_omp_seq":    PlusConfig(select="omp_seq", alloc="uniform", steps=1, distill=False),
    "r5_qrw_lr03":     PlusConfig(components=("qrw",), lr_mult=0.3, alloc="uniform", steps=1, distill=False),
    "r5_qrw_lr01":     PlusConfig(components=("qrw",), lr_mult=0.1, alloc="uniform", steps=1, distill=False),
    "r5_qrw_lr03_kd":  PlusConfig(components=("qrw",), lr_mult=0.3, alloc="uniform", steps=1, distill=True),
    "r5_omp_lr03":     PlusConfig(components=("omp",), lr_mult=0.3, alloc="uniform", steps=1, distill=False),
    "r5_qrw_lr03_it3": PlusConfig(components=("qrw",), lr_mult=0.3, alloc="uniform", steps=3, distill=False),
    "r6_qrw_lr2":  PlusConfig(components=("qrw",), lr_mult=2.0, alloc="uniform", steps=1, distill=False),
    "r6_qrw_lr4":  PlusConfig(components=("qrw",), lr_mult=4.0, alloc="uniform", steps=1, distill=False),
    "r6_omp_lr2":  PlusConfig(components=("omp",), lr_mult=2.0, alloc="uniform", steps=1, distill=False),
    "r6_omp_lr4":  PlusConfig(components=("omp",), lr_mult=4.0, alloc="uniform", steps=1, distill=False),
    "r7_qrw_lr8":  PlusConfig(components=("qrw",), lr_mult=8.0, alloc="uniform", steps=1, distill=False),
    "r8_qrw_lr16": PlusConfig(components=("qrw",), lr_mult=16.0, alloc="uniform", steps=1, distill=False),
    "r9_qrw_lr32": PlusConfig(components=("qrw",), lr_mult=32.0, alloc="uniform", steps=1, distill=False),
    "ctl_magnitude_lr16": PlusConfig(components=("magnitude",), lr_mult=16.0, alloc="uniform", steps=1, distill=False),
    "ctl_taylor_lr16":    PlusConfig(components=("taylor",), lr_mult=16.0, alloc="uniform", steps=1, distill=False),
    "ctl_l1_lr16":        PlusConfig(components=("l1",), lr_mult=16.0, alloc="uniform", steps=1, distill=False),
    "ctl_thinet_lr16":    PlusConfig(select="thinet_seq", lr_mult=16.0, alloc="uniform", steps=1, distill=False),
    "lean_taylor_distill":   PlusConfig(components=("taylor",), alloc="uniform", steps=1, distill=True),
}


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------
def _linears(model: MLP) -> list[nn.Linear]:
    return [m for m in model.net if isinstance(m, nn.Linear)]


def _rank01(x: np.ndarray) -> np.ndarray:
    """Average-rank normalised to (0, 1]; ties share a rank (many causal
    strengths are exactly 0, they must not be ordered arbitrarily)."""
    return rankdata(x, method="average") / len(x)


def static_causal_scores(causality_df: pd.DataFrame, hidden_dims: list[int]) -> list[np.ndarray]:
    """-log10(Granger p) on the ORIGINAL dense network, 0 for non-stationary
    neurons (their Granger test is not valid). One array per hidden layer."""
    out = []
    for l, width in enumerate(hidden_dims):
        s = np.zeros(width)
        for i in range(width):
            key = f"hidden_{l}_n{i}"
            if key in causality_df.index:
                row = causality_df.loc[key]
                if bool(row["stationary"]):
                    s[i] = -np.log10(max(float(row["granger_pvalue"]), 1e-12))
        out.append(s)
    return out


def _l1_scores(model: MLP) -> list[np.ndarray]:
    lin = _linears(model)
    out = []
    for l in range(len(lin) - 1):
        w_in = lin[l].weight.data.abs().cpu().numpy()
        w_out = lin[l + 1].weight.data.abs().cpu().numpy()
        out.append((w_in.sum(1) + w_out.sum(0)) / (w_in.shape[1] + w_out.shape[0]))
    return out


def _magnitude_scores(model: MLP) -> list[np.ndarray]:
    return [m.weight.data.abs().mean(1).cpu().numpy() for m in _linears(model)[:-1]]


def select_omp(A: np.ndarray, W_next: np.ndarray, k: int) -> np.ndarray:
    """Target-aware selection (simultaneous orthogonal matching pursuit): greedily pick the
    neurons whose activations best reconstruct the NEXT layer's pre-activation
    Z = A W_next^T, orthogonalising after each pick so duplicates / near-duplicates of an
    already chosen neuron have ~0 gain. Returns indices in selection order."""
    Ac = A - A.mean(0, keepdims=True)
    N, d = Ac.shape
    R = Ac @ W_next.T                                   # N x out, residual to explain
    Ap = Ac.copy()
    avail = np.ones(d, bool)
    chosen: list[int] = []
    base_norm = (Ac ** 2).sum(0)
    for _ in range(min(k, d)):
        nrm = (Ap ** 2).sum(0)
        gain = ((Ap.T @ R) ** 2).sum(1) / np.maximum(nrm, 1e-12)
        gain[(~avail) | (nrm < 1e-10)] = -1.0
        j = int(np.argmax(gain))
        if gain[j] <= 0:                                # nothing informative left -> fill by raw energy
            rest = [i for i in np.argsort(-base_norm, kind="stable") if avail[i]]
            chosen.extend(int(i) for i in rest[: k - len(chosen)])
            break
        q = Ap[:, j] / np.sqrt(nrm[j])
        chosen.append(j); avail[j] = False
        R = R - np.outer(q, q @ R)
        Ap = Ap - np.outer(q, q @ Ap)
    return np.array(chosen, dtype=int)


def select_qrw(A: np.ndarray, W_next: np.ndarray, k: int) -> np.ndarray:
    from scipy.linalg import qr
    Ac = (A - A.mean(0, keepdims=True)) * np.linalg.norm(W_next, axis=0, keepdims=True)
    piv = qr(Ac, mode="r", pivoting=True)[-1]
    return np.array(piv[:k], dtype=int)


def select_thinet(A: np.ndarray, W_next: np.ndarray, k: int) -> np.ndarray:
    """ThiNet-style greedy selection (Luo et al., 2017) adapted to MLP neurons: grow the REMOVAL set T by
    repeatedly adding the neuron that minimises || sum_{i in T} a_i W[:, i] ||_F^2 (the energy of the removed
    contribution to the next layer's pre-activation). Returns the kept indices (complement of T)."""
    N, d = A.shape
    n_remove = d - k
    S = np.zeros((N, W_next.shape[0]))
    T: list[int] = []
    avail = np.ones(d, bool)
    cn = (A ** 2).sum(0) * (W_next ** 2).sum(0)                 # ||C_j||^2
    for _ in range(n_remove):
        cross = (A * (S @ W_next)).sum(0)                        # <S, C_j>
        cost = 2.0 * cross + cn
        cost[~avail] = np.inf
        j = int(np.argmin(cost))
        T.append(j); avail[j] = False
        S = S + np.outer(A[:, j], W_next[:, j])
    return np.flatnonzero(avail)


_SELECTORS = {"qrw_seq": select_qrw, "omp_seq": select_omp, "thinet_seq": select_thinet}


def _omp_scores(model: MLP, X: torch.Tensor) -> list[np.ndarray]:
    lin = _linears(model)
    a = X.double().cpu().numpy()
    out = []
    for l in range(len(lin) - 1):
        a = np.maximum(a @ lin[l].weight.data.double().cpu().numpy().T + lin[l].bias.data.double().cpu().numpy(), 0.0)
        order = select_omp(a, lin[l + 1].weight.data.double().cpu().numpy(), a.shape[1])
        sc = np.empty(a.shape[1]); sc[order] = 1.0 - np.arange(len(order)) / a.shape[1]
        out.append(sc)
    return out


def _qr_scores(model: MLP, X: torch.Tensor, weighted: bool) -> list[np.ndarray]:
    """Reconstruction-oriented selection: pivoted QR on the (centred) post-ReLU activation
    matrix picks neurons that best span all the others, i.e. the ones whose removed
    siblings can be re-expressed by ridge compensation with least error. If `weighted`,
    columns are scaled by the norm of the neuron's outgoing weights (its influence on the
    next layer). Score = 1 - pivot position / n (earlier pivot = more important)."""
    from scipy.linalg import qr
    lin = _linears(model)
    a = X.double().cpu().numpy()
    out = []
    for l in range(len(lin) - 1):
        a = np.maximum(a @ lin[l].weight.data.double().cpu().numpy().T + lin[l].bias.data.double().cpu().numpy(), 0.0)
        A = a - a.mean(0, keepdims=True)
        if weighted:
            A = A * np.linalg.norm(lin[l + 1].weight.data.double().cpu().numpy(), axis=0, keepdims=True)
        piv = qr(A, mode="r", pivoting=True)[-1]
        sc = np.empty(A.shape[1])
        sc[piv] = 1.0 - np.arange(A.shape[1]) / A.shape[1]
        out.append(sc)
    return out


def hybrid_scores(model: MLP, X: torch.Tensor, y: torch.Tensor, comps: tuple,
                  causal_static: list[np.ndarray] | None, alive: list[np.ndarray],
                  rng: np.random.Generator | None = None) -> list[np.ndarray]:
    """Rank-fused score per hidden layer for the CURRENT (possibly already
    pruned) model. `alive[l]` maps current neuron j -> original index, so the
    static causal scores follow the neurons through iterative pruning."""
    n_layers = len(_linears(model)) - 1
    parts: list[list[np.ndarray]] = [[] for _ in range(n_layers)]
    if "taylor" in comps:
        t = compute_taylor_importance(model, X, y)
        for l in range(n_layers):
            parts[l].append(_rank01(t[f"hidden_{l}"]))
    if "l1" in comps:
        for l, s in enumerate(_l1_scores(model)):
            parts[l].append(_rank01(s))
    if "magnitude" in comps:
        for l, s in enumerate(_magnitude_scores(model)):
            parts[l].append(_rank01(s))
    if "qr" in comps:
        for l, sc in enumerate(_qr_scores(model, X, weighted=False)):
            parts[l].append(sc)
    if "qrw" in comps:
        for l, sc in enumerate(_qr_scores(model, X, weighted=True)):
            parts[l].append(sc)
    if "omp" in comps:
        for l, sc in enumerate(_omp_scores(model, X)):
            parts[l].append(sc)
    if "random" in comps:
        rng = rng if rng is not None else np.random.default_rng(0)
        for l in range(n_layers):
            parts[l].append(_rank01(rng.random(model.hidden_dims[l])))
    if "causal" in comps:
        if causal_static is None:
            raise ValueError("'causal' component requested but no causality table given")
        for l in range(n_layers):
            parts[l].append(_rank01(causal_static[l][alive[l]]))
    return [np.mean(p, axis=0) for p in parts]


# --------------------------------------------------------------------------
# safe, sensitivity-aware allocation
# --------------------------------------------------------------------------
def keep_floor(width: int, cfg: PlusConfig) -> int:
    return int(min(width, max(cfg.min_keep, int(np.ceil(cfg.floor_frac * width)))))


def allocate_keep_counts(widths: list[int], sens: list[float], target_pct: float,
                         cfg: PlusConfig) -> list[int]:
    """Per-layer #neurons to keep. Size-weighted mean removal rate == target_pct
    whenever feasible under the per-layer floors (otherwise the floors win and
    the target is under-shot -- by design, never the other way round)."""
    widths_a = np.asarray(widths, float)
    floors = np.array([keep_floor(w, cfg) for w in widths])
    max_rate = 100.0 * (1.0 - floors / widths_a)

    if cfg.alloc == "uniform":
        pref = np.ones(len(widths))
    else:
        s = np.maximum(np.asarray(sens, float), 1e-12)
        pref = (s / s.mean()) ** (-cfg.gamma)        # sensitive layer -> pruned less

    def avg(scale: float) -> float:
        return float(np.average(np.minimum(pref * scale, max_rate), weights=widths_a))

    lo, hi = 0.0, 1e6
    if avg(hi) <= target_pct:                       # infeasible: everything at its cap
        rates = max_rate
    else:
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            if avg(mid) < target_pct:
                lo = mid
            else:
                hi = mid
        rates = np.minimum(pref * hi, max_rate)

    keep = np.rint(widths_a * (1.0 - rates / 100.0)).astype(int)
    keep = np.maximum(keep, floors)
    return [int(k) for k in np.minimum(keep, widths)]


# --------------------------------------------------------------------------
# ridge compensation + structural rebuild
# --------------------------------------------------------------------------
@torch.no_grad()
def _forward_hidden(Ws, bs, X: np.ndarray, layer: int) -> np.ndarray:
    """Post-ReLU activations of hidden `layer` for weight lists Ws/bs
    (only layers 0..layer are used)."""
    a = X
    for l in range(layer + 1):
        a = np.maximum(a @ Ws[l].T + bs[l], 0.0)
    return a


def prune_with_compensation(model: MLP, keep: list[np.ndarray] | None, X: torch.Tensor,
                            compensate: bool, ridge: float, selector: str | None = None,
                            k_list: list[int] | None = None, return_keep: bool = False):
    """Rebuild `model` keeping hidden neurons `keep[l]` (indices into the CURRENT
    layer). If `compensate`, the contribution of each removed neuron to the next
    layer is re-expressed on the survivors by ridge regression over X."""
    lin = _linears(model)
    Ws = [l.weight.data.double().cpu().numpy().copy() for l in lin]
    bs = [l.bias.data.double().cpu().numpy().copy() for l in lin]
    Xn = X.double().cpu().numpy()
    n_hidden = len(lin) - 1

    chosen_keep = []
    for l in range(n_hidden):
        if selector is not None:                      # sequential: select on the already-compensated net
            A_sel = _forward_hidden(Ws, bs, Xn, l)
            K = np.sort(_SELECTORS[selector](A_sel, Ws[l + 1], k_list[l]))
        else:
            K = np.asarray(sorted(keep[l]), dtype=int)
        chosen_keep.append(K)
        R = np.setdiff1d(np.arange(Ws[l].shape[0]), K)
        if compensate and len(R) > 0:
            A = _forward_hidden(Ws, bs, Xn, l)                    # N x d_l (before pruning layer l)
            AK = np.hstack([A[:, K], np.ones((A.shape[0], 1))])   # with intercept
            AR = A[:, R]
            G = AK.T @ AK
            reg = ridge * np.trace(G) / G.shape[0]
            Reg = reg * np.eye(G.shape[0])
            Reg[-1, -1] = 0.0                                      # do not shrink the intercept
            B = np.linalg.solve(G + Reg + 1e-10 * np.eye(G.shape[0]), AK.T @ AR)   # (|K|+1) x |R|
            M, c = B[:-1], B[-1]
            W_next = Ws[l + 1]
            WR = W_next[:, R]
            W_next[:, K] = W_next[:, K] + WR @ M.T
            bs[l + 1] = bs[l + 1] + WR @ c
        Ws[l] = Ws[l][K, :]
        bs[l] = bs[l][K]
        Ws[l + 1] = Ws[l + 1][:, K]

    new = MLP.from_dims(model.input_dim, [w.shape[0] for w in Ws[:-1]], model.output_dim)
    new_lin = _linears(new)
    with torch.no_grad():
        for dst, W, b in zip(new_lin, Ws, bs):
            dst.weight.copy_(torch.from_numpy(W).float())
            dst.bias.copy_(torch.from_numpy(b).float())
    new = new.to(next(model.parameters()).device)
    return (new, chosen_keep) if return_keep else new


# --------------------------------------------------------------------------
# fine-tuning (optionally distilled)
# --------------------------------------------------------------------------
def finetune(model: MLP, loader, epochs: int, device, lr: float, teacher: MLP | None,
             cfg: PlusConfig) -> float:
    opt = torch.optim.Adam(model.parameters(), lr=lr)
    ce = nn.CrossEntropyLoss()
    last = float("nan")
    for _ in range(epochs):
        model.train()
        tot, n = 0.0, 0
        for x, y in loader:
            x, y = x.to(device), y.to(device)
            opt.zero_grad()
            logits = model(x)
            loss = ce(logits, y)
            if teacher is not None:
                with torch.no_grad():
                    t_logits = teacher(x)
                T = cfg.distill_temp
                kd = F.kl_div(F.log_softmax(logits / T, 1), F.softmax(t_logits / T, 1),
                              reduction="batchmean") * (T * T)
                loss = (1 - cfg.distill_alpha) * loss + cfg.distill_alpha * kd
            loss.backward()
            opt.step()
            tot += loss.item() * x.size(0)
            n += x.size(0)
        last = tot / n
    return last


def _split_epochs(total: int, steps: int) -> list[int]:
    base, extra = divmod(total, steps)
    return [base + (1 if i < extra else 0) for i in range(steps)]


# --------------------------------------------------------------------------
# the full pipeline
# --------------------------------------------------------------------------
def atcp_plus_prune(
    dense: MLP, target_pct: float, train_loader, device, cfg: PlusConfig,
    causal_static: list[np.ndarray] | None, total_epochs: int, lr: float, seed: int = 0,
) -> tuple[MLP, dict]:
    """Prune `dense` to `target_pct` (size-weighted mean neuron removal rate, same
    semantics as the existing methods) and fine-tune for `total_epochs` epochs in
    total (identical budget to the baselines). Returns (model, info)."""
    X, y = train_loader.dataset.tensors
    widths = list(dense.hidden_dims)

    teacher = None
    if cfg.distill:
        teacher = copy.deepcopy(dense).to(device).eval()
        for p in teacher.parameters():
            p.requires_grad_(False)

    # allocation is decided ONCE on the dense network
    alive = [np.arange(w) for w in widths]
    t0 = compute_taylor_importance(dense, X, y)
    sens = [float(t0[f"hidden_{l}"].mean()) for l in range(len(widths))]
    final_keep = allocate_keep_counts(widths, sens, target_pct, cfg)

    epochs_per_step = _split_epochs(total_epochs, cfg.steps)
    model = copy.deepcopy(dense).to(device)
    last_loss = float("nan")
    for t in range(1, cfg.steps + 1):
        # linear (in neurons) schedule from dense width to final keep count
        keep_t = [int(round(w - (w - k) * t / cfg.steps)) for w, k in zip(widths, final_keep)]
        keep_t = [max(kt, k) for kt, k in zip(keep_t, final_keep)]
        cur = list(model.hidden_dims)
        keep_t = [min(kt, c) for kt, c in zip(keep_t, cur)]

        if cfg.select == "score":
            scores = hybrid_scores(model, X, y, cfg.components, causal_static, alive,
                                   np.random.default_rng(seed * 7919 + t))
            keep_rel = [np.sort(np.argsort(-s, kind="stable")[:k]) for s, k in zip(scores, keep_t)]
            model = prune_with_compensation(model, keep_rel, X, cfg.compensate, cfg.ridge)
        else:
            model, keep_rel = prune_with_compensation(model, None, X, cfg.compensate, cfg.ridge,
                                                      selector=cfg.select, k_list=keep_t, return_keep=True)
        alive = [a[k] for a, k in zip(alive, keep_rel)]
        last_loss = finetune(model, train_loader, epochs_per_step[t - 1], device, lr * cfg.lr_mult, teacher, cfg)

    info = {
        "keep_counts": [len(a) for a in alive],
        "final_keep_target": final_keep,
        "train_loss": last_loss,
    }
    return model, info
