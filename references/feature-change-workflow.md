# Feature, Modification, Refactor Workflow

Use this for adding features, changing behavior, fixing bugs, or refactoring.

## Universal Sequence

```text
read current truth
-> identify owner and call chain
-> check existing contract/source
-> design the single path
-> add or update tests/fixtures/gates
-> implement owner layer
-> wire thin adapter/UI/CLI/API
-> verify risk surface
-> update docs and indexes
```

## Current Truth Checklist

- Agent constitution and repo instructions.
- `dev-docs/README.md` or equivalent current-doc index.
- Active plan/contract/design document for the touched area.
- Current source and tests.
- Generated-file source and generator commands.
- Existing validators, repositories, service layer, traits, SPI, registry, manifests, profile gates, design tokens, and framework conventions.
- Current git root and dirty worktree if commit/stage/release is involved.

## Owner-Layer Rules

Use these questions to place code:

- Shared by two or more protocols, SDKs, UI surfaces, tools, or runtimes? Put it in shared core/SPI/trait/schema/service/registry.
- Protocol mapping only? Adapter.
- Request parsing only? Controller/handler.
- Product display only? UI component, consuming typed API/state.
- Vendor or hardware protocol? Driver layer behind stable SPI/trait.
- Generated framework contract? Edit the source schema/API definition and regenerate.

If the next step is "we will extract it later", the current step has not landed the right owner.

## Change Type Gates

### New Capability

Require manifest/schema/risk/permission/profile/test. The capability must enter the registry or equivalent central truth before any adapter exposes it.

### New Domain, Plane, or Module

Require record/schema/write gate/query or recall contract/projection or output/report/inspection/event/fixture/profile participation.

### API or Protocol Change

Require typed request/response contract, structured errors, auth/scope/idempotency/rate/size behavior when relevant, and contract tests. Adapters must consume shared core.

### UI Change

Require product truth from backend or store. Do not let mock, local-only state, or design copy become business truth. Use existing design tokens and component patterns.

### Hardware + Frontend Configuration Change

Use this for camera, microphone, display, serial, USB, GPIO, sensor, model source, or other device/configuration surfaces that have both runtime and UI pieces.

First split ownership explicitly:

- Hardware discovery belongs to the platform, driver, OS probe, or stable SPI/trait layer.
- Capability and constraints belong to schema/profile/report/manifest, not to UI conditionals.
- Persisted configuration belongs to the existing config/store/repository source of truth.
- Runtime apply/hot-reload belongs to lifecycle/runtime services.
- API handlers are adapters over typed contracts.
- UI form state is only a draft/editor over backend truth.
- User-visible status must come from real runtime/discovery/report data.

Audit before design:

- device enumeration source and permission model
- stable device identity (`device_ref`, physical path, serial, role, or project-specific equivalent)
- capability matrix such as resolution, frame rate, format, sample rate, channel, target profile, or feature gate
- persistence and validation path
- hot-plug, missing-device, disabled-device, degraded, and permission-denied behavior
- browser/desktop/OS permission boundary when the UI touches local devices
- old config fields, old APIs, old local cache, or old mock surfaces that must be removed or require user decision

Acceptance must cover the whole chain:

- discovery returns real or structured unavailable data
- invalid config is rejected by the owner layer, not only by UI
- saved config reloads through the runtime path
- UI displays backend truth and degraded reasons
- target profile/build or live-device evidence exists before claiming hardware readiness

### Refactor

Write the problem statement and stop condition. Keep phases small, but each phase must close a real boundary. Do not create empty abstraction layers.

### Bug Fix

Reproduce current behavior from files, tests, logs, browser, or device evidence. Identify the failing layer before changing code. Do not patch symptoms with extra branches, sleeps, retries, or string matching.

For non-trivial bugs, flaky tests, performance regressions, dependency/framework issues, or any bug that is being guessed at, read `debugging-workflow.md` and follow the evidence ladder:

- capture the exact symptom and reproduction command/path
- inspect current logs, call chain, config, generated sources, and runtime state
- audit git history with `git log -- <path>`, `git blame`, `git show`, and bisect/manual narrowing when a regression window matters
- search upstream official docs, source, release notes, GitHub issues, and GitHub PRs when dependency/framework/runtime behavior may be involved
- keep a hypothesis table with evidence for/against and a disproof step
- add a regression gate before claiming fixed

## Implementation Order

Prefer this order where applicable:

1. Shared type/schema/contract.
2. Validation/report/error model.
3. Store/repository/kernel/service.
4. Runtime registry/policy/profile compiler.
5. SDK or internal API.
6. Adapter/controller/handler.
7. UI/CLI/operator surface.
8. Tests and gates, or tests first when the failure is already clear.
9. Documentation.

## Stop And Ask

Stop before coding when:

- The user asks for compatibility that pollutes the new contract.
- There are two plausible product boundaries.
- The current truth conflicts with a historical document or memory.
- The only available fix would hide, drop, or degrade user-visible behavior.
- Verification requires hardware, production data, credentials, or destructive actions not currently available.
- Existing legacy config/API/local-cache behavior must be migrated or deleted and there is no clear current product decision.

## Useful Multi-Agent Splits

When the user allows parallel agents and the task is large enough, split by evidence boundary, not by random files:

- core/runtime truth audit
- UI/API surface audit
- docs/index/acceptance audit
- target-profile or live-device verification

Each agent must be read-only or own a disjoint write set. The main agent still decides the architecture and verifies the final diff.
