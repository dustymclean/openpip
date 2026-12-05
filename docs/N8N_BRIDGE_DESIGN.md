# n8n Bridge Design

## Goal

Let OpenPip trigger optional self-hosted n8n workflows.

## Why n8n

n8n can handle many app automations without OpenPip implementing every API directly.

OpenPip should not depend on n8n, but it can use n8n as an optional bridge.

## Example

```text
OpenPip detects new Medusa products
-> OpenPip writes report
-> OpenPip calls n8n webhook
-> n8n sends Discord/Telegram notification
```

## Bridge action

```text
connector: n8n_bridge
action: call_webhook
inputs:
  webhook_url
  payload
  secret
  dry_run
```

## Safety

- dry-run default
- no secrets in recipe files
- use `.env`
- log webhook status
- never send internal cost reports to public channels
