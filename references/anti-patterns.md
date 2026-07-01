# Anti-Patterns

These are repeatedly rejected across the user's projects. Treat them as design failures, not style preferences.

## Patchwork Development

Symptoms:

- Scattered `if` branches, flags, sleeps, permits, string checks, compatibility shims, temporary schema, prompt patches.
- Fixing one call site while the owner layer remains wrong.
- "Next pass will extract it."

Correct response:

- Re-open the owner boundary.
- Move shared semantics to the single source.
- Add a gate that would catch the old failure.

## Meaningless Compatibility

Symptoms:

- Keeping old fields, old routes, old config sections, old product terms, old mock contracts, or old hardware surfaces without real migration value.
- Preserving both new and wrong old paths because it feels safer.

Correct response:

- Remove rejected surfaces cleanly.
- If compatibility might be a product requirement, ask the user for the tradeoff before coding.

## Second Source Of Truth

Symptoms:

- UI mock drives real business behavior.
- Adapter defines core semantics.
- Controller repeats validation owned by schema/validator.
- Global config and scoped config both decide the same fact.
- Status strings, scoring maps, profile visibility, resource metrics, or error categories are copied in multiple places.

Correct response:

- Name the authority.
- Delete or redirect duplicate logic.
- Add drift checks or contract tests when possible.

## Layer Violation

Symptoms:

- Business layer imports platform or vendor SDK internals.
- Controller writes SQL or business rules.
- Adapter owns registry, policy, executor, routing, or memory semantics.
- HTTP loopback replaces in-process SDK integration.

Correct response:

- Restore dependency direction.
- Put vendor/protocol detail behind SPI/trait.
- Keep adapter thin.

## Fake Verification

Symptoms:

- Old logs, memories, README claims, stale build artifacts, or previous outputs are used as current proof.
- "Tests pass" is used to claim hardware or user acceptance.
- Message counters are treated as UX success.
- Command failure is hidden as environment noise without evidence.

Correct response:

- State exactly what was verified and what was not.
- Separate code gate, integration chain, live-device/user result, and residual risk.

## Guess-Driven Debugging

Symptoms:

- A root cause is stated before reproduction, logs, call chain, or failing-layer evidence exists.
- A regression is fixed without checking recent commits, blame, or the introducing diff.
- A dependency/framework/runtime explanation is guessed without checking official docs, source, release notes, GitHub issues, or PRs.
- The agent jumps to upgrade, rewrite, prewarm, retry, cache, sleep, or compatibility branches because they sound plausible.

Correct response:

- Reproduce the symptom or state the missing reproduction evidence.
- Build a small hypothesis table with evidence for/against and a disproof step.
- Audit git history when the introduction window matters.
- Search upstream primary sources when external behavior may be involved.
- Fix the proven owner layer and add a regression gate.

## Fake Observability

Symptoms:

- Fixed heap/CPU/temperature/health values.
- Placeholder ready states.
- Finite-window snapshots described as global totals.
- UI displays media/WebRTC/AI sync state without backend events.

Correct response:

- Use real source data.
- Return `N/A`, empty set, degraded, or structured unavailable reason when data is absent.

## Documentation Drift

Symptoms:

- Code changes without docs.
- Active README still points to obsolete plans.
- Archive docs treated as current truth.
- Internal agent constitution, release gates, or audit notes leak into external user docs.

Correct response:

- Update active docs and indexes.
- Archive or mark absorbed plans.
- Keep `dev-docs` internal and `docs` external.

## Generated-File Edits

Symptoms:

- Hand-editing generated DAO/entity/controller aggregate files.
- Running the wrong generator.
- Not checking generated output after generation.

Correct response:

- Edit source schema/API/design file.
- Run the project-approved generator.
- Read generated diffs.

## Over-Engineering And Fake Abstraction

Symptoms:

- Interfaces, traits, wrappers, future flags, or generic helpers without current consumers.
- Repeated nil/default/fallback checks where framework or schema already guarantees the condition.
- Hard-coded keyword/cue lists become semantic authority.

Correct response:

- Keep the design as small as the current real complexity permits.
- Add abstraction only at a proven boundary.
