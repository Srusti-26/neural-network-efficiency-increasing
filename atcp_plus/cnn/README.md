# ATCP++ for CNNs

Channel pruning for CNNs with (1) reconstruction-based selection (pivoted Cholesky/QR on next-layer inputs, scaled by outgoing weights),
(2) ridge compensation of removed channels folded into the next layer, (3) a per-layer floor that prevents collapse.
Baselines: magnitude (L1), BN-scale, Taylor, HRank, ThiNet-style, random, and Torch-Pruning/DepGraph (`tp_magnitude`, `tp_taylor`).
Every selection rule can run with or without ridge compensation (`<selector>+ridge` / `<selector>+none`), so selection and compensation are separable.
ATCP++ = `qrw+ridge`.

## Honest status
- Tested on CPU: 61 automated tests pass (surgery == masking, BN handling, compensation exactness cases, counters, end-to-end runner, resume).
- **NOT tested on a GPU or on real CIFAR data** (my build sandbox had neither). The GPU smoke test (`smoke_test.sh`, notebook cell 3) exists to catch GPU-only
  problems (AMP, NVML energy) before long runs. No CNN results exist yet: **do not quote any CNN numbers until you have run it.**
- Compensation itself is prior art (He et al. 2017 least-squares reconstruction). For k x k kernels our coefficients are shared across kernel positions, a restriction of full
  least squares; the exact equivalence proved for MLPs holds for layers that see one spatial position per channel.

## Quick start (Colab): open `notebooks/ATCP_CNN_Colab.ipynb` and follow it.  Local:
```
pip install -r requirements.txt      # + CPU/GPU PyTorch from pytorch.org
python -m pytest tests/ -q
bash smoke_test.sh                   # ~1 min, synthetic data
python run_cnn.py dense --arch vgg16 --dataset cifar10 --seeds 0 1 2 --out runs
python run_cnn.py tune  --arch vgg16 --dataset cifar10 --out runs
python run_cnn.py sweep --arch vgg16 --dataset cifar10 --tier standard --out runs --save-pruned
python analyze_cnn.py --runs runs --out runs/report
python deploy_bench.py --arch vgg16 --classes 10 --dense runs/ckpt/vgg16_cifar10_s0.pt --ckpt-dir runs/ckpt_pruned --tag vgg16_cifar10
```
Tiers: `quick` (1 seed, ratios .5/.7, ft 0/1), `standard` (3 seeds, .5/.7/.85, ft 0/1/5), `full` (5 seeds, .3-.9, ft 0/1/5/20). Use `full` for any claim you want to publish
(3 seeds cannot reach significance after correction; the analysis prints no p-values below 3 seeds).

## Protocol (pre-declared; do not change after seeing results)
- Split: train 45k / validation 5k / test 10k, fixed. Validation: learning-rate tuning only. Test: final numbers only.
- Development setting: VGG-16-BN on CIFAR-10. Held-out: ResNet-56 on CIFAR-10, VGG-16 and ResNet-56 on CIFAR-100: ATCP++ settings frozen
  (selection qrw, ridge 1e-3, floor 8 %, 1,024 calibration images); only fine-tune learning rates are re-tuned, for every method equally.
- Fine-tuning settings: 0 epochs (with and without BatchNorm recalibration, for every method), 1, 5, (20). SGD+Nesterov, cosine decay, wd 5e-4.
- Comparison: equal realised MACs reduction (interpolated, grid 40-80 %), paired by seed, paired t-test (+ Wilcoxon from 6 seeds), bootstrap CI, Holm within each group.
- ResNet: only the inner channel of each basic block is pruned (residual stream untouched). DepGraph baselines also prune the residual stream, so they reach
  different MACs at the same ratio: that is why comparisons are made at equal MACs, not equal ratio.
- Report every result, including losses and ties.

## Your own data / application
`--dataset imagefolder --data-root /path/with/class_subfolders --img 64` (70/10/20 split, deterministic). Models are built for square inputs of size `--img`.

## Use on your own model (the "three lines")
```python
from atcp_cnn import prune_model
pruned, info = prune_model(model, sel="qrw", ratio=0.5, comp=True, calib_loader=loader, device="cuda")   # fine-tune afterwards
```
`model` must provide `.chains()` returning `atcp_cnn.models.Chain` objects (conv -> BN -> ReLU -> next conv/linear). See `VGG.chains` / `ResNetCifar.chains`.
Arbitrary torchvision models are not auto-detected.

## Files
`atcp_cnn/{models,prune,train,data,metrics,tp_baseline}.py` core; `run_cnn.py` stages; `analyze_cnn.py`; `deploy_bench.py`; `tests/`; `notebooks/`; `HANDOFF_*.md`.

## Troubleshooting
- CUDA out of memory: add `--batch 64` (dense/fine-tune) ; collect-statistics batches are 256 images (edit `calib` batch in data.py if needed).
- `torch_pruning` errors (API changes): run with `--methods` excluding `tp_magnitude tp_taylor`, and tell me the error text.
- Colab disconnected: re-run setup cell and the last stage; results resume from Drive.
- ONNX export failures only affect the `onnx_cpu_ms_b1` column.
- Energy: needs an NVIDIA GPU + `nvidia-ml-py`; it measures whole-board power incl. idle, so compare dense vs pruned in the same session only.
