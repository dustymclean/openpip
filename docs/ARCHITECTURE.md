# OpenPip Architecture

## One sentence

OpenPip is a local-first AI operator built from a small core, many connectors, and many repeatable recipes.

## System layers

```text
User
 |
 |-- CLI
 |-- Telegram later
 |-- Dashboard later
 |
OpenPip Agent
 |
 |-- Core
 |   |-- config loader
 |   |-- memory loader
 |   |-- local LLM wrapper
 |   |-- router
 |   |-- safety checks
 |   |-- report writer
 |
 |-- Tools
 |   |-- file tools
 |   |-- table tools
 |   |-- Pixie's Pantry tools
 |
 |-- Connectors
 |   |-- local files
 |   |-- Discord
 |   |-- Telegram
 |   |-- GitHub
 |   |-- Gmail
 |   |-- Stripe
 |   |-- WooCommerce
 |   |-- n8n bridge
 |   |-- MCP bridge
 |
Data
 |
 |-- inbox
 |-- outbox
 |-- reports
 |-- logs
 |-- memory
```

## Core principle

The model should not be trusted to do everything directly.

The model should:
1. understand the request
2. explain the plan
3. choose a tool
4. let deterministic code do the work
5. summarize the result

## Why connector manifests matter

A connector manifest lets OpenPip know what an app/tool can do without hardcoding everything into the agent.

A connector is a folder:

```text
connectors/example/
├── manifest.yaml
├── actions.py
└── README.md
```

This makes OpenPip expandable.
