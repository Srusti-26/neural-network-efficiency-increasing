import copy
import numpy as np
import pytest
import torch
import torch.nn as nn
from scipy.linalg import qr

from atcp_cnn.data import get_data
from atcp_cnn.metrics import count_macs, count_params
from atcp_cnn.models import build_model, get
from atcp_cnn.prune import (SELECTORS, apply_surgery, collect_gram, keep_count, pivoted_cholesky_order,
                            prune_model, ridge_compensation, thinet_keep, _w3)
from atcp_cnn.train import bn_recalibrate, evaluate, train_epochs

DEV = "cpu"
ARCHS = ["vggtiny", "resnet8"]


@pytest.fixture(scope="module")
def data():
    return get_data("synthetic", batch=64)


def trained(arch, data, epochs=6, seed=0):
    torch.manual_seed(seed)
    m = build_model(arch, data["num_classes"])
    train_epochs(m, data["train"], DEV, epochs, 0.05, schedule="onecycle", amp=False)
    return m.eval()


@pytest.mark.parametrize("arch", ARCHS)
def test_chains_resolve_and_shapes_consistent(arch):
    m = build_model(arch, 4)
    for ch in m.chains():
        conv, bn, act, nxt = get(m, ch.conv), get(m, ch.bn), get(m, ch.act), get(m, ch.nxt)
        assert isinstance(conv, nn.Conv2d) and isinstance(bn, nn.BatchNorm2d) and bn.num_features == conv.out_channels
        assert (nxt.in_channels if isinstance(nxt, nn.Conv2d) else nxt.in_features // ch.hw) == conv.out_channels
        if ch.nxt_bn: assert get(m, ch.nxt_bn).num_features == nxt.out_channels


@pytest.mark.parametrize("arch", ARCHS)
@pytest.mark.parametrize("sel", SELECTORS)
@pytest.mark.parametrize("comp", [False, True])
def test_ratio_zero_is_identity(arch, sel, comp, data):
    m = trained(arch, data, epochs=2)
    pm, info = prune_model(m, sel, 0.0, comp, data["calib"], DEV)
    x = next(iter(data["test"]))[0]
    with torch.no_grad():
        assert torch.allclose(m(x), pm(x), atol=1e-5)


@pytest.mark.parametrize("arch", ARCHS)
@pytest.mark.parametrize("sel", SELECTORS)
def test_surgery_without_compensation_equals_masking(arch, sel, data):
    """Physically pruned net == dense net whose removed channels are silenced (exact; no compensation)."""
    m = trained(arch, data, epochs=2)
    pm, info = prune_model(m, sel, 0.5, False, data["calib"], DEV)
    ref = copy.deepcopy(m)
    for ch in ref.chains():
        keep = set(info["kept_idx"][ch.name].tolist()); bn = get(ref, ch.bn)
        for c in range(bn.num_features):
            if c not in keep:
                bn.weight.data[c] = 0; bn.bias.data[c] = 0
    x = next(iter(data["test"]))[0]
    with torch.no_grad():
        assert torch.allclose(ref(x), pm(x), atol=1e-4), (ref(x) - pm(x)).abs().max()
    assert count_params(pm) < count_params(m)


@pytest.mark.parametrize("arch", ARCHS)
def test_keep_counts_respect_floor_and_ratio(arch, data):
    m = trained(arch, data, epochs=1)
    pm, info = prune_model(m, "qrw", 0.95, True, data["calib"], DEV)
    for ch in m.chains():
        C = get(m, ch.conv).out_channels
        assert info["kept"][ch.name] == keep_count(C, 0.95) >= 2


def test_ridge_equals_direct_lstsq_when_one_position_per_channel():
    """Prop.1 (exact case): next layer sees 1 spatial position per channel (Linear, hw=1) -> ridge->0 compensation == LS reconstruction.
    (For k x k kernels / hw>1 the coefficients are shared across positions: a restriction of LS, not identical.)"""
    from atcp_cnn.models import VGG, VGG_CFGS
    torch.manual_seed(0)
    m = VGG(VGG_CFGS["vggtiny"], 4, img=4).eval()
    calib = [(torch.randn(128, 3, 4, 4), torch.zeros(128)) for _ in range(4)]
    ch = m.chains()[-1]; assert ch.hw == 1
    G, s, n = collect_gram(m, ch, calib, DEV)
    nxt = get(m, ch.nxt); W3 = _w3(nxt, ch.hw); C = W3.shape[1]
    keep = np.arange(0, C, 2)
    Wn, shift = ridge_compensation(G, s, n, keep, W3, 0.0)
    rows = []
    h = nxt.register_forward_pre_hook(lambda mod, a: rows.append(a[0].detach()))
    with torch.no_grad():
        for x, _ in calib: m(x)
    h.remove()
    X = torch.cat(rows).double(); Zd = X @ nxt.weight.double().T + nxt.bias.double()
    A = torch.cat([X[:, keep], torch.ones(len(X), 1, dtype=torch.float64)], 1)
    B = torch.linalg.lstsq(A, Zd).solution
    assert torch.allclose(Wn.reshape(nxt.out_features, -1).double(), B[:-1].T, atol=1e-3)
    assert torch.allclose(nxt.bias.double() + shift.double(), B[-1], atol=1e-3)


def test_compensation_exact_for_duplicated_and_dead_channels(data):
    torch.manual_seed(0)
    m = build_model("vggtiny", 4).eval()
    ch = m.chains()[0]; conv, bn = get(m, ch.conv), get(m, ch.bn)
    with torch.no_grad():
        conv.weight[1] = conv.weight[0]; bn.weight[1], bn.bias[1] = bn.weight[0], bn.bias[0]
        bn.running_mean[1], bn.running_var[1] = bn.running_mean[0], bn.running_var[0]
        conv.weight[5] = 0; bn.weight[5] = 0; bn.bias[5] = 0                        # dead channel
        # make BN stats non-trivial
        bn.running_mean.normal_(0, 0.1); bn.running_mean[1] = bn.running_mean[0]; bn.running_mean[5] = 0
    keep = np.array([i for i in range(conv.out_channels) if i not in (1, 5)])
    G, s, n = collect_gram(m, ch, data["calib"], DEV)
    nxt = get(m, ch.nxt); W3 = _w3(nxt, ch.hw)
    Wn, shift = ridge_compensation(G, s, n, keep, W3, 0.0)
    pm = copy.deepcopy(m); apply_surgery(pm, ch, keep, Wn, shift)
    x = next(iter(data["test"]))[0]
    with torch.no_grad():
        # interior positions are exact; zero-padding borders make the intercept term approximate, so compare closely, not bitwise
        err = (pm(x) - m(x)).abs().max().item()
    assert err < 1e-2, err


@pytest.mark.parametrize("arch", ARCHS)
def test_compensation_helps_zero_finetune_error(arch, data):
    m = trained(arch, data, epochs=8)
    x = torch.cat([b[0] for b in data["test"]])
    with torch.no_grad(): ref = m(x)
    errs = {}
    for comp in (False, True):
        pm, _ = prune_model(m, "qrw", 0.6, comp, data["calib"], DEV)
        with torch.no_grad(): errs[comp] = (pm(x) - ref).pow(2).mean().item()
    assert errs[True] < errs[False], errs


def test_pivoted_cholesky_matches_qr_pivoting():
    rng = np.random.default_rng(0)
    A = rng.normal(size=(200, 12)) @ rng.normal(size=(12, 12)); S = A.T @ A
    order = pivoted_cholesky_order(S, 12)
    piv = qr(A, mode="r", pivoting=True)[-1]
    assert list(order) == list(piv)


def test_thinet_removes_zero_contribution_first():
    rng = np.random.default_rng(1)
    Y = rng.normal(size=(8, 300)); Y[3] = 0.0
    keep = thinet_keep(Y @ Y.T, 7)
    assert 3 not in keep and len(keep) == 7


@pytest.mark.parametrize("arch", ARCHS)
def test_macs_and_params_counters(arch):
    m = build_model(arch, 4)
    manual = 0; hw = {}
    for name, mod in m.named_modules():
        pass
    pm = count_params(m)
    assert pm == sum(p.numel() for p in m.parameters())
    assert count_macs(m) > 0
    # tiny VGG by hand: conv(3->8,3x3)@32x32 + conv(8->16)@16x16 + linear(16*64 -> 4)
    if arch == "vggtiny":
        assert count_macs(m) == 3 * 8 * 9 * 32 * 32 + 8 * 16 * 9 * 16 * 16 + 16 * 64 * 4


def test_pruning_reduces_macs_monotonically(data):
    m = trained("vggtiny", data, epochs=1)
    macs = [count_macs(prune_model(m, "magnitude", r, False, data["calib"], DEV)[0]) for r in (0.0, 0.3, 0.6, 0.8)]
    assert macs == sorted(macs, reverse=True) and macs[0] > macs[-1]


def test_training_and_bn_recal_and_eval(data):
    m = trained("vggtiny", data, epochs=8)
    acc, _ = evaluate(m, data["test"], DEV)
    assert acc > 0.6
    pm, _ = prune_model(m, "magnitude", 0.5, False, data["calib"], DEV)
    bn_recalibrate(pm, data["calib"], DEV)
    assert 0.0 <= evaluate(pm, data["test"], DEV)[0] <= 1.0


@pytest.mark.parametrize("arch", ARCHS)
@pytest.mark.parametrize("kind", ["tp_magnitude", "tp_taylor"])
def test_depgraph_baseline_runs(arch, kind, data):
    pytest.importorskip("torch_pruning")
    from atcp_cnn.tp_baseline import tp_prune
    m = trained(arch, data, epochs=1)
    pm = tp_prune(m, kind, 0.5, data["calib"], DEV)
    assert count_params(pm) < count_params(m)
    x = next(iter(data["test"]))[0]
    assert pm(x).shape == (len(x), data["num_classes"])
