#!/usr/bin/env bash
set -euo pipefail

echo "Running OpenPip smoke test..."

if [ ! -d ".venv" ]; then
  echo "No .venv found. Running install first..."
  bash scripts/install.sh
fi

source .venv/bin/activate

python -m agent.openpip --list-connectors
python -m agent.openpip --tool list_inbox
python -m agent.openpip --tool compare_tables --old example_old.csv --new example_new.csv --key sku

echo "Smoke test complete."
