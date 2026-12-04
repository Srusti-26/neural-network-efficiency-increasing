#!/usr/bin/env bash
# Regenerate every table / figure from the raw per-run CSVs in atcp_plus/mlp/results/<dataset>/.
set -euo pipefail
cd "$(dirname "$0")/../analysis"
python analyze_final.py
python analyze_lowft.py
python analyze_ctl.py
python analyze_thinet.py
python analyze_heldout.py pima vehicle ionosphere spambase
python analyze_heldout_lowft.py pima vehicle ionosphere spambase
python analyze_controls.py dev
python analyze_controls.py heldout
python make_summary.py
