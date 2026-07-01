# Verification And Documentation Governance

## Verification Matrix

Choose gates by touched risk, not by habit.

| Touch Surface | Minimum Evidence |
| --- | --- |
| Docs only | Read back changed docs, check README index, targeted `rg` for old terms and contradictions |
| Rust core | `cargo fmt`, `cargo check` or build, relevant tests, `clippy` when project requires warnings as errors |
| Rust profile/platform | Profile feature build, isolation scripts, target-specific contract tests |
| Go/GoFrame | Relevant `go test`, generator output check, DAO/entity/do not hand-edited, MySQL-only SQL when required |
| Frontend | Build, relevant tests, design token scan, browser screenshot/interaction when behavior changed |
| Protocol/API | Contract tests, structured errors, auth/scope/idempotency/rate/size checks |
| Hardware/live | Target build plus device logs, analyzer output, and user-visible behavior when claiming live acceptance |
| Release/publish | Clean staged scope, readiness doc, changelog or release notes as repo convention requires |

Do not claim more than the evidence supports.

## Verification Language

Use precise conclusions:

- "Code gate passed" only after the relevant command passes.
- "Contract path passed" only after API/protocol tests or manual contract evidence.
- "Live device passed" only after current hardware/log/user-visible evidence.
- "Release-ready" only when code, integration, live/user acceptance, docs, and known blockers are closed.

If unable to run a gate, state why and what risk remains.

## Documentation Split

Use the repository's existing convention, usually:

- `dev-docs/`: architecture, product boundary, implementation plans, acceptance gates, audits, internal workflow, agent constitution, rollout readiness.
- `docs/`: user-facing usage, deployment, integration, API, hardware wiring, operations, troubleshooting.

Do not put internal agent rules, temporary audits, or phase governance into external docs.

## Write-Back Rules

Update docs when changing:

- project/product boundary
- core architecture or owner layer
- API/schema/manifest/profile
- hardware or live-device behavior
- UI truth source or user workflow
- testing or acceptance gate
- removed legacy surface

Close documentation in the right artifact, not just "some docs":

- Design truth: update or create the active `dev-docs` design/contract/implementation-plan document.
- User truth: update `docs` only when user-facing behavior, configuration, API, wiring, deployment, or troubleshooting changes.
- Acceptance truth: record verification commands, live steps, evidence paths, blocked checks, and remaining risks in the active plan/readiness/audit document used by that repo.

Update the doc index when creating active docs. Archive completed or absorbed one-off plans according to repo convention.

## Drift Lock Closure

Before final response, close the drift lock:

- The user's latest correction is reflected or explicitly scoped out.
- Rejected concepts are gone from active docs and implementation.
- The final answer names which evidence plane passed and which remains unverified.
- Any subagent output used in the conclusion was checked against current files, commands, or diffs.

## Git Hygiene

Before staging, committing, or publishing:

1. Identify repo root with `git rev-parse --show-toplevel`.
2. Inspect `git status --short`.
3. Check nested repos such as `dev-docs/` when present.
4. Check ignored files before adding anything unusual.
5. Stage explicit paths only. Never use `git add .`.
6. Review staged file list.
7. Keep unrelated dirty worktree changes out of the commit.

Ignored files are not added unless the user explicitly names the path and asks for it.

## Final Response Shape

Keep the close-out concise:

- What changed.
- Where it changed.
- What verification ran and result.
- What remains unverified or intentionally out of scope.

Do not soften blockers into success language.
