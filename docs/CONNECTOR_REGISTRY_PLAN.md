# Connector Registry Plan

## Goal

Create an open connector ecosystem without depending on a proprietary hosted platform.

## Connector categories

### Local-first

- local_files
- sqlite
- csv_xlsx
- markdown
- browser/playwright

### Communication

- Discord
- Telegram
- Gmail
- Slack later
- Matrix later

### Business

- Stripe
- WooCommerce
- Shopify later
- Square later
- QuickBooks later

### Developer

- GitHub
- GitLab later
- local git
- Docker later

### Automation bridges

- n8n
- MCP
- webhooks

## Registry structure

```text
connectors/
  github/
    manifest.yaml
    actions.py
    README.md
    tests/
```

## Approval rules for official connectors

An official connector should have:

- manifest
- README
- no hardcoded secrets
- dry-run mode for side effects
- tests
- clear auth instructions
- safety notes
