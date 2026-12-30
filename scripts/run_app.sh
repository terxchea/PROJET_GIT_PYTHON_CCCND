#!/usr/bin/env bash
# Lance le dashboard
set -euo pipefail
cd "$(dirname "$0")/.."

source .venv/bin/activate
python -m src.app.main
