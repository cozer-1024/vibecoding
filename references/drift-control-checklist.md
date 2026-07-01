# Drift Control Checklist

Use this before claiming a project, feature, refactor, or bootstrap is complete.

## Drift Questions

Answer each item with evidence or mark it as a blocker/risk.

1. Product boundary: does the result still match the stated product/project boundary?
2. Non-goals: did any rejected or postponed concept sneak back in?
3. Source truth: is there one current truth index?
4. Owner layer: does each new concept have one owner?
5. Adapter thinness: did UI/API/CLI/protocol layers avoid owning core semantics?
6. Contract first: are schema, manifest, DTO, trait, SPI, report, or repository contracts updated where needed?
7. No second truth: are duplicate status maps, config fields, prompt strings, local mocks, or fallback branches removed?
8. No meaningless compatibility: are old paths either removed or explicitly justified by a product decision?
9. Real observation: do metrics/status/health/readiness values come from real sources or structured unavailable reasons?
10. Verification: do gates match the touched risk surface?
11. Documentation: are design truth, user truth, and acceptance truth updated in the right docs?
12. Git hygiene: is the staged scope explicit and free of ignored/unrelated files?
13. User correction: if the user rejected a concept, is it removed everywhere rather than renamed?
14. Exact answer: if the user asked "which layer/plane/boundary?", did the answer lead with that boundary?
15. Option theater: did the work converge on one architecture instead of presenting a menu?
16. Stop condition: does the plan or acceptance doc say when this phase is done?
17. Doc location: did internal continuity stay in `dev-docs/`, and user-facing/deploy/API truth stay in `docs/`?
18. Speed vs correctness: did the change preserve reconciliation, identity, permission, and verification fields?
19. Existing style: did UI work reuse current design language rather than inventing a new one?
20. Debug truth: for bug/performance/review tasks, did the agent inspect logs, timings, framework internals, current code, git history, and upstream evidence where relevant before changing behavior?
21. Hardware/frontend truth: are saved config, discovery candidates, runtime apply, and UI draft state kept separate?
22. Subagent truth: were subagent findings verified against files/commands/diffs before final use?

For strict non-drift work, also read `agent-drift-lock.md`.

## Failure Handling

- If an item fails and affects the current request, fix it before final response.
- If an item is a real risk but outside scope, record it in the active internal doc and say why it is not part of this change.
- Do not hide failed items behind "mostly done" language.
- If the failure came from the agent's own invented process, remove the invented process before continuing.
- If the failure weakens correctness, reconciliation, safety, identity, permissions, or user-visible truth, stop and ask for a product decision instead of optimizing around it.

## Completion Language

Use:

- `代码门禁通过`
- `合同链路通过`
- `UI 验证通过`
- `实机/用户侧待验收`
- `发布级结论不足`

Do not use broad `完成/没问题/ready` language unless all relevant checklist items are satisfied.
