# Agent Drift Lock

Use this when the user asks for strict non-drift behavior, when a task spans architecture/code/docs/git, or before claiming a project can be handed to another agent.

Drift means the agent's next action is no longer controlled by the current task boundary, current source truth, owner layer, user correction, or fresh verification evidence.

## 1. Boundary Lock

- Answer boundary questions first: layer, plane, contract, product boundary, repo boundary, or evidence plane.
- Split conclusions by plane: code, docs, runtime, live device, user-visible behavior, git/release.
- If the task is read-only (`先看`, `不动代码`, `先给判断`), do not edit until the user switches to execution.
- If the user asks whether something already exists, inspect current repo evidence and answer yes/no with paths before proposing design.

## 2. Source-Truth Lock

- Current code, tests, scripts, generated contracts, logs, live evidence, and git state beat memory and old sessions.
- `dev-docs/README.md` is the internal truth index when the repo uses it; stale entry docs must be updated before future work follows them.
- `dev-docs/` is for internal architecture, planning, audit, acceptance, and continuity. `docs/` is for user/deploy/API/hardware-operation truth.
- In half-built or inherited repos, absence of `dev-docs` means adoption work is needed; it is not a reason to skip current code truth or treat the repo as empty.
- In Cursor or non-Codex environments, conversation history may be weak. Use `agent-transcripts/`, chat exports, current diff, commit history, review comments, and active docs as substitute pattern evidence.
- Archive docs are historical evidence, not current authority unless the active README points back to them.

## 3. Architecture Lock

- Give one mainline architecture. Avoid option theater, priority matrices, and broad "must/should/later" buckets unless the user explicitly asks for planning variants.
- Prefer the flattest workable model. Add layers only when current code truth proves a real owner boundary.
- Rejected concepts must be removed everywhere: names, docs, fields, routes, tests, templates, and implementation.
- Every major plan needs a stop condition: what ends this topic and what evidence proves it.
- Governance or verification tools must not escape into runtime product features unless the user explicitly changes the product boundary.

## 4. Implementation Lock

- Start with contract/schema/profile/report/manifest/trait/SPI where relevant, then owner service/core, then thin adapters/UI/CLI/API.
- Do not let UI, route handlers, protocol adapters, prompts, temporary scripts, or local mocks own core semantics.
- Do not keep old fields, routes, caches, compatibility branches, or product remnants unless there is a current product migration decision.
- Do not remove reconciliation, identity, permission, or verification fields for speed or convenience.
- If user-visible style already exists, reuse the current component language, skeletons, i18n, spacing, and interaction patterns; do not invent a new visual direction.

## 5. Debug And Review Lock

- For bugs or performance issues, isolate the real chain first: logs, call path, timings, dependencies, environment, and current state.
- For non-trivial bugs, audit when the behavior entered: recent commits, `git log -- <path>`, blame, relevant diffs, branch/tag comparison, or bisect/manual narrowing.
- Search upstream official docs, release notes, source, GitHub issues, and GitHub PRs when the issue could come from framework/library/runtime/browser/OS/device/protocol behavior. If network is unavailable, record the missing upstream evidence instead of guessing.
- Keep hypotheses falsifiable. Do not call something the root cause until it explains the symptom, failing layer, and current evidence.
- Do not default to upgrades, rewrites, prewarming, broader compatibility, or throughput tricks before proving they match the user's workflow.
- If a reviewer or agent finding is disputed, inspect framework internals and current implementation before patching. Remove invalid findings rather than patching around them.
- Once the bottleneck and direction are clear and the user says to execute, implement instead of lingering in analysis.

## 6. Verification Lock

- Verification must match the touched risk: code gates, contract tests, UI build/browser checks, live-device evidence, docs indexing, git checks.
- Do not claim live readiness from build success, UI readiness from backend tests, release readiness from local tests, or correctness from old logs.
- For live/latency questions, measure the live path when available; otherwise state the exact missing evidence.
- Split final status into code gate, contract chain, UI verification, live/user acceptance, and release readiness.

## 7. Git Lock

- Before staging or committing, prove repo root, nested repos, ignored paths, staged names, and untracked required files.
- Never use `git add .` in mixed or nested-repo work.
- Ignored files stay ignored unless the user explicitly names them.
- If existing staged files are unrelated, use explicit pathspecs and, when needed, `git commit --only -- <pathspec...>`.
- For nested `dev-docs`, verify and commit parent repo and `dev-docs` separately.

## 7.5 Adoption Lock

- Creating or rewriting agent constitution files is a governance change; stop for user confirmation unless explicitly requested.
- Declaring `dev-docs` as internal source truth is a source-truth change; stop for user confirmation when the repo previously relied on README, `docs`, wiki, issues, or review comments.
- Moving/deleting old docs, reframing product naming, removing legacy APIs/fields/routes/config, or creating a nested docs repo are dangerous adoption actions and require user confirmation.
- Handoff text for a large context must include what must not drift, not only what was done.

## 8. Hardware + Frontend Lock

- Audit the real call chain before touching UI hardware selectors: who discovers, who persists, who validates, who applies, who displays.
- Saved configuration and live discovery candidates are separate layers; an empty candidate set before a real scan is not proof the saved config is invalid.
- Device identity, capability reports, validation, runtime apply/reload, and degraded reasons belong in backend/platform contracts, not UI conditionals.
- UI form state is a draft over backend truth. Active runtime/session truth must come from backend snapshots.
- Public UI should use platform-neutral labels; raw ALSA/V4L2/Linux path/provider diagnostics belong in adapter diagnostics or internal docs.

## 9. Multi-Agent Lock

- Subagents can audit independent surfaces, but they do not own final truth.
- Each subagent needs exact source truth, scope, write boundary, and expected evidence.
- The main agent must verify subagent claims against files, diffs, commands, and the active task boundary.

## Hard Stop Triggers

Stop before coding or finalizing if any item is true:

- Current source truth conflicts with memory or a previous conversation.
- User correction rejects a concept that still appears in the draft.
- A plan contains no stop condition.
- A bug fix has no reproduction, no failing layer, or no evidence-backed hypothesis.
- A regression is being fixed without checking git history when the introduction window matters.
- A dependency/framework/runtime explanation is asserted without upstream evidence or an explicit "not checked" boundary.
- A UI/API/adapter owns semantics that belong in core/contract/service.
- Verification relies on old output, assumptions, or unrelated gates.
- The commit set contains ignored, unrelated, nested-repo, or untracked-required ambiguity.
- The only proposed gain is speed while correctness, reconciliation, safety, or user-visible truth is weakened.
- A half-built repo is being treated as empty bootstrap.
- A governance/source-truth/product-boundary change is about to be made without user confirmation.
