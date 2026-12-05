#!/usr/bin/env bash
set -euo pipefail

echo "Installing OpenPip..."

python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

if [ ! -f ".env" ]; then
  cp configs/.env.example .env
  echo "Created .env from configs/.env.example"
fi

echo "Install complete."
echo "Run: source .venv/bin/activate && python -m agent.openpip 'What can you do?'"
