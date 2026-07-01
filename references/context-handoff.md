# Context Handoff

Use this when the current agent window is getting too large, when the user asks for text to paste into a new Codex/Cursor window, or when a project is being handed to another agent.

The user's proven pattern is a copy-paste-ready markdown block, not a loose summary. It must carry forward implementation facts and drift warnings together.

## Handoff Must Include

1. Project path, branch, date, and target environment.
2. Hard instructions to preserve, especially language, `AGENTS.md`, doc split, no patching, no browser/server/hardware action unless requested.
3. Current git state for every relevant repo, including nested `dev-docs`.
4. Latest commits for each repo.
5. What changed in the current window, grouped by owner layer.
6. Files changed but not committed, including untracked docs.
7. Current validation evidence: exact commands and pass/fail result.
8. Runtime state: running services, ports, stale process warnings, device/deploy state if relevant.
9. Current architecture/product boundary and what must not drift.
10. Known risks, blocked evidence, and unresolved user decisions.
11. Exact next commands or next safest action.

## Handoff Shape

Use this structure:

````markdown
# <Project> New-Window Handoff

工作目录：
当前日期：

必须遵守：
- ...

## Current Git State

Main repo:
```text
...
```

Nested docs repo, if any:
```text
...
```

## Current Truth

- Product boundary:
- Owner layer:
- Current source docs:
- Rejected concepts:

## Work Completed In This Window

### <owner layer / feature area>
- ...

## Validation Evidence

Passed:
```bash
...
```

Not run / missing evidence:
- ...

## Drift Warnings

- Do not ...
- Keep ...

## Next Safe Steps

1. ...
2. ...
````

## Anti-Drift Rules

- Do not hide dirty/untracked files. Include them.
- Do not summarize tests as "all passed" without commands and results.
- Do not omit nested repo state.
- Do not omit "what not to do"; drift warnings are part of the handoff.
- Do not give a generic continuation prompt. The next agent must be able to start from paths, files, commands, and current boundaries.
- If the handoff includes suggested commits, use explicit pathspecs. Never suggest `git add .`.
