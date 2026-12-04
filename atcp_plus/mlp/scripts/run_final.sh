#!/usr/bin/env bash
# Confirmatory run on the 6 DEVELOPMENT datasets: 20 fresh seeds (200-219), frozen settings. ~40 min on one CPU core.
# Usage: bash atcp_plus/mlp/scripts/run_final.sh [dataset ...]        (resumable: finished datasets are skipped)
set -euo pipefail
cd "$(dirname "$0")/../../.."
SEEDS="200 201 202 203 204 205 206 207 208 209 210 211 212 213 214 215 216 217 218 219"
DS=("$@"); [ ${#DS[@]} -eq 0 ] && DS=(titanic breast_cancer banknote sonar wine digits)
for ds in "${DS[@]}"; do
  python atcp_plus/mlp/run_atcp_plus.py --datasets "$ds" --tag final --seeds $SEEDS --pcts 50 80 90 95 98
done
