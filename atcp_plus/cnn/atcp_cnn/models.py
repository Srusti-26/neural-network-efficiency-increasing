"""CIFAR-style VGG-BN and ResNet with explicit *prune chains*.

A Chain is the unit ATCP++ prunes: conv -> BN -> ReLU -> (pool) -> next conv/linear [-> BN].
Removing output channel c of `conv` removes BN channel c and input channel c of `nxt`; the
removed channel's contribution to `nxt` is re-expressed on the surviving channels (compensation).
Chains refer to modules by qualified name so network surgery can replace modules in place.
"""
from __future__ import annotations
from dataclasses import dataclass
import torch
import torch.nn as nn
import torch.nn.functional as F


@dataclass(frozen=True)
class Chain:
    name: str
    conv: str            # qualified name of the Conv2d whose output channels are pruned
    bn: str              # BatchNorm2d right after it
    act: str             # ReLU after the BN (hooked for Taylor / HRank)
    nxt: str             # Conv2d or Linear consuming the (possibly pooled) activation
    nxt_bn: str | None   # BatchNorm2d after `nxt` (None when nxt is a Linear with bias)
    hw: int = 1          # spatial positions per channel feeding a Linear (flatten)


def get(model: nn.Module, name: str) -> nn.Module:
    return model.get_submodule(name)


def put(model: nn.Module, name: str, new: nn.Module) -> None:
    parent, _, leaf = name.rpartition(".")
    p = model.get_submodule(parent) if parent else model
    if isinstance(p, (nn.Sequential, nn.ModuleList)) and leaf.isdigit():
        p[int(leaf)] = new
    else:
        setattr(p, leaf, new)


# ------------------------------------------------------------------ VGG
VGG_CFGS = {
    "vgg16": [64, 64, "M", 128, 128, "M", 256, 256, 256, "M", 512, 512, 512, "M", 512, 512, 512, "M"],
    "vgg11": [64, "M", 128, "M", 256, 256, "M", 512, 512, "M", 512, 512, "M"],
    "vggtiny": [8, "M", 16, "M"],                                   # unit tests
}


class VGG(nn.Module):
    def __init__(self, cfg: list, num_classes: int = 10, in_ch: int = 3, img: int = 32):
        super().__init__()
        layers, c, size = [], in_ch, img
        for v in cfg:
            if v == "M":
                layers.append(nn.MaxPool2d(2)); size //= 2
            else:
                layers += [nn.Conv2d(c, v, 3, padding=1, bias=False), nn.BatchNorm2d(v), nn.ReLU(inplace=False)]
                c = v
        self.features = nn.Sequential(*layers)
        self.final_hw = size * size
        self.classifier = nn.Linear(c * self.final_hw, num_classes)

    def forward(self, x):
        return self.classifier(torch.flatten(self.features(x), 1))

    def chains(self) -> list[Chain]:
        idx = [i for i, m in enumerate(self.features) if isinstance(m, nn.Conv2d)]
        out = []
        for j, i in enumerate(idx):
            last = j == len(idx) - 1
            nxt = "classifier" if last else f"features.{idx[j + 1]}"
            nbn = None if last else f"features.{idx[j + 1] + 1}"
            out.append(Chain(f"conv{j}", f"features.{i}", f"features.{i + 1}", f"features.{i + 2}", nxt, nbn,
                             hw=self.final_hw if last else 1))
        return out


# ------------------------------------------------------------------ ResNet (CIFAR, basic blocks)
class BasicBlock(nn.Module):
    def __init__(self, cin: int, cout: int, stride: int):
        super().__init__()
        self.conv1 = nn.Conv2d(cin, cout, 3, stride, 1, bias=False); self.bn1 = nn.BatchNorm2d(cout)
        self.relu1 = nn.ReLU(inplace=False)
        self.conv2 = nn.Conv2d(cout, cout, 3, 1, 1, bias=False); self.bn2 = nn.BatchNorm2d(cout)
        self.relu2 = nn.ReLU(inplace=False)
        self.shortcut = nn.Sequential()
        if stride != 1 or cin != cout:
            self.shortcut = nn.Sequential(nn.Conv2d(cin, cout, 1, stride, bias=False), nn.BatchNorm2d(cout))

    def forward(self, x):
        o = self.relu1(self.bn1(self.conv1(x)))
        o = self.bn2(self.conv2(o))
        return self.relu2(o + self.shortcut(x))


class ResNetCifar(nn.Module):
    def __init__(self, depth: int = 56, num_classes: int = 10, width: int = 16):
        super().__init__()
        assert (depth - 2) % 6 == 0, "depth must be 6n+2"
        n = (depth - 2) // 6
        self.conv1 = nn.Conv2d(3, width, 3, 1, 1, bias=False); self.bn1 = nn.BatchNorm2d(width)
        self.relu = nn.ReLU(inplace=False)
        stages, cin = [], width
        for s, mult in enumerate([1, 2, 4]):
            blocks = []
            for b in range(n):
                blocks.append(BasicBlock(cin, width * mult, 2 if (b == 0 and s > 0) else 1)); cin = width * mult
            stages.append(nn.Sequential(*blocks))
        self.stages = nn.ModuleList(stages)
        self.fc = nn.Linear(cin, num_classes)

    def forward(self, x):
        x = self.relu(self.bn1(self.conv1(x)))
        for st in self.stages:
            x = st(x)
        return self.fc(F.adaptive_avg_pool2d(x, 1).flatten(1))

    def chains(self) -> list[Chain]:
        out = []
        for s, st in enumerate(self.stages):
            for b in range(len(st)):
                p = f"stages.{s}.{b}"
                out.append(Chain(f"s{s}b{b}", f"{p}.conv1", f"{p}.bn1", f"{p}.relu1", f"{p}.conv2", f"{p}.bn2"))
        return out


def build_model(arch: str, num_classes: int = 10, img: int = 32) -> nn.Module:
    if arch in VGG_CFGS:
        return VGG(VGG_CFGS[arch], num_classes, img=img)
    if arch.startswith("resnet"):
        return ResNetCifar(int(arch[6:]), num_classes)
    raise ValueError(arch)
