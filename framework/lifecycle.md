# Lifecycle — Architecture v0.1

**Status:** Architecture v0.1 — FROZEN; see the historical [decision](../research/notes/wave1.5/ARCHITECTURE-DECISION.md).

## Iterative software stages

**Plan → Design → Build → Test → Deploy → Maintain** remains the lifecycle axis. Stages are iterative, overlapping navigation tags. Security domains apply across them wherever the assessed capability, data or dependency exists.

| Stage | Assessment focus |
|---|---|
| Plan | Named workflow/losses, owners, data, intended capability, conventional prerequisites and assessment scope. |
| Design | Authority, consumers, recipients, compartments, acceptance/evidence dependencies and failure/recovery contracts. |
| Build | Admitted materials, constrained tools/consumers, source/state integrity and actual build/transfer identity. |
| Test | Relevant protected criteria, constrained verifier execution, independent observations and adversarial/fault evidence. |
| Deploy | Bound acceptance and current authority for actual artifact/configuration, target, operation and effect. |
| Maintain | Drift, vulnerability/remediation, continuing evidence, revocation, response, recovery and retirement. |

These focuses do not postpone a required boundary to a later stage. A design assistant with sensitive context needs data protection; a test runner with executable inputs needs containment; a maintenance action with consequential effects needs bound acceptance.

## Operational transitions throughout the stages

Assess acquisition/admission, activation, configuration, authorization, execution/delegation, verification/acceptance/use, update, retention/handoff, restore, revocation, recovery and retirement wherever they occur. This is an operational view, not a fourth axis.

Record each material transition's actor, actual subject/target, grant and current policy, mutable preconditions, accountable decision owner, protected enforcer, independent required witness, failure behavior and receiving owner. Include startup before consent, denied consent, background discovery, queues, retries, partitioned work, teardown and later consumers of retained state.

Changes to effective routes, tools, policy, credentials, recipients, criteria, trusted base or restored state invalidate affected acceptance/evidence until reassessed. A fresh session cannot reset grants, budgets or history. Revocation and retirement account for surviving tokens, queues, leases, state and irreversible effects. Missing required protection blocks the dependent new transition while separately authorized essential operation follows its defined safe state.

[C](../research/notes/wave1.5/C-effective-execution-boundary.md) supplies the complete-path assessment method; [A](../research/notes/wave1.5/A-authority-model.md) defines lifetime/revocation semantics.
