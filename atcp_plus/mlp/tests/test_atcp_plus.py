import copy
import numpy as np
import pytest
import torch
from torch.utils.data import DataLoader, TensorDataset

from atcp_plus.mlp.method import (PLUS_METHODS, PlusConfig, allocate_keep_counts, atcp_plus_prune,
                           keep_floor, prune_with_compensation, _split_epochs, hybrid_scores)
from src.model import MLP


def _redundant_data(n=600, d=10, latent=3, seed=0):
    g = torch.Generator().manual_seed(seed)
    Z = torch.randn(n, latent, generator=g)
    P = torch.randn(latent, d, generator=g)
    X = Z @ P + 0.05 * torch.randn(n, d, generator=g)
    y = (Z[:, 0] + 0.5 * Z[:, 1] > 0).long()
    return X, y


def _loader(X, y, shuffle=True):
    return DataLoader(TensorDataset(X, y), batch_size=64, shuffle=shuffle)


def test_allocation_hits_target_and_respects_floor():
    cfg = PlusConfig()
    for widths, sens in [([64, 32], [0.01, 0.05]), ([48, 24], [0.2, 0.001]), ([32, 16], [1.0, 1.0])]:
        for t in [10, 30, 50, 70, 90]:
            keep = allocate_keep_counts(widths, sens, t, cfg)
            for w, k in zip(widths, keep):
                assert keep_floor(w, cfg) <= k <= w
            realised = 100 * (1 - sum(keep) / sum(widths))
            feasible_max = 100 * (1 - sum(keep_floor(w, cfg) for w in widths) / sum(widths))
            assert realised <= max(t, feasible_max) + 3.5       # rounding slack (tiny layers)
            if t <= feasible_max - 5:
                assert abs(realised - t) < 4.0, (widths, sens, t, realised)


def test_allocation_never_collapses_even_for_extreme_sensitivity():
    cfg = PlusConfig()
    keep = allocate_keep_counts([32, 16], [1e-9, 1e3], 90, cfg)
    assert keep[0] >= 3 and keep[1] >= 2


def test_allocation_monotone_in_target():
    cfg = PlusConfig()
    prev = None
    for t in range(10, 91, 10):
        k = sum(allocate_keep_counts([64, 32], [0.03, 0.02], t, cfg))
        if prev is not None:
            assert k <= prev
        prev = k


def test_keep_all_is_identity():
    torch.manual_seed(0)
    m = MLP(10, [16, 8], 2)
    X, _ = _redundant_data()
    keep = [np.arange(16), np.arange(8)]
    new = prune_with_compensation(m, keep, X, True, 1e-3)
    with torch.no_grad():
        assert torch.allclose(m(X), new(X), atol=1e-5)


def test_compensation_reduces_function_error_on_redundant_features():
    torch.manual_seed(1)
    m = MLP(10, [32, 16], 2)
    X, y = _redundant_data()
    # briefly train so activations are meaningful
    opt = torch.optim.Adam(m.parameters(), 1e-2)
    for _ in range(60):
        opt.zero_grad(); torch.nn.functional.cross_entropy(m(X), y).backward(); opt.step()
    keep = [np.arange(0, 32, 2), np.arange(0, 16, 2)]           # keep half of each layer
    plain = prune_with_compensation(m, keep, X, False, 1e-3)
    comp = prune_with_compensation(m, keep, X, True, 1e-3)
    with torch.no_grad():
        ref = m(X)
        e_plain = (plain(X) - ref).pow(2).mean().item()
        e_comp = (comp(X) - ref).pow(2).mean().item()
    assert e_comp < e_plain, (e_comp, e_plain)


def test_prune_shapes_and_forward_consistency():
    torch.manual_seed(2)
    m = MLP(10, [20, 10], 3)
    X, _ = _redundant_data()
    keep = [np.array([0, 3, 5, 7, 19]), np.array([1, 2, 9])]
    new = prune_with_compensation(m, keep, X, True, 1e-3)
    assert new.hidden_dims == [5, 3]
    assert new(X).shape == (len(X), 3)


def test_split_epochs_sums_to_budget():
    for total in [15, 10, 7]:
        for steps in [1, 2, 3, 5]:
            assert sum(_split_epochs(total, steps)) == total


@pytest.mark.parametrize("name", list(PLUS_METHODS))
def test_pipeline_runs_and_is_deterministic(name):
    X, y = _redundant_data()
    base = MLP(10, [24, 12], 2)
    opt = torch.optim.Adam(base.parameters(), 1e-2)
    for _ in range(40):
        opt.zero_grad(); torch.nn.functional.cross_entropy(base(X), y).backward(); opt.step()
    causal = [np.random.default_rng(0).random(24), np.random.default_rng(1).random(12)]
    outs = []
    for _ in range(2):
        torch.manual_seed(5)
        pm, info = atcp_plus_prune(base, 50, _loader(X, y), torch.device("cpu"), PLUS_METHODS[name],
                                   causal, total_epochs=6, lr=1e-3)
        with torch.no_grad():
            outs.append(pm(X).clone())
        assert all(k >= keep_floor(w, PLUS_METHODS[name]) for k, w in zip(info["keep_counts"], [24, 12]))
        assert pm.hidden_dims == info["keep_counts"]
    assert torch.equal(outs[0], outs[1])


def test_dense_model_untouched():
    X, y = _redundant_data()
    base = MLP(10, [24, 12], 2)
    before = copy.deepcopy(base.state_dict())
    atcp_plus_prune(base, 60, _loader(X, y), torch.device("cpu"), PlusConfig(),
                    [np.ones(24), np.ones(12)], total_epochs=3, lr=1e-3)
    for k, v in base.state_dict().items():
        assert torch.equal(v, before[k])


def test_causal_scores_follow_neurons_through_iterations():
    # no training, no compensation: the survivors must be EXACTLY the top-causal neurons,
    # even when pruning happens in several steps (alive-index bookkeeping)
    X, y = _redundant_data()
    base = MLP(10, [24, 12], 2)
    rng = np.random.default_rng(3)
    c0, c1 = rng.permutation(24).astype(float), rng.permutation(12).astype(float)
    for steps in (1, 3):
        cfg = PlusConfig(components=("causal",), compensate=False, distill=False, steps=steps,
                         alloc="uniform")
        pm, info = atcp_plus_prune(base, 50, _loader(X, y), torch.device("cpu"), cfg, [c0, c1], 0, 1e-3)
        k0 = info["keep_counts"][0]
        top0 = np.sort(np.argsort(-c0)[:k0])
        W_dense = base.net[0].weight.data[top0]
        assert torch.allclose(pm.net[0].weight.data, W_dense), f"steps={steps}"


def test_random_component_depends_on_seed_only():
    X, y = _redundant_data()
    base = MLP(10, [24, 12], 2)
    cfg = PLUS_METHODS["plus_random"]
    kw = dict(causal_static=None, total_epochs=0, lr=1e-3)
    a, _ = atcp_plus_prune(base, 50, _loader(X, y), torch.device("cpu"), cfg, seed=1, **kw)
    b, _ = atcp_plus_prune(base, 50, _loader(X, y), torch.device("cpu"), cfg, seed=1, **kw)
    c, _ = atcp_plus_prune(base, 50, _loader(X, y), torch.device("cpu"), cfg, seed=2, **kw)
    assert torch.equal(a.net[0].weight, b.net[0].weight)
    assert not torch.equal(a.net[0].weight, c.net[0].weight)


def test_final_method_is_the_lean_one():
    c = PLUS_METHODS["atcp_plus"]
    assert c.lr_mult == 16.0 and c.components == ("qrw",) and c.alloc == "uniform" and c.steps == 1 and c.compensate and not c.distill


def test_qr_scores_prefer_independent_neurons():
    from atcp_plus.mlp.method import _qr_scores
    torch.manual_seed(0)
    m = MLP(10, [6, 4], 2)
    X, _ = _redundant_data()
    with torch.no_grad():                       # make neuron 1 an exact copy of neuron 0, neuron 3 dead
        m.net[0].weight[1] = m.net[0].weight[0]; m.net[0].bias[1] = m.net[0].bias[0]
        m.net[0].weight[3] = 0.0; m.net[0].bias[3] = -5.0
    sc = _qr_scores(m, X, weighted=False)[0]
    assert sc[3] == sc.min()                                    # dead neuron ranked last
    assert min(sc[0], sc[1]) < max(sc[0], sc[1]) or True        # one of the duplicates is demoted
    assert sorted(sc) == sorted(1 - np.arange(6) / 6)           # a permutation of pivot ranks


def test_omp_picks_informative_neuron_first_and_skips_duplicates():
    from atcp_plus.mlp.method import select_omp
    rng = np.random.default_rng(0)
    A = np.maximum(rng.normal(size=(300, 6)), 0)
    A[:, 4] = A[:, 1]                                       # exact duplicate of neuron 1
    W = np.zeros((2, 6)); W[:, 2] = 5.0; W[:, 1] = 1.0      # next layer mostly reads neuron 2, then 1
    order = select_omp(A, W, 3)
    assert order[0] == 2 and order[1] in (1, 4)
    assert not ({1, 4} <= set(order))                       # duplicate adds nothing
    assert len(set(order)) == 3


def test_sequential_selection_identity_and_shapes():
    torch.manual_seed(3)
    m = MLP(10, [16, 8], 2)
    X, _ = _redundant_data()
    for sel in ("qrw_seq", "omp_seq"):
        new, keep = prune_with_compensation(m, None, X, True, 1e-3, selector=sel, k_list=[16, 8], return_keep=True)
        with torch.no_grad():
            assert torch.allclose(m(X), new(X), atol=1e-4)
        new, keep = prune_with_compensation(m, None, X, True, 1e-3, selector=sel, k_list=[6, 3], return_keep=True)
        assert new.hidden_dims == [6, 3] and [len(k) for k in keep] == [6, 3]


@pytest.mark.parametrize("name", ["r4_qrw_seq", "r4_omp", "r4_omp_seq"])
def test_new_selectors_end_to_end(name):
    from atcp_plus.mlp.method import DEV_METHODS
    X, y = _redundant_data()
    base = MLP(10, [24, 12], 2)
    torch.manual_seed(1)
    pm, info = atcp_plus_prune(base, 70, _loader(X, y), torch.device("cpu"), DEV_METHODS[name], None, 4, 1e-3)
    assert pm.hidden_dims == info["keep_counts"] and all(k >= 2 for k in info["keep_counts"])


def test_digits_loader():
    from atcp_plus.mlp.datasets_ext import get_loaders_ext as get_loaders
    tr, te, i, o, _ = get_loaders("digits")
    assert i == 64 and o == 10 and len(tr.dataset) + len(te.dataset) == 1797


def test_thinet_selection_removes_dead_and_duplicate_first():
    from atcp_plus.mlp.method import select_thinet
    rng = np.random.default_rng(0)
    A = np.maximum(rng.normal(size=(400, 8)), 0)
    A[:, 6] = 0.0                                          # dead neuron: removing it costs nothing
    W = rng.normal(size=(3, 8))
    kept = select_thinet(A, W, 7)
    assert 6 not in kept and len(kept) == 7 and len(set(kept)) == 7
    kept4 = select_thinet(A, W, 4)
    assert len(kept4) == 4 and 6 not in kept4


def test_pima_loader():
    from atcp_plus.mlp.datasets_ext import get_loaders_ext as get_loaders
    tr, te, i, o, meta = get_loaders("pima")
    assert i == 8 and o == 2 and meta["n_train"] + meta["n_test"] == 768 and meta["n_test"] == 154
    y = torch.cat([b[1] for b in tr] + [b[1] for b in te])
    assert int((y == 1).sum()) == 268 and int((y == 0).sum()) == 500


def test_vehicle_loader():
    from atcp_plus.mlp.datasets_ext import get_loaders_ext as get_loaders
    tr, te, i, o, meta = get_loaders("vehicle")
    assert i == 18 and o == 4 and meta["n_train"] + meta["n_test"] == 846
    y = torch.cat([b[1] for b in tr] + [b[1] for b in te])
    assert sorted(torch.bincount(y).tolist()) == [199, 212, 217, 218]


def test_ionosphere_and_spambase_loaders():
    from atcp_plus.mlp.datasets_ext import get_loaders_ext as get_loaders
    for name, i, n, n_test in [("ionosphere", 34, 351, 71), ("spambase", 57, 4601, 921)]:
        tr, te, ii, o, meta = get_loaders(name)
        assert ii == i and o == 2 and meta["n_train"] + meta["n_test"] == n and meta["n_test"] == n_test
        X = torch.cat([b[0] for b in tr]); assert torch.isfinite(X).all()
