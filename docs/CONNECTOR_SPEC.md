# OpenPip Connector Spec

## Connector folder

Each connector lives in:

```text
connectors/{connector_id}/
```

Required files:

```text
manifest.yaml
actions.py
README.md
```

Optional files:

```text
triggers.py
tests/
examples/
```

## manifest.yaml

Example:

```yaml
id: discord
name: Discord
description: Send messages to Discord channels using webhooks.
auth:
  type: webhook_url
actions:
  - send_message
triggers: []
```

## actions.py

Every action should be a normal Python function.

```python
def send_message(config: dict, content: str, **kwargs):
    ...
```

Rules:

1. Never hardcode secrets.
2. Read secrets from `.env`.
3. Return structured results when possible.
4. Support dry-run mode where possible.
5. Do not silently fail.
6. Do not publish private files.
7. Log important side effects.

## Auth types

Suggested auth types:

```text
none
api_key
bearer_token
webhook_url
oauth2
personal_access_token
local_only
```

## Long-term connector goal

Do not write 3,000 integrations by hand.

Build:
- a connector standard
- a connector registry
- an MCP bridge
- an n8n bridge
- community connector templates

That is how the project scales.
