#!/usr/bin/env bash
# Everything, in order of value: ~2 h on one CPU core (no GPU needed). Safe to interrupt and re-run: seeds are checkpointed.
set -euo pipefail
D="$(dirname "$0")"
bash "$D/run_final.sh"; bash "$D/run_lowft.sh"; bash "$D/run_heldout.sh"; bash "$D/analyze_all.sh"
