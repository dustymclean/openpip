# Contributing to OpenPip

OpenPip is intended to become a serious local-first open-source AI operator.

Contributions are welcome in these areas:

- core agent design
- connector development
- local file tools
- table/spreadsheet tools
- Pixie's Pantry workflow examples
- docs and tutorials
- safety and privacy improvements
- MCP bridge support
- n8n bridge support
- tests
- packaging and installer scripts

## Project principles

1. Local-first by default.
2. Free to run locally.
3. Open-source and inspectable.
4. Deterministic tools before vague AI behavior.
5. No hidden data exfiltration.
6. No hardcoded secrets.
7. No destructive file operations by default.
8. Keep public and private business outputs separate.

## How to add a connector

1. Copy `connectors/_template_connector`.
2. Rename the folder.
3. Update `manifest.yaml`.
4. Implement actions in `actions.py`.
5. Add a README.
6. Add tests.
7. Never commit credentials.

## Pull request checklist

Before opening a PR:

- [ ] Code runs locally.
- [ ] No secrets are committed.
- [ ] Tests pass.
- [ ] README/docs are updated if behavior changed.
- [ ] Actions are safe by default.
- [ ] External side effects support dry-run mode where practical.
