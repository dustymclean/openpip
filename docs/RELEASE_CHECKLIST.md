# Release Checklist

Before publishing OpenPip publicly:

## Legal / project

- [ ] Replace placeholder LICENSE with full AGPL-3.0 text.
- [ ] Confirm project name availability.
- [ ] Add clear disclaimer that third-party services may have their own costs/limits.
- [ ] Add contribution terms.

## Security

- [ ] Confirm `.env` ignored.
- [ ] Run secret scan.
- [ ] Remove private data from examples.
- [ ] Confirm no real webhooks/tokens.
- [ ] Confirm destructive features are disabled by default.

## Code

- [ ] Run smoke test.
- [ ] Run pytest.
- [ ] Test clean install.
- [ ] Test OpenClaw workspace install.
- [ ] Test example table comparison.
- [ ] Confirm CLI help works.

## Docs

- [ ] README complete.
- [ ] OpenClaw setup guide complete.
- [ ] Connector spec complete.
- [ ] Safety policy complete.
- [ ] Roadmap complete.
- [ ] Tutorial Part 1 drafted.

## GitHub

- [ ] Add issue templates.
- [ ] Add PR template.
- [ ] Add GitHub Actions test workflow.
- [ ] Add topics/tags.
- [ ] Add release notes.
