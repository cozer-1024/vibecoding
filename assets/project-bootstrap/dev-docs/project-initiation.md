# Project Initiation

## 1. Product Definition

- Project name:
- What this project is:
- What this project is not:
- Target user/customer/operator:
- One-sentence positioning:
- Current source facts, if any:

## 2. Idea Shaping And Why Build It

- User's raw idea:
- Connected product mainline:
- Potential leverage point / breakout angle:
- Long-term route:
- Why this is the single recommended mainline:
- Rejected equal-choice menus:
- User or operator pain:
- Why existing tools or old product paths are not enough:

## 3. Goals

- First-phase goal:
- Long-term goal:
- What must be true for this project to be real:

## 4. Non-Goals

- Not in first phase:
- Rejected old paths or product remnants:
- Concepts the user explicitly rejected and must be removed everywhere:
- Compatibility decisions that require user confirmation:

## 5. First Closed Loop

Describe the smallest end-to-end workflow that proves the project works:

```text
input / trigger
  -> core processing
  -> user-visible result
  -> persisted or reported evidence
```

## 6. Architecture Principles

- Single core owner:
- Shared contracts:
- Adapter/UI boundaries:
- Platform/profile/resource boundaries:
- Observability truth:
- Technology constraints to carry into architecture:

## 6A. Hardware / Frontend Configuration Boundary

Use this section only when the project touches devices, local runtime, or browser/operator configuration.

- Device discovery source:
- Stable device identity:
- Capability/constraint contract:
- Config validation owner:
- Config persistence owner:
- Runtime apply/reload owner:
- UI draft boundary:
- Real status/degraded reason source:
- Live-device or structured-unavailable evidence:

## 7. Success Standard

- Product bootstrap gates:
- Build/test gates:
- Contract gates:
- UI/API/live gates:
- Documentation gates:

## 8. Stop Condition

- Phase one is complete when:
- Do not claim yet:
- Required evidence before next phase:

## 9. Agent Drift Guards

- Boundary questions must be answered directly before planning.
- Keep one mainline architecture; do not keep a menu of equal options.
- The agent recommends one product mainline and one technology mainline; alternatives are recorded only as rejected paths.
- Internal continuity belongs in `dev-docs`; user-facing/deploy/API truth belongs in `docs`.
- A rejected concept must be removed everywhere, not renamed.
- Speed or simplification must not remove correctness, identity, permission, reconciliation, or verification fields.
- If current evidence is missing, state the missing evidence instead of claiming readiness.
