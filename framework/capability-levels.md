# Agent capability — Architecture v0.1

**Status:** Architecture v0.1 — FROZEN. Historical [A](../research/notes/wave1.5/A-authority-model.md), [C](../research/notes/wave1.5/C-effective-execution-boundary.md) and the [decision](../research/notes/wave1.5/ARCHITECTURE-DECISION.md) provide the approved origin and limits.

## Labels summarize effective interfaces and reach

| Level | Meaning |
|---|---|
| A0 Assist | Permitted observation/retrieval and content recommendations through bounded interfaces, without direct authoritative modification, caller-selected executable behavior or selected consequential effects. |
| A1 Modify | Creates or changes non-authoritative draft artifacts; any later authoritative use needs separately assessed acceptance. |
| A2 Execute | Controls executable behavior through commands, code, tools or test workloads, within granted targets and budgets. |
| A3 Act | Can cause consequential effects such as PR creation, selected publication/communication, merge, signing, deployment, policy/identity change or financial/resource commitments. |

Classify the maximum **effective reachable capability under existing authority**, with a descriptor of actual allowed operations. A maximum label never grants all lower-category operations, implies production access, or measures risk. Sensitive A0 observation may require stronger protection than a fixed public A3 operation.

The descriptor names read/write/execute/effect targets; data classes, providers and actual recipients; credentials and brokered authority; grants and delegates; persistent state and consumers; duration, aggregate budgets and acceptance transitions; effective configuration and unknown paths.

## Classification examples

Bounded retrieval and predeclared model-provider exposure can be A0: ordinary trusted service computation and transmission alone do not confer caller-selected execution. This is not a confidentiality exemption. Local draft edits are A1 only while no automatic privileged consumer expands reach. Executable test jobs are A2; incidental compute spend within their predeclared execution contract remains budgeted A2. Selecting a new purchase or financial/resource commitment is A3.

Opening a scoped PR and running isolated CI is **A3 repository action plus A2 CI**. It has no production authority where production requires genuinely new separate authorization. Conversely, writing a workflow or cache automatically consumed with greater authority carries its reachable A2/A3 effects even if the writer's direct interface appears A1. A read adapter that loads caller-controlled executable helpers is not effectively A0.

## Follow indirect and delayed effects

Follow automatic or caller-controllable paths through helpers, brokers, credentials, services, queues, delegates, artifacts, state and future consumers. A standing automated gate bounds already reachable authority; its accepted consequential operations remain A3.

Stop current-grant propagation only when separately held authority introduces a genuinely new grant unavailable through existing rights. The initiating actor cannot bypass, impersonate or rewrite the gate, or satisfy material predicates solely through its unsupported claims. Protected criteria, authoritative subject/target/action facts, independently protected required evidence, genuine veto, use binding and alternate-route coverage are necessary. A human click or second model alone is insufficient.

Receiving-system data, consumer, isolation and acceptance duties remain in the assessment. Persuasion and mistaken acceptance remain residual risks. The new grant defines subsequent reach without retroactively enlarging its predecessor. Unknown consequential edges prevent an absent-capability claim until restricted, removed or resolved.

## Authority semantics beneath the descriptor

Use bounded authority grants and a typed authority graph distinguishing derivation, invocation, trigger, data/state and independent-authorization edges.

Child grants conjoin ancestor restrictions, including trace/history, recipient, separation, validity and aggregate-budget conditions. Independent grants remain separate; explicit combination authority is required to combine rights for an otherwise unauthorized operation. New sessions, reparenting and restore cannot reset history or charges. Shared loss-relevant budgets apply across separate roots as well as descendants; uncertain effects retain reservations until fenced or reconciled.

Revocation withdraws future authority, while termination stops execution. Tokens, queues, leases, retained state and completed effects require separate handling and evidence. These distinctions cannot be replaced by the A0–A3 label.
