# Non-Developer Intake

Use this when the user has an idea but may not know product, frontend, backend, infrastructure, hardware, or testing terms.

## Goal

Convert plain-language intent into project truth without making the user design the system. This is not a product-management questionnaire. The agent owns engineering translation after reading local truth; the user should only be asked for product boundary, risk, and value decisions that cannot be inferred.

If the user cannot answer an engineering question, choose the simplest architecture that fits the stated product and record the assumption. Do not turn uncertainty into a menu of framework, database, deployment, or abstraction options.

## Intake Sequence

1. Restate the intended outcome in simple product language.
2. Identify the real user, operator, device, or environment.
3. Name the first end-to-end workflow that proves the product is real.
4. Name what is explicitly not part of the first version.
5. Identify data, device, account, money, safety, privacy, hardware, or live-operation risks.
6. Convert the workflow into product boundary, owner layers, and acceptance criteria.
7. Create or update project truth docs before implementation.

## Questions To Ask

Ask at most one or two at a time. Prefer concrete choices.

- Who will use this first?
- What is the one action they must finish end to end?
- What would make them say the first version works?
- What should the system refuse to do?
- Does it touch payments, credentials, personal data, hardware, legal, medical, or production operations?
- Is this a new project, a reset of an old project, or a feature inside an existing product?

If the user asks a boundary question, do not answer with a general plan. Answer the boundary first, then say whether code or docs need to change.

## What Not To Ask

Do not ask a non-developer to choose:

- database engine
- framework
- API shape
- state management library
- directory layout
- deployment topology
- testing strategy

The agent owns those engineering choices after reading project truth and local constraints.

## Required Output

Before coding, produce a concise "project truth draft" with:

- product boundary
- non-goals
- first closed loop
- user-visible acceptance criteria
- architecture owner map
- verification plan
- open product decisions

If the project is empty, materialize the bootstrap docs from `assets/project-bootstrap/`.

## Example Mapping

For "I want a hardware + frontend configuration tool":

- Product boundary: configure known local devices through a UI backed by real runtime/device truth.
- First closed loop: discover device -> edit draft config -> validate through backend owner -> persist -> apply/reload -> UI shows real status or structured unavailable reason.
- Core owner: device discovery/config/runtime service, not the UI form.
- Contracts: device identity, capability report, config command, validation error, apply result, degraded/unavailable reason.
- Non-goals until explicitly chosen: fake device mocks as product truth, hidden browser-only config, legacy field preservation, unverified live readiness.
- Required evidence: backend discovery/validation test, UI build/browser check when UI changes, target-device or structured unavailable evidence before hardware-readiness claims.

## Drift Rules

- Do not keep rejected concepts as "later", "optional", or renamed variants unless the user explicitly says to preserve them.
- Do not present a broad prioritization matrix when the user asked for the one architecture to build.
- Do not bury the stop condition. State what evidence ends the current phase.
