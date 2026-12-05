# API Contracts

This document defines the shape of OpenPip internal results.

## Tool result contract

Tools should eventually return this structure:

```json
{
  "ok": true,
  "tool": "compare_tables",
  "summary": "Compared two files and wrote three reports.",
  "outputs": [
    {
      "type": "file",
      "path": "data/reports/added_rows.csv",
      "label": "Added rows"
    }
  ],
  "warnings": [],
  "errors": [],
  "metadata": {}
}
```

## Connector action contract

Connector actions should use the same structure.

```json
{
  "ok": true,
  "connector": "discord",
  "action": "send_message",
  "summary": "Message sent.",
  "dry_run": false,
  "outputs": [],
  "warnings": [],
  "errors": [],
  "metadata": {
    "channel": "owner-alerts"
  }
}
```

## Why structured results matter

The AI model should not have to guess what happened.

The deterministic tool should return structured facts, and the AI can summarize those facts in plain English.
