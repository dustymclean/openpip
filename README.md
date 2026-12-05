# OpenPip — Local AI Coworker

**A privacy-oriented, extensible local operator built around Ollama, Python tools and connector manifests.**

Prototype release by Dusty McLean. The file tools, catalog diff and report writer work without a model or cloud API. Ollama is optional for local chat. Connector manifests are extensibility scaffolding; most external integrations are not implemented.

## 60-second demo

Use Python 3.12 (tested).

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m agent.openpip --list-connectors
python -m agent.openpip --tool compare_tables --old example_old.csv --new example_new.csv --key sku
python -m pytest
```

On Windows, use `py -3.12 -m venv .venv` then `.venv\Scripts\Activate.ps1`.

The synthetic comparison produces one added, one removed and one shared row, plus three CSV reports. No API key is required.

For local chat, install Ollama separately, pull `qwen2.5:3b`, and run `python -m agent.openpip "What can you do?"`.

## Architecture

```mermaid
flowchart TD
    CLI[Python CLI] --> Router[Tool router]
    CLI --> Model[Ollama local model]
    Model --> Memory[Local project memory]
    Router --> Inbox[File inspection]
    Router --> Diff[Table comparison]
    Router --> Registry[Connector registry]
    Diff --> Reports[Local report store]
    Registry --> Safety[Enabled connector check]
```

## Security and limitations

This is a starter framework, not a hardened sandbox. Only enable trusted connectors: Python connector code runs with the local process's permissions. Use synthetic files for demos; keep private data, credentials and generated reports untracked. Local dataset comparison reports may contain private columns and must be reviewed before export.

## License

AGPL-3.0-or-later (see LICENSE).

---

## The core idea

A normal chatbot does this:

```text
You ask -> it answers
```

OpenPip should do this:

```text
You ask
-> it reads memory
-> it inspects files
-> it chooses a tool
-> it runs code
-> it saves an output
-> it reports what happened
```

That is the difference between an AI assistant and an AI operator.

---

## Mission

OpenPip exists because small businesses, disabled founders, rural operators, researchers, creators, students, and independent builders deserve access to AI automation without enterprise pricing.

The project goal is:

```text
local-first
free to use
open source
file-aware
connector-based
privacy-respecting
small-business useful
```

---

## What this skeleton includes

```text
openpip_openclaw_skeleton/
├── agent/                         # CLI entrypoint
├── core/                          # memory, router, connectors, reports, safety
├── connectors/                    # app/tool connector folders
│   ├── local_files/
│   ├── discord/
│   ├── telegram/
│   ├── github/
│   ├── gmail/
│   ├── stripe/
│   ├── woocommerce/
│   ├── n8n_bridge/
│   ├── mcp_bridge/
│   ├── pixies_pantry/
│   └── _template_connector/
├── tools/                         # reusable local Python tools
├── recipes/                       # workflow recipes
├── memory/                        # durable markdown memory
├── configs/                       # YAML settings and .env example
├── data/
│   ├── inbox/                     # files to inspect
│   ├── outbox/                    # generated outputs
│   ├── reports/                   # reports
│   └── logs/                      # logs
├── docs/                          # tutorial and design docs
├── scripts/                       # install/run helpers
├── tests/                         # starter tests
└── .github/workflows/             # CI placeholder
```

---

## Install

```bash
cd openpip_openclaw_skeleton
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Install Ollama if needed:

```bash
brew install ollama
```

Pull starter local models:

```bash
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
```

---

## Run

Ask the local agent:

```bash
python -m agent.openpip "What can you do?"
```

List connectors:

```bash
python -m agent.openpip --list-connectors
```

List inbox files:

```bash
python -m agent.openpip --tool list_inbox
```

Write a report:

```bash
python -m agent.openpip --tool write_report --title "First OpenPip Test" --body "OpenPip is alive."
```

Inspect a file in the inbox:

```bash
cp /path/to/some_file.csv data/inbox/
python -m agent.openpip --tool inspect_inbox_file --file some_file.csv
```

Compare two CSV/XLSX files:

```bash
python -m agent.openpip --tool compare_tables --old old.csv --new new.csv --key sku
```

---

## Recommended OpenClaw install location

```bash
mkdir -p ~/.openclaw/workspace/openpip
cp -R openpip_openclaw_skeleton/* ~/.openclaw/workspace/openpip/
cd ~/.openclaw/workspace/openpip
bash scripts/install.sh
bash scripts/run.sh "Explain what OpenPip is."
```

---

## Design rule

OpenPip should be built as:

```text
small core + many connectors + many recipes
```

Not as one giant script.

The core should know how to:

- load memory
- load connector manifests
- list tools
- run safe tools
- write reports
- explain what happened

Connectors should handle app-specific behavior.

Recipes should handle repeatable workflows.

---

## License recommendation

For the main project:

```text
AGPL-3.0-or-later
```

Why: if someone turns your work into a hosted service and modifies it, AGPL helps keep improvements open.

This skeleton includes a placeholder license file. Replace `LICENSE` with the full AGPL-3.0 license text before publishing.
