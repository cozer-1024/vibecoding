# Mid-Project Adoption Lifecycle

Scenario: the user points the agent at a half-built web/API repo. It has working code, a README, public `docs/`, several uncommitted files, and no `dev-docs` or reliable `AGENTS.md`. The user wants the next feature implemented without agent drift.

## 1. Do Not Start Coding

Wrong first move:

```text
Add the requested filter directly in the controller and UI.
```

Correct first move:

```text
I will first do a read-only takeover audit because this repo has code but no internal source-truth index.
```

## 2. Read-Only Takeover Audit

Audit notes:

- `git status --short` shows dirty UI files and untracked docs.
- README describes an old product name.
- `docs/recommendation-design.md` is current for recommendation, but `docs/architecture.md` conflicts with code.
- API contract lives in `api/api/query/v1/query.go`.
- Real logic owner is `api/internal/logic/work_list.go`.
- Frontend calls start in `src/api/query.ts` and `useWorkList`.
- No root `AGENTS.md` exists.

## 3. Dangerous Action Check

Before writing governance files, the agent asks:

```text
This repo has code but no agent constitution or internal truth index. I recommend adding root AGENTS.md and dev-docs/current-state-audit.md as the adoption surface. This changes future agent behavior and source-truth routing. Confirm before I write those files.
```

If the user says yes, proceed. If not, keep findings in the reply or in a temporary note outside the repo.

## 4. Adoption Artifacts

Create or adapt:

```text
AGENTS.md
dev-docs/README.md
dev-docs/current-state-audit.md
dev-docs/architecture.md
dev-docs/acceptance.md
```

`current-state-audit.md` records:

- current product boundary
- inherited or stale product semantics
- real call chains
- owner map
- dangerous adoption actions
- handoff state

## 5. First Safe Feature

Only after adoption, implement the first small feature:

```text
contract change
  -> owner logic
  -> adapter/API
  -> UI state
  -> tests
  -> docs write-back
```

If the feature requires deleting old fields, renaming product copy, or changing public docs, stop for user confirmation.

## 6. Verification

Run mode-specific guardrails:

```bash
scripts/check_project_guardrails.py <project-root> --mode adoption
```

Then run project-specific gates from the adopted `AGENTS.md` and `dev-docs/acceptance.md`.

## 7. Handoff

If context is large, produce a copy-paste handoff:

- repo path and branch
- current git status for parent and nested docs
- latest commits
- adoption files created
- feature files changed
- validation commands and results
- drift warnings
- exact next commands

Do not omit untracked docs. Do not say "all good" without evidence.
