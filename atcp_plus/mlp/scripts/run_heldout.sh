#!/usr/bin/env bash
# HELD-OUT datasets (never used while developing the method): 20 fresh seeds (400-419), frozen settings, nothing tuned on them.
# Usage: bash atcp_plus/mlp/scripts/run_heldout.sh [pima vehicle ionosphere spambase]     (spambase ~45 min, the others ~5 min each)
set -euo pipefail
cd "$(dirname "$0")/../../.."
SEEDS="400 401 402 403 404 405 406 407 408 409 410 411 412 413 414 415 416 417 418 419"
DS=("$@"); [ ${#DS[@]} -eq 0 ] && DS=(pima vehicle ionosphere spambase)
B="magnitude_layerwise l1norm_layerwise taylor_layerwise taylor"; M="atcp_plus atcp_plus_lr1 atcp_plus_nocomp"
for b in $B; do M="$M $b ${b}@lr32"; done
for ds in "${DS[@]}"; do
  python atcp_plus/mlp/run_atcp_plus.py --datasets "$ds" --tag heldout --seeds $SEEDS --pcts 50 80 90 95 98 \
         --methods atcp_plus atcp_plus_lr1 atcp_plus_nocomp plus_random
  python atcp_plus/mlp/run_atcp_plus.py --datasets "$ds" --tag heldout_lowft --seeds $SEEDS --pcts 50 80 90 95 98 --ft-epochs 0 1 3 --no-baselines \
         --methods $M ctl_thinet_lr16 ctl_magnitude_lr16 ctl_taylor_lr16 ctl_l1_lr16 plus_random
done
