# Security Policy

OpenPip is a local operator. It may eventually read files, call APIs, send messages, run scripts, and produce business outputs. That means security matters from the beginning.

## Reporting vulnerabilities

Until a formal security contact exists, open a GitHub issue with minimal reproduction details and avoid posting sensitive credentials or private data.

## Secrets policy

Never commit:

- API keys
- OAuth secrets
- Telegram bot tokens
- Discord webhook URLs
- Stripe keys
- Gmail credentials
- customer data
- local database dumps
- internal pricing files

Use `.env` for credentials.

## Default-deny behavior

Dangerous features should be disabled by default:

- shell command execution
- file deletion
- overwriting source files
- sending external messages
- publishing to GitHub
- modifying third-party systems

## Public/private data boundary

OpenPip must treat internal cost/margin/pricing data as private unless explicitly exported into an internal owner report.

Public exports must avoid:

- supplier cost
- distributor cost
- wholesale cost
- margin
- profit
- private vendor notes
- credentials
- internal-only URLs
