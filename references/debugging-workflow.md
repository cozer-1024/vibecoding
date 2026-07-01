# Debugging Workflow

Use this for bugs, flaky tests, performance regressions, dependency/framework issues, production/live behavior, or any problem that has already resisted a simple fix.

## Core Rule

No guess-driven debugging. Do not state a root cause, choose a fix, upgrade dependencies, rewrite architecture, add retries/sleeps/caches, or change compatibility behavior until the evidence path is recorded.

If evidence is missing, say which evidence is missing and run the next cheapest command that can prove or disprove the hypothesis. If that evidence requires credentials, hardware, production data, destructive actions, or network access, stop and ask.

## Debug Sequence

```text
symptom capture
  -> reproduction contract
  -> current evidence collection
  -> git introduction audit
  -> upstream / external knowledge check when relevant
  -> hypothesis table and eliminated causes
  -> failing layer decision
  -> minimal owner-layer fix
  -> regression gate
  -> evidence log and residual risk
```

## Evidence Ladder

Use the cheapest reliable evidence first, but do not skip a needed rung.

1. Current repo truth: code path, tests, configs, generated sources, docs index, runtime logs, browser console/network, device logs, database state, queue/state machine, and current git status.
2. Reproduction truth: exact command, input, fixture, request, browser steps, live-device steps, seed, timing, environment, and expected vs actual result.
3. Git introduction truth: `git log -- <path>`, `git blame`, `git show`, relevant branch/tag comparison, and `git bisect` or manual narrowing when the regression window matters.
4. Upstream truth: official docs, release notes, changelog, framework source, GitHub issues, GitHub PRs, and discussions when the issue may come from a dependency, runtime, browser, OS, device, protocol, or recently changed external behavior.
5. Live/production truth: only with user-approved access. Use logs, traces, packet captures, metrics, or user-visible evidence from the affected path.

Internet/GitHub search is required when current repo evidence points at framework/library/runtime behavior, when the error message is dependency-specific, when behavior may have changed by version, or when a local explanation would be speculative. Use primary sources first: official docs, source, release notes, changelogs, issues, and PRs. If network is unavailable, record that the upstream check is missing and do not present upstream assumptions as facts.

## Hypothesis Discipline

Maintain a small hypothesis table in the working notes or active `dev-docs` audit when the bug is non-trivial:

| Hypothesis | Evidence for | Evidence against | Next disproof step | Status |
| --- | --- | --- | --- | --- |

Rules:

- A hypothesis is not a root cause until it explains the symptom, the failing layer, and the observed evidence.
- Every non-trivial hypothesis needs a disproof step.
- Do not keep many vague hypotheses alive. Narrow to the most likely owner layer, then prove or block.
- If two product boundaries or compatibility meanings remain plausible, stop and ask the user instead of patching both.

## Git History Audit

Run a history audit when the bug is a regression, the user asks why it happened, the failure appeared after recent work, or the affected file has active churn.

Minimum audit:

- Identify the touched files and current branch.
- Inspect recent commits touching those files.
- Use blame on the failing line or contract.
- Compare old/new behavior when there is a likely introducing commit.
- Record whether the bug was introduced by a code change, dependency/config change, data/schema change, environment change, or unknown source.

Do not blame a commit or person unless the diff proves the behavioral change. Say "likely introduced by" only when the evidence is incomplete but directional.

## Fix Rules

- Fix the owner layer, not only the visible failing call site.
- Add or update the smallest regression test, fixture, contract test, browser check, log assertion, or live checklist that would have caught the bug.
- If the correct fix is a dependency pin/upgrade, cite the upstream issue/release note/source behavior and record migration risk.
- Do not add retries, sleeps, prewarming, caches, broader compatibility, or fallback branches unless evidence proves the failure mode requires that mechanism.
- Do not hide, drop, or degrade user-visible behavior to make the error disappear.

## Completion Evidence

Before claiming a bug is fixed, record:

- original symptom and reproduction
- root cause or current failing layer
- files and owner layer changed
- regression gate added or updated
- original failing command/path now passing
- relevant broader gates
- upstream/GitHub/docs checks performed or explicitly missing
- git-introduction finding if relevant
- remaining risk and rollback/monitoring note when live behavior is involved
