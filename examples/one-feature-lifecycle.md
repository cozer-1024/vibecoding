# One Feature Lifecycle Example

Use this as a compact walkthrough for a feature that touches hardware discovery, backend config truth, UI, docs, and verification.

## User Request

Add a camera selector in the configuration UI so a user can pick a saved camera and see current device availability.

## 1. Current-Truth Audit

- Read root `AGENTS.md`.
- Read `dev-docs/README.md` to identify active design and acceptance docs.
- Inspect backend discovery endpoint, config store, runtime apply path, and UI selector components.
- Check current tests/scripts and `git status --short`.

Audit finding:

- Device discovery is backend/platform-owned.
- Saved config is store-owned.
- UI form state is only a draft over backend truth.
- No UI component may decide that a saved device is invalid before a real discovery scan.

## 2. Owner Decision

Single owner path:

```text
platform discovery
  -> capability report
  -> config validation/store
  -> runtime apply/readback
  -> typed API
  -> UI draft field
```

Forbidden owners:

- UI local option list
- old config cache
- route handler string checks
- mock device list

## 3. Contract And Stop Condition

Contract fields:

- stable `device_ref`
- optional physical identity
- capability summary
- saved value
- discovery candidate list
- degraded/unavailable reason
- validation error key

Stop condition:

- The feature is complete when saved config remains visible, live discovery refreshes on field focus/open, invalid saves are rejected by backend validation, UI shows backend degraded reasons, docs/index are updated, and all relevant gates pass.

## 4. Implementation Order

1. Add or update backend discovery/config contract.
2. Add validation and structured unavailable reasons.
3. Update store/runtime apply/readback if needed.
4. Wire API adapter over the shared contract.
5. Reuse the existing UI selector shell; do not invent a new design style.
6. Update active `dev-docs` design/acceptance notes and README index.

## 5. Verification

Run the smallest gates that cover touched risk:

```text
backend contract/config test
frontend lint/build/test
targeted browser check only if UI behavior changed and a browser target is available
git diff --check
git -C dev-docs diff --check when dev-docs is a nested repo
scripts/check_project_guardrails.py <project-root>
```

Final status must split:

- code gate
- contract chain
- UI verification
- live-device/user acceptance
- docs/git boundary

Do not claim live readiness without real device evidence or a structured not-live-ready boundary.
