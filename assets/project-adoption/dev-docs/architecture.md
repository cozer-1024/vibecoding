# Architecture Boundary

## Decision

- The single recommended architecture is:
- Why this matches current repo truth:
- Why inherited or stale paths are not current authority:

## Owner Layers

- Core/domain owner:
- Contract/schema owner:
- Persistence/config owner:
- Runtime/apply owner:
- Adapter/API owner:
- UI/CLI/operator owner:
- Evidence/observability owner:

## Forbidden Paths

- Do not put shared semantics in UI/controller/prompt/temp scripts.
- Do not preserve rejected legacy product semantics under softer names.
- Do not treat archive docs as current truth unless the active index points back to them.
- Do not add compatibility branches without a current migration decision.

## Dependency Direction

```text
core contract
  -> owner service/runtime
  -> adapter/API/CLI/UI
  -> docs/acceptance evidence
```

## Current Contracts

- Request/command:
- Response/report:
- Error model:
- Validation owner:
- Generated source, if any:

## Stop Condition

- This architecture boundary is accepted when:
