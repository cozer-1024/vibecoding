# Architecture

## Decision

State the single recommended architecture. Do not keep multiple equal options here.

Rejected alternatives should be recorded only if they prevent future drift.

## Technology Stack Decision

- User constraints confirmed:
- Recommended language/runtime:
- Recommended framework/library stack:
- Deployment/runtime target:
- Why this stack is the single recommended mainline:
- Rejected alternatives and why they are not mainline:

## Framework Best-Practice Contract

- Official framework conventions to follow:
- Language best practices to follow:
- Project directory/layout rule:
- State/lifecycle/configuration rule:
- Testing/build tooling rule:
- Forbidden private rewrites:

## Owner Layers

| Layer | Owns | Must Not Own |
| --- | --- | --- |
| Core domain | shared business semantics, contracts, state transitions | protocol formatting, UI styling |
| Store/repository | persistence and query contracts | product decisions |
| Runtime/service | lifecycle, orchestration, validation, reports | UI-only state |
| Adapter/API/CLI | request/response mapping, auth/scope mapping | core semantics |
| UI | drafts, display, user interaction over backend truth | business truth, hidden mock contracts |

## Call Chain

```text
entry point
  -> adapter/controller
  -> service/runtime
  -> core contract
  -> store/driver/platform
  -> report/event/result
  -> adapter/UI
```

## Contracts

- Request/command:
- Response/report:
- Error model:
- Validation owner:
- Idempotency/scope/auth, if relevant:

## Hardware / Frontend Configuration Contracts

Use this section only when relevant.

- Device discovery contract:
- Stable identity fields:
- Capability report:
- Configuration command:
- Validation and rejection model:
- Apply/reload result:
- Degraded/unavailable reason:
- UI display source:

## Boundaries

- Product boundary:
- Non-goals:
- Platform/profile boundary:
- Security/privacy boundary:
- Resource/backpressure boundary:

## Forbidden Paths

- Do not define core semantics in adapters or UI.
- Do not choose a framework and then create a private competing architecture beside it.
- Do not preserve old paths without a current product decision.
- Do not use mock/local-only data as product truth.
- Do not expose unverified health/readiness as real.
- Do not rename a rejected concept and keep it as an option.
