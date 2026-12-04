"""Numerical verification of the propositions in THEORY.md (each test == one proposition)."""
import numpy as np
import torch

from atcp_plus.mlp.method import _forward_hidden, _linears, prune_with_compensation, select_qrw
from src.model import MLP


def _net_and_data(seed=0, d_in=12, hidden=(24, 12), out=3, n=800, latent=4):
    g = torch.Generator().manual_seed(seed)
    Z = torch.randn(n, latent, generator=g); P = torch.randn(latent, d_in, generator=g)
    X = Z @ P + 0.1 * torch.randn(n, d_in, generator=g)
    y = (Z[:, 0] > 0).long() + (Z[:, 1] > 1).long()
    torch.manual_seed(seed)
    m = MLP(d_in, list(hidden), out)
    opt = torch.optim.Adam(m.parameters(), 1e-2)
    for _ in range(150):
        opt.zero_grad(); torch.nn.functional.cross_entropy(m(X), y).backward(); opt.step()
    return m, X, y


def _layer_state(m, X):
    lin = _linears(m)
    Ws = [l.weight.data.double().numpy() for l in lin]; bs = [l.bias.data.double().numpy() for l in lin]
    return Ws, bs, X.double().numpy()


# ---- Proposition 1: with ridge -> 0 the compensation is EXACTLY the least-squares output reconstruction
def test_prop1_equals_direct_least_squares_reconstruction():
    m, X, _ = _net_and_data(1)
    Ws, bs, Xn = _layer_state(m, X)
    A = _forward_hidden(Ws, bs, Xn, 0)                          # N x 24
    K = np.arange(0, 24, 2); R = np.setdiff1d(np.arange(24), K)
    Z = A @ Ws[1].T + bs[1]                                      # dense next-layer pre-activation
    AK = np.hstack([A[:, K], np.ones((len(A), 1))])
    B = np.linalg.lstsq(AK, Z, rcond=None)[0]                    # direct LS on the OUTPUT (He et al. 2017 style)
    new = prune_with_compensation(m, [K, np.arange(12)], X, True, 0.0)
    W1 = _linears(new)[1].weight.data.double().numpy(); b1 = _linears(new)[1].bias.data.double().numpy()
    assert np.allclose(W1, B[:-1].T, atol=1e-4) and np.allclose(b1, B[-1], atol=1e-4)


# ---- Proposition 2: training-set error ordering  ridge-comp <= mean-only <= plain removal
def test_prop2_error_ordering_on_training_data():
    m, X, _ = _net_and_data(2)
    Ws, bs, Xn = _layer_state(m, X)
    A = _forward_hidden(Ws, bs, Xn, 0)
    K = np.arange(0, 24, 2); R = np.setdiff1d(np.arange(24), K)
    Z = A @ Ws[1].T + bs[1]
    plain = Z - (A[:, K] @ Ws[1][:, K].T + bs[1])
    mean_only = plain - (A[:, R].mean(0) @ Ws[1][:, R].T)
    new = prune_with_compensation(m, [K, np.arange(12)], X, True, 1e-3)
    Wn, bn = _linears(new)[1].weight.data.double().numpy(), _linears(new)[1].bias.data.double().numpy()
    comp = Z - (A[:, K] @ Wn.T + bn)
    f = lambda e: float((e ** 2).sum())
    assert f(comp) <= f(mean_only) + 1e-9 <= f(plain) + 1e-9


# ---- Proposition 3: exactness when removed neurons are linear combinations (incl. duplicates, dead units)
def test_prop3_exact_for_linearly_dependent_neurons():
    torch.manual_seed(3)
    m = MLP(10, [16, 8], 2)
    X = torch.randn(500, 10)
    with torch.no_grad():
        W, b = m.net[0].weight, m.net[0].bias
        W[1], b[1] = W[0], b[0]                                  # duplicate of neuron 0
        W[3], b[3] = 2.0 * W[2], 2.0 * b[2]                      # positive multiple of neuron 2 (ReLU homogeneous)
        W[5], b[5] = 0.0, -10.0                                  # dead neuron
    K = np.array([i for i in range(16) if i not in (1, 3, 5)])
    new = prune_with_compensation(m, [K, np.arange(8)], X, True, 0.0)
    with torch.no_grad():
        assert torch.allclose(m(X), new(X), atol=1e-4)


# ---- Proposition 4: end-to-end error bound  ||z~_L - z_L|| <= sum_l (prod_{j>l} ||W~_j||_2) * eps_l(x)
def test_prop4_layerwise_error_propagation_bound():
    m, X, _ = _net_and_data(4)
    keep = [np.sort(np.random.default_rng(0).choice(24, 10, replace=False)),
            np.sort(np.random.default_rng(1).choice(12, 6, replace=False))]
    new = prune_with_compensation(m, keep, X, True, 1e-3)
    lin, nlin = _linears(m), _linears(new)
    Wd = [l.weight.data.double().numpy() for l in lin]; bd = [l.bias.data.double().numpy() for l in lin]
    Wn = [l.weight.data.double().numpy() for l in nlin]; bn = [l.bias.data.double().numpy() for l in nlin]
    x = X.double().numpy()
    relu = lambda v: np.maximum(v, 0)
    # dense activations
    h = [x]; z = []
    for l in range(3):
        z.append(h[-1] @ Wd[l].T + bd[l]); h.append(relu(z[-1]) if l < 2 else z[-1])
    # pruned activations
    ht = [x]; zt = []
    for l in range(3):
        zt.append(ht[-1] @ Wn[l].T + bn[l]); ht.append(relu(zt[-1]) if l < 2 else zt[-1])
    # local errors with TEACHER-FORCED (dense) inputs, restricted to kept rows
    rows = [keep[0], keep[1], np.arange(3)]
    cols = [np.arange(12), keep[0], keep[1]]
    eps = []
    for l in range(3):
        loc = h[l][:, cols[l]] @ Wn[l].T + bn[l] - z[l][:, rows[l]]
        eps.append(np.linalg.norm(loc, axis=1))
    spec = [np.linalg.norm(w, 2) for w in Wn]
    bound = eps[2] + spec[2] * eps[1] + spec[2] * spec[1] * eps[0]
    actual = np.linalg.norm(zt[2] - z[2], axis=1)
    assert np.all(actual <= bound + 1e-8), (actual - bound).max()


# ---- Proposition 5: weighted-QR objective upper-bounds the pre-activation error
def test_prop5_weighted_selection_bounds_next_layer_error():
    m, X, _ = _net_and_data(5)
    Ws, bs, Xn = _layer_state(m, X)
    A = _forward_hidden(Ws, bs, Xn, 0)
    order = select_qrw(A, Ws[1], 10)
    K = np.sort(order); R = np.setdiff1d(np.arange(24), K)
    AK = np.hstack([A[:, K], np.ones((len(A), 1))])
    B = np.linalg.lstsq(AK, A[:, R], rcond=None)[0]
    res = A[:, R] - AK @ B                                       # per-neuron LS residuals
    wnorm = np.linalg.norm(Ws[1], axis=0)                         # ||W[:, r]||
    delta_z = res @ Ws[1][:, R].T                                 # exact next-layer pre-activation error
    lhs = np.linalg.norm(delta_z)
    rhs = sum(wnorm[r] * np.linalg.norm(res[:, i]) for i, r in enumerate(R))   # = sum of scaled residual norms
    assert lhs <= rhs + 1e-8
    # and the scaled-QR choice should beat a random choice of the same size on this bound (typically; not a theorem)
    rng = np.random.default_rng(0)
    def bound_of(Kc):
        Rc = np.setdiff1d(np.arange(24), Kc)
        AKc = np.hstack([A[:, Kc], np.ones((len(A), 1))])
        Bc = np.linalg.lstsq(AKc, A[:, Rc], rcond=None)[0]
        rc = A[:, Rc] - AKc @ Bc
        return sum(wnorm[r] * np.linalg.norm(rc[:, i]) for i, r in enumerate(Rc))
    rand_bounds = [bound_of(np.sort(rng.choice(24, 10, replace=False))) for _ in range(50)]
    assert rhs <= np.median(rand_bounds)


# ---- Remark (empirical, not a theorem): ridge shrinks the in-sample/out-of-sample gap
def test_remark_out_of_sample_error_close_to_in_sample_with_enough_data():
    m, X, _ = _net_and_data(6, n=1600)
    Xtr, Xte = X[:800], X[800:]
    Ws, bs, _ = _layer_state(m, Xtr)
    K = np.arange(0, 24, 2); R = np.setdiff1d(np.arange(24), K)
    new = prune_with_compensation(m, [K, np.arange(12)], Xtr, True, 1e-3)
    def err(Xs):
        with torch.no_grad():
            return float((m(Xs) - new(Xs)).pow(2).mean())
    assert err(Xte) < 3.0 * err(Xtr) + 1e-6
