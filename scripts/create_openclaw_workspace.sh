#!/usr/bin/env bash
set -euo pipefail

TARGET="${OPENCLAW_WORKSPACE:-$HOME/.openclaw/workspace/openpip}"

mkdir -p "$TARGET"
rsync -av --exclude ".venv" --exclude "__pycache__" ./ "$TARGET"/

echo "Copied OpenPip skeleton to $TARGET"
echo "Next:"
echo "cd $TARGET"
echo "bash scripts/install.sh"
