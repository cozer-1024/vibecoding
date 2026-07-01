# Mid-Project Adoption

Use this when a repo already has code, business behavior, docs, or deployment habits, but lacks reliable vibecoding-style project truth. This is the missing middle between empty-project bootstrap and normal feature work.

## Trigger

Enter adoption mode when any of these are true:

- The project is halfway built, inherited, forked, renamed, or partially refactored.
- There is code but no `AGENTS.md`, no `dev-docs/README.md`, or no reliable current-truth index.
- There are only public `docs/`, README files, issue threads, review comments, or chat logs.
- The product meaning changed and old names/docs/copy still exist.
- The user says 接管, 半路项目, 先立 agent 宪法, 整理真源, 防止后续 agent 漂移, or similar.

Do not treat a half-built repo as an empty project. Existing code and docs may be stale, but they are evidence until audited.

## Adoption Sequence

```text
read-only takeover audit
  -> project stage classification
  -> root constitution decision
  -> internal truth index
  -> current-state audit
  -> owner map / architecture boundary
  -> acceptance and stop condition
  -> first safe task proposal
```

## Read-Only Takeover Audit

Before writing files, inspect:

- repo root, branch, dirty state, ignored files, nested repos
- existing `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, Cursor rules, README, docs, issues, review comments, commit history
- entry points, public APIs, generated contracts, schema, config, deployment scripts, tests
- current source call chains: who creates, who calls, who consumes
- existing docs that are stale, inherited, or contradicted by code
- live/runtime evidence if the current task depends on hardware, deploy, auth, payment, model/provider behavior, or production data

Classify the project:

- active product with missing internal truth
- inherited/forked product with stale semantics
- prototype with real code but no governance
- existing production repo with public docs but no internal owner map
- dirty handoff repo with uncommitted changes and unclear ownership

## Constitution First

If there is no root agent constitution, propose `AGENTS.md` before feature work. Use `assets/project-adoption/AGENTS.md` as the baseline, then adapt it to the repo facts.

If a constitution exists but is technically wrong, stale, or conflicts with framework rules, do not obey it blindly. Report:

1. the exact rule
2. why current repo/framework evidence contradicts it
3. the corrected boundary
4. what changes if the user approves the correction

Changing or creating `AGENTS.md` is a dangerous adoption action. Ask before writing unless the user explicitly asked to create it.

## Internal Truth Index

Prefer `dev-docs/` for internal project truth:

```text
dev-docs/
  README.md
  current-state-audit.md
  architecture.md
  acceptance.md
```

Use templates from `assets/project-adoption/`.

If the repo already has a strong internal docs convention, adapt that convention instead of creating a parallel system. If the repo only has public `docs/`, ask whether to add `dev-docs/` or temporarily use `docs/` with `--truth-dir docs`.

Do not declare `dev-docs/` the only truth source without user confirmation when other teams/tools may still use README, docs, wiki, issues, or deployment notes.

## Dangerous Adoption Actions

Stop for user confirmation before:

- creating or rewriting `AGENTS.md`
- declaring `dev-docs/` as the internal source truth
- moving, archiving, deleting, or mass-renaming old docs
- reframing product name, public README, UI copy, marketing language, or external docs
- deleting legacy API, fields, routes, config, caches, compatibility branches, or generated contracts
- creating a nested `dev-docs` git repo
- marking the project as adoption-failed or impossible to continue
- changing commit/release workflow

Allowed without confirmation:

- read-only audit
- listing conflicts and stale surfaces
- drafting a proposed adoption plan
- creating a temporary local note outside the project
- running non-destructive validation commands

## First Safe Task

After adoption, the first implementation task must be small enough to prove the new governance loop:

```text
current-state audit evidence
  -> owner decision
  -> contract/test gate
  -> implementation
  -> doc write-back
  -> handoff state
```

Do not start with a broad cleanup, full rewrite, or public product copy replacement unless the user explicitly chose that as the first task.

## Guardrail Check

For adopted repos, run:

```bash
scripts/check_project_guardrails.py <project-root> --mode adoption
```

If the project only has `docs/` and adoption is intentionally transitional:

```bash
scripts/check_project_guardrails.py <project-root> --mode adoption --truth-dir docs
```

The script checks structure only. The Evidence Log and current-state audit still require honest source reading.

