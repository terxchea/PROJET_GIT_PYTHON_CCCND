#!/usr/bin/env bash
# Crée le venv et installe les dépendances
set -euo pipefail
cd "$(dirname "$0")/.."

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
