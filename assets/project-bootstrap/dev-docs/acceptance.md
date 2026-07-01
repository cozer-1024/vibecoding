# Acceptance

## Gate Matrix

| Surface | Required Evidence | Status |
| --- | --- | --- |
| Product bootstrap | product definition, one recommended mainline, first closed loop, non-goals | pending |
| Framework practice | confirmed stack, official conventions, no private competing architecture | pending |
| Docs | README index, active docs, drift check | pending |
| Core code | format/check/test or equivalent | pending |
| API/protocol | contract tests and structured errors | pending |
| UI | build/test/browser or screenshot verification | pending |
| Hardware/live | target build, logs, user-visible result | pending |
| Release | staged scope, readiness notes | pending |

## Bootstrap Gates

- Product is named and defined:
- User's vague idea is connected into one recommended mainline:
- Potential leverage point and long-term route are recorded without expanding phase one:
- First closed loop is named:
- Non-goals and rejected paths are recorded:
- User-confirmed hard constraints are recorded:
- Agent constitution has been finalized after architecture decision:

## Framework Practice Gate

- Recommended language/runtime is confirmed:
- Recommended framework/library stack is confirmed:
- Official conventions checked:
- Directory/layout follows framework practice:
- State/lifecycle/configuration follows framework practice:
- No private competing architecture introduced:

## Hardware / Frontend Configuration Gates

Use this section only when relevant.

- Discovery evidence:
- Invalid config rejection:
- Persisted config reload:
- Runtime apply/reload evidence:
- UI uses backend truth:
- Degraded/unavailable reason display:
- Live-device evidence or explicit not-live-ready boundary:

## Stop Conditions

- No code completion claim without current verification.
- No release-ready claim without code, integration, user/live, and doc evidence.
- Warning/error in touched gates counts as a defect unless the active doc explicitly classifies it as out of scope.
- No phase completion claim without a written stop condition and evidence that satisfies it.

## Evidence Log

Record commands and results here:

```text
date:
command:
result:
evidence path:
remaining risk:
```

## Drift Checklist

- Product boundary still matches initiation doc.
- Vague ideas were converged into one recommended mainline, not a menu.
- No rejected non-goal re-entered.
- No second source of truth.
- Core semantics do not live in UI/API/CLI.
- Framework code follows the confirmed framework and language practice.
- Verification matches risk.
- Documentation updated in the right place.
- User-rejected concepts are gone from active docs and implementation.

## Drift Lock

- Boundary answer before plan/code:
- Current source truth checked:
- Rejected concepts removed:
- Stop condition satisfied:
- Correctness fields preserved:
- Existing UI style reused, if UI changed:
- Git root/staged/ignored scope checked, if committing:
- Subagent findings verified, if subagents were used:
