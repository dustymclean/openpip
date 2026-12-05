# OpenPip Safety Policy

OpenPip is a local operator. That means it can become powerful. Power requires rules.

## Core safety rules

1. Do not delete files by default.
2. Do not overwrite source files without backup.
3. Do not publish private pricing, cost, margin, profit, or credentials.
4. Do not send emails/messages without explicit user approval.
5. Do not push to GitHub without explicit user approval.
6. Use dry-run mode by default for external side effects.
7. Keep public files separate from internal files.

## Pixie's Pantry-specific public/private rules

Internal owner files may contain:

- supplier cost
- distributor cost
- margin
- profit
- internal wholesale math
- private vendor notes

Public/customer files may contain:

- product name
- brand
- SKU if safe
- description
- image URL
- retail price
- public sale price
- category
- badges
- compatibility notes

## Credentials

Secrets belong in `.env`.

Never commit:

- API keys
- tokens
- OAuth secrets
- webhooks
- private customer data
- local database dumps
