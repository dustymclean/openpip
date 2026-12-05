# MVP Spec

## MVP name

OpenPip v0.1 — Local Operator Skeleton

## MVP promise

A user can install OpenPip locally, run it from the command line, list available connectors, inspect files in an inbox, compare two tables, and write reports.

## MVP user story

As an independent builder, I want a local AI coworker skeleton that can read memory, inspect files, run safe tools, and save reports so I can build custom automations without paid AI credits.

## Required MVP features

- Python package structure
- CLI entrypoint
- Ollama local model call
- durable markdown memory
- connector manifest discovery
- local file connector
- report writer
- table compare tool
- public/private data warning
- OpenClaw setup docs
- tests
- install script
- smoke test

## Not in MVP

- full Telegram bot
- OAuth flows
- real Gmail integration
- real Stripe integration
- real WooCommerce integration
- production MCP client
- production n8n workflow runner
- GUI dashboard
- sandboxed code execution
- hosted mode
