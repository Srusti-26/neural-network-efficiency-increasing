"""Datasets: cifar10, cifar100, imagefolder (your own images), synthetic (offline smoke tests).
Fixed split: train(45k) / val(5k, used ONLY for lr tuning & model selection) / test(10k, final numbers only)."""
from __future__ import annotations
import numpy as np
import torch
from torch.utils.data import DataLoader, Subset, TensorDataset

MEAN = {"cifar10": (0.4914, 0.4822, 0.4465), "cifar100": (0.5071, 0.4865, 0.4409)}
STD = {"cifar10": (0.2470, 0.2435, 0.2616), "cifar100": (0.2673, 0.2564, 0.2762)}


def _synthetic(n_train=600, n_test=200, classes=4, img=32, seed=0):
    g = torch.Generator().manual_seed(seed)
    def make(n):
        y = torch.randint(0, classes, (n,), generator=g)
        x = 0.3 * torch.randn(n, 3, img, img, generator=g)
        for k in range(classes):                              # class k = bright blob at its own location/colour
            cy, cx = (img // 4) * (1 + k % 3), (img // 4) * (1 + k // 3)
            m = y == k
            x[m, k % 3, cy - 3:cy + 3, cx - 3:cx + 3] += 2.0
        return x, y
    return make(n_train), make(n_test), classes


def get_data(dataset: str, root: str = "./data", batch: int = 128, workers: int = 2, val_size: int = 5000,
             calib_n: int = 1024, split_seed: int = 0, img: int = 32, calib_seed: int = 0) -> dict:
    g = torch.Generator().manual_seed(calib_seed)
    if dataset == "synthetic":
        (xtr, ytr), (xte, yte), nc = _synthetic(img=img)
        perm = np.random.RandomState(split_seed).permutation(len(xtr)); nv = max(50, len(xtr) // 10)
        vi, ti = perm[:nv], perm[nv:]
        tr, va, te = TensorDataset(xtr[ti], ytr[ti]), TensorDataset(xtr[vi], ytr[vi]), TensorDataset(xte, yte)
        cal = Subset(tr, torch.randperm(len(tr), generator=g)[:min(calib_n, len(tr))].tolist())
        mk = lambda d, sh: DataLoader(d, batch_size=batch, shuffle=sh, num_workers=0)
        return dict(train=mk(tr, True), val=mk(va, False), test=mk(te, False), calib=DataLoader(cal, batch_size=256),
                    num_classes=nc, img=img)

    import torchvision, torchvision.transforms as T
    if dataset in ("cifar10", "cifar100"):
        cls = torchvision.datasets.CIFAR10 if dataset == "cifar10" else torchvision.datasets.CIFAR100
        norm = T.Normalize(MEAN[dataset], STD[dataset])
        aug = T.Compose([T.RandomCrop(32, padding=4), T.RandomHorizontalFlip(), T.ToTensor(), norm])
        plain = T.Compose([T.ToTensor(), norm])
        full_aug, full_plain = cls(root, True, aug, download=True), cls(root, True, plain, download=True)
        test = cls(root, False, plain, download=True)
        perm = np.random.RandomState(split_seed).permutation(len(full_aug))
        vi, ti = perm[:val_size].tolist(), perm[val_size:].tolist()
        tr, va = Subset(full_aug, ti), Subset(full_plain, vi)
        cal = Subset(full_plain, [ti[i] for i in torch.randperm(len(ti), generator=g)[:calib_n].tolist()])
        nc = 10 if dataset == "cifar10" else 100
    elif dataset == "imagefolder":                      # root/<class>/*.jpg ; deterministic 70/10/20 split
        norm = T.Normalize((0.5,) * 3, (0.5,) * 3)
        base = [T.Resize(img), T.CenterCrop(img)]
        aug = T.Compose(base + [T.RandomHorizontalFlip(), T.ToTensor(), norm]); plain = T.Compose(base + [T.ToTensor(), norm])
        fa, fp = torchvision.datasets.ImageFolder(root, aug), torchvision.datasets.ImageFolder(root, plain)
        perm = np.random.RandomState(split_seed).permutation(len(fa)); n = len(fa)
        te_i, va_i, tr_i = perm[: int(.2 * n)].tolist(), perm[int(.2 * n): int(.3 * n)].tolist(), perm[int(.3 * n):].tolist()
        tr, va, test = Subset(fa, tr_i), Subset(fp, va_i), Subset(fp, te_i)
        cal = Subset(fp, [tr_i[i] for i in torch.randperm(len(tr_i), generator=g)[:calib_n].tolist()])
        nc = len(fa.classes)
    else:
        raise ValueError(dataset)
    mk = lambda d, sh: DataLoader(d, batch_size=batch, shuffle=sh, num_workers=workers, pin_memory=True, persistent_workers=workers > 0)
    return dict(train=mk(tr, True), val=mk(va, False), test=mk(test, False), calib=DataLoader(cal, batch_size=256, num_workers=0),
                num_classes=nc, img=img if dataset == "imagefolder" else 32)
