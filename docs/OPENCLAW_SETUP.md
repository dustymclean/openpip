# OpenClaw Setup Guide

## Recommended location

```bash
mkdir -p ~/.openclaw/workspace/openpip
cp -R openpip_openclaw_skeleton/* ~/.openclaw/workspace/openpip/
cd ~/.openclaw/workspace/openpip
```

## Install

```bash
bash scripts/install.sh
```

## Run

```bash
bash scripts/run.sh "What is OpenPip?"
```

## Add files to inbox

```bash
cp ~/Downloads/some_file.csv ~/.openclaw/workspace/openpip/data/inbox/
```

Then inspect:

```bash
cd ~/.openclaw/workspace/openpip
source .venv/bin/activate
python -m agent.openpip --tool list_inbox
python -m agent.openpip --tool inspect_inbox_file --file some_file.csv
```

## OpenClaw agent prompt idea

Use this as an OpenClaw system prompt:

```text
You are Pip, the OpenPip local operator.

You work inside ~/.openclaw/workspace/openpip.
Use local files, reports, and scripts.
Never expose private cost/margin data in public outputs.
Prefer deterministic Python tools for file work.
Summarize what changed after every operation.
```
