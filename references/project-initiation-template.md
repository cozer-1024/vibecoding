# Project Initiation Template

Use this when starting a new project, extracting a subsystem into a standalone project, resetting product direction, or building a from-zero-to-one architecture.

## Required Shape

```md
# <Project> Project Initiation

## 1. Product Definition

- What the project is.
- What the project is not.
- Target user, customer, or operator.
- One-sentence product or infrastructure identity.
- Current source facts and source projects, if any.
- Why source evidence does not define the new architecture ceiling.

## 2. Idea Shaping And Why Build It

- User's raw idea.
- Connected product mainline.
- Potential leverage point or breakout angle.
- Long-term route.
- Why this is the single recommended mainline.
- Rejected equal-choice menus.
- Current pain.
- Target users, host projects, deployment targets, or business operators.
- Why existing tools, old product paths, or simple wrappers are insufficient.
- The moat: what the system must do better than a demo or script.

## 3. Goals

- First-phase goal.
- Long-term goal.
- What must be true for the project to be considered real.

## 4. Non-Goals

- What is explicitly out of first phase.
- What legacy surface will not be preserved.
- What old concept must not re-enter under a new name.
- Which compatibility requests need user/product decision.

## 5. Architecture Principles

- Single core owner.
- Shared contracts, SPI, trait, schema, manifest, profile, or registry.
- Adapter/UI/protocol boundaries.
- Platform/profile/resource/security boundaries.
- Observability and report truth.
- Technology constraints to carry into the architecture decision.

## 6. First Build Scope

- Minimal closed product or infrastructure loop.
- Modules that must exist.
- One or two sample abilities that prove the architecture.
- Removal gates for old surfaces when this is a reset.

## 7. Acceptance

- Build/test/lint gates.
- Contract or fixture tests.
- Profile or target-device gates.
- UI/browser/live checks where relevant.
- Documentation write-back requirements.

## 8. Stop Condition

- What makes phase one complete.
- What must not be claimed yet.
- What evidence is required before the next phase.
```

## Decision Rules

- Define the product boundary before implementation details.
- Use a single mainline architecture, not a menu of equal options.
- For vague or non-developer ideas, the agent must connect the idea into one recommended product mainline instead of asking the user to choose from equal options.
- Record potential leverage points and a long-term route, but do not let them expand the first closed loop.
- Make source projects evidence sources, not privileged hosts, unless the product explicitly says otherwise.
- If the project is a reset, list removed surfaces and add gates so they cannot silently return.
- A first version must prove the real loop, not only a mock UI, a route, or a local script.

## Good Initiation Questions

- If this project is removed from the source product context, does it still make sense?
- Which contract would a second host consume?
- Which old terms or paths would pollute the new boundary?
- What is the smallest loop that proves the project is real?
- What evidence would show this is not only a demo?
