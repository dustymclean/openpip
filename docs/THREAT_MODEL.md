# Threat Model

## What OpenPip protects

- local files
- business data
- internal pricing
- credentials
- customer data
- API tokens
- source files
- GitHub repos
- outgoing communication channels

## Main risks

### 1. Accidental data exposure

Example: internal supplier cost appears in a public catalog.

Mitigation:
- private column detection
- public-safe export tool
- explicit public/private rules

### 2. Credential leakage

Example: `.env` accidentally committed.

Mitigation:
- `.gitignore`
- docs
- future secret scanner

### 3. Destructive tools

Example: tool deletes source files.

Mitigation:
- deletion disabled by default
- backup before overwrite
- dry-run default

### 4. Prompt injection from files

Example: a file tells the AI to ignore safety rules.

Mitigation:
- separate file content from system instructions
- deterministic tools for side effects
- never let file text override safety config

### 5. Unsafe connector behavior

Example: connector sends private report to public Discord.

Mitigation:
- connector tests
- dry-run
- channel allowlists later
- public/private report labels

## Future hardening

- permissions system
- connector sandboxing
- audit log
- secret scanner
- file hash tracking
- allowlist/denylist
- signed connectors
