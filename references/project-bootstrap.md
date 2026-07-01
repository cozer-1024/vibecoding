# Project Bootstrap

Use this when the project has not started or is effectively empty. If the repo already has real code, business behavior, deployment scripts, or inherited docs, use `references/mid-project-adoption.md` instead.

## Bootstrap Rule

Do not start coding into an empty project from memory or taste. First create the minimum governance surface that future agents can obey.

This artifact set is intentionally small because it mirrors the user's repeated project pattern: root agent constitution, `dev-docs` current-truth index, project boundary, architecture owner map, acceptance evidence, drift lock, and stop condition. It is not a generic startup framework.

For a truly empty project, the root agent constitution starts as a bootstrap-stage constraint before code exists. It must stop the agent from writing code, choosing frameworks, or creating a product direction until the product has been shaped into one recommended mainline and the user has confirmed hard constraints. After the product boundary, stack, and owner map are settled, the constitution is finalized and treated as current truth.

The templates are required when there is no stronger repo-local convention. The script is the mechanical acceptance check for this scaffold.

If an existing repo only has `docs/`, prefer mid-project adoption, not empty bootstrap. Add `dev-docs/` for internal truth only after confirming that this will not conflict with the repo's current documentation workflow. If that would be too disruptive for the first pass, run `scripts/check_project_guardrails.py <project-root> --mode adoption --truth-dir docs` as a transitional check and record whether the repo will later migrate to `dev-docs/`.

## Required Artifact Set

Create or adapt these files unless the repo has a stronger existing convention:

```text
AGENTS.md
dev-docs/
  README.md
  project-initiation.md
  architecture.md
  acceptance.md
```

Use templates from `assets/project-bootstrap/`.

## File Responsibilities

- `AGENTS.md`: bootstrap-stage then finalized hard agent constitution, language preference, architecture-first rules, forbidden shortcuts, framework-practice requirements, verification requirements, git hygiene.
- `dev-docs/README.md`: current truth index, active docs, archive rule, source priority.
- `dev-docs/project-initiation.md`: product/project boundary, vague-idea shaping, one recommended mainline, why build, goals, non-goals, first closed loop, success standard.
- `dev-docs/architecture.md`: technology-stack decision, framework best-practice contract, owner layers, dependency direction, core contracts, adapters, data flow, risk boundaries.
- `dev-docs/acceptance.md`: bootstrap gates, framework-practice gates, required evidence expectations, stop conditions, drift lock, release/readiness language.

## Bootstrap Sequence

1. Inspect the directory and existing files.
2. If the directory is not a git repo, do not assume commit workflow.
3. Create or draft the bootstrap-stage `AGENTS.md` before product shaping, technology choice, scaffolding, or code.
4. Determine what product the user is trying to build, then connect vague or simple ideas into one recommended mainline. The agent may name possible leverage points and a long-term route, but the first phase must still close one real loop.
5. Draft product boundary, non-goals, rejected concepts, first closed loop, and stop condition with the user in `dev-docs/project-initiation.md`.
6. Recommend one technology stack from the product, deployment, resource, ecosystem, and user constraints. Mention alternatives only to explain why they are not the mainline. Ask the user to confirm hard constraints and the recommended stack.
7. Create or adapt the full artifact set, including architecture owner layers, framework best-practice contract, verification gates, drift lock, and finalized agent constitution.
8. Run `scripts/check_project_guardrails.py <project-root>` and fix failures.
9. Only then scaffold code or install frameworks.

## Minimum Acceptance For Bootstrap

- The project can answer what it is and is not.
- The user's vague idea has been connected into one recommended product mainline.
- There is one active doc index.
- The first loop is named.
- The architecture has owner layers.
- The technology stack has one confirmed recommendation and a framework-practice contract.
- Verification gates are named even if not implemented yet.
- The user can hand the repo to another agent and it knows where to start.

## Do Not Bootstrap

Do not overwrite a mature repo's current docs with generic templates. If current truth exists, switch to mid-project adoption, update it in the repo's style, and link the current artifact from its index.

Do not create a second `dev-docs` truth beside existing docs. The method is one active truth index, not a parallel paperwork system.
