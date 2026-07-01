# dev-docs Current Truth Index

This directory is the internal source-truth index for a mid-project Vibecoding adoption. It records the current repo truth before new work changes architecture, behavior, documentation, or git boundaries.

## Active Documents

- [current-state-audit.md](current-state-audit.md) - current truth inventory, product boundary, call chains, dangerous adoption actions, and handoff state.
- [architecture.md](architecture.md) - owner layers, forbidden paths, dependency direction, and one mainline architecture.
- [acceptance.md](acceptance.md) - verification gates, Evidence Log, stop conditions, and Drift Lock.

## Source Priority

1. Current code, tests, scripts, generated contracts, runtime logs, live/user evidence, and current git state.
2. Root `AGENTS.md`.
3. This README and the active documents above.
4. Existing README/docs/issues/review comments/commit history that still match current code.
5. Archive or inherited material as history only.

## Adoption Rule

Do not treat this repo as empty. Existing code and docs may be wrong, stale, or inherited, but they are still evidence until audited.

Dangerous adoption actions require user confirmation before execution.

