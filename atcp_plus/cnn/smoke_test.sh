#!/bin/sh
# 1-minute end-to-end check of every stage on synthetic data (CPU or GPU). Run this BEFORE any long job.
set -e
OUT=${1:-runs_smoke}; rm -rf "$OUT"
python run_cnn.py dense --arch vggtiny --dataset synthetic --seeds 0 1 2 --epochs 4 --lr 0.05 --out "$OUT"
python run_cnn.py tune  --arch vggtiny --dataset synthetic --out "$OUT" --lrs 0.01 0.05 --tune-epochs 1 --methods qrw+ridge magnitude+none thinet+ridge tp_magnitude
python run_cnn.py sweep --arch vggtiny --dataset synthetic --out "$OUT" --tier standard --seeds 0 1 2 --ratios 0.3 0.5 0.7 --ft 0 1 \
       --methods qrw+ridge magnitude+none thinet+ridge tp_magnitude --save-pruned
python analyze_cnn.py --runs "$OUT" --out "$OUT/report"
python deploy_bench.py --arch vggtiny --classes 4 --dense "$OUT/ckpt/vggtiny_synthetic_s0.pt" --ckpt-dir "$OUT/ckpt_pruned" --tag vggtiny --batches 1 8 --iters 20 --out "$OUT/bench.csv"
echo "SMOKE TEST PASSED"
