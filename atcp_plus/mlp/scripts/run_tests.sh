#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
python -m pytest atcp_plus/mlp/tests -q
