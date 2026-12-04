#!/usr/bin/env bash
# Zero / low fine-tuning regime (0, 1, 3 epochs) + selection-vs-compensation controls: 20 fresh seeds (300-319), 6 datasets. ~25 min.
set -euo pipefail
cd "$(dirname "$0")/../../.."
SEEDS="300 301 302 303 304 305 306 307 308 309 310 311 312 313 314 315 316 317 318 319"
DS=("$@"); [ ${#DS[@]} -eq 0 ] && DS=(titanic breast_cancer banknote sonar wine digits)
B="magnitude_layerwise l1norm_layerwise taylor_layerwise taylor"; M="atcp_plus atcp_plus_lr1 atcp_plus_nocomp"
for b in $B; do M="$M $b ${b}@lr32"; done
COMMON="--seeds $SEEDS --pcts 50 80 90 95 98 --ft-epochs 0 1 3 --no-baselines"
for ds in "${DS[@]}"; do
  python atcp_plus/mlp/run_atcp_plus.py --datasets "$ds" --tag lowft  $COMMON --methods $M
  python atcp_plus/mlp/run_atcp_plus.py --datasets "$ds" --tag lowft2 $COMMON --methods ctl_magnitude_lr16 ctl_taylor_lr16 ctl_l1_lr16 plus_random
  python atcp_plus/mlp/run_atcp_plus.py --datasets "$ds" --tag lowft3 $COMMON --methods ctl_thinet_lr16
done
