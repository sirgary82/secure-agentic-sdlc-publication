# Threat model — Architecture v0.1

**Status:** Architecture v0.1 — FROZEN; this is not a deployment assessment. Read with the historical [decision](../research/notes/wave1.5/ARCHITECTURE-DECISION.md), [authority model](../research/notes/wave1.5/A-authority-model.md), [acceptance model](../research/notes/wave1.5/B-acceptance-independence.md) and [execution-path method](../research/notes/wave1.5/C-effective-execution-boundary.md).

## Threat assumptions and assets

Assume prompt/context injection; malicious repository content; malicious dependencies/plugins/skills/MCP/tools/updates; unsafe model behavior; compromised sessions; token theft/confused deputy; sandbox/toolchain bypass; transitive network access; poisoned cache/state; excessive delegation; unsafe chaining of permitted actions; compromised security tooling; and telemetry gaps. The framework does not depend on distinguishing malicious intent from model error.

Assets include source code, proprietary context, secrets/signing material, developer identities, build/release integrity, CI/CD authority, internal/customer data, security architecture, production environments, authoritative policy, independent evidence, finite service capacity and trusted recovery assets.

Trust boundaries include model/provider, agent harness, tool invocation, execution environment, filesystem, network, identity/credential broker, repository, CI/CD, registry/package, artifact/signing, production and human approval. Also assess background discovery, scanners/evaluators and their management interfaces, shared storage/metadata, remote relays, queues, policy loaders and evidence collectors. A named component is not automatically a boundary.

## Required threat record

| Dimension | Required scope |
|---|---|
| Losses and effects | Unauthorized source/policy/production change, disclosure, false acceptance/evidence, resource exhaustion, downtime, irreversible commitments and loss of recovery. Name permitted effects and claim-specific loss bounds. |
| Attacker powers | Distinguish hostile content/contributor, malicious supplier, arbitrary model output, compromised worker/token, deceptive reviewer, administrator and provider compromise. State supported combinations. |
| Trusted base | Name issuer/policy, authentic resource resolution, loader, kernel/hypervisor, broker/gateway, acceptance UI, builder/signer, clock/accounting, receivers, observers and recovery administrators. |
| Routes and state | Read/write/execute/effect interfaces, credentials and sockets, provider/recipient paths, delegates, queues, helpers, caches/memory, metadata and delayed consumers. Include alternate/failure/restore routes. |
| Time and totals | Validity, shared budgets across separate roots, concurrency, retries, uncertain outcomes, leases, revocation and residual in-flight/completed effects. |
| Failure and recovery | Denied new effects, separately authorized ongoing safe operation, fencing, evidence loss, token withdrawal, state quarantine, trusted restoration and exception expiry. |
| Evidence and change | One owner per decision, material predicates, independent observation origins, actual subject/target/use binding, coverage/freshness, gaps and invalidating changes. |

## Assessment scope and enforced limits

The Effective Execution Boundary is everything that must remain constrained for an agent-caused action to remain contained. We abbreviate it EEB.

**Normative definition and scope distinction:** The execution-path assessment scope follows automatic or controllable processes, services, authority and state consumers under existing grants. The effective execution boundary is the composed externally enforced limits across that scope for a named grant, effective configuration, adversary, trusted base and operational lifetime. The graph records scope; actual enforcers constrain effects. Separate compartments with supported handoffs can establish these limits without combining all services into one sandbox.

For each material edge, identify execution/spawning, credentials, egress, persistence, loaded identity, owner, witness and failure behavior. Explicitly include agent → shell → Git/config/hooks → package manager → build → scanner → CI → store → signer → deployment; agent → MCP → internal relay → external service; and repository/state write → later privileged CI. An admitted scanner sample remains hostile to management assets. Join requested/resolved/materialized/loaded state through actual use.

Material admission, loaded-state observation and composition acceptance are separate dependencies. Constrain staging, inspection and installation; gate activation/material changes on D7 acceptance, then preserve actual loaded state against accepted expectations through use. Observation does not grant workflow privilege before acceptance.

Classify each relevant edge as current reachable authority, genuinely new independent authorization, prohibited by an identified enforcer, or unknown/unsupported. Standing automated acceptance stays reachable. A genuinely new grant stops current-grant propagation only under the protected authority/evidence/veto/use-binding conditions in the capability model. Receiving obligations and residual influence remain. Unknown consequential paths restrict capability or withhold dependent claims; an omitted diagram edge proves no absence.

## Composition and acceptance failures

Challenge recipient substitution behind allowed hosts; private-read/public-write combinations across grants; creator-controlled descendant approval; component substitution after admission; scanner privilege bridges; shared caches entering privileged CI; forged executor observations; retry/refund races; separate-root budget exhaustion; delayed tokens/jobs after revocation; and restored stale authority.

Child grants conjunctively attenuate history, recipients, separation and budgets. Independent grants cannot silently combine rights or reset history. Required reservations, idempotency, receiver fencing and uncertain-outcome reconciliation precede claimed resource bounds. Human/business consent requires actual authority and trustworthy presentation; exact subject/target/action/effect binding must survive mutable preconditions, replay, current revocation and custody through use. Each material acceptance predicate needs protected criteria and relevant surviving observations.

## Validation and claim limits

Pair denied adversarial behavior with permitted controls, tampering and boundary-outage cases. Observe actual loaded configuration and independent resource effects; absent executor output alone proves no denial. Missing required protection/evidence blocks the dependent new transition. Revocation, process cessation, queued-work fencing, credential withdrawal and retained-state handling need separate receipts; completed disclosure is irreversible.

[F](../research/notes/wave1.5/F-adversarial-validation.md) contains five manual traces and executed synthetic transition checks, with zero product runtime tests. Those checks assume protected atomic primitives, receiver identity and durable history. Deployed coverage, races, timing, human effectiveness and provider behavior require separate evidence. Record specification gaps, false conformity and residual harm distinctly. Exact provenance/authorization and independent judgment can coexist with harmful semantics; arbitrary-program safety, universal semantic non-disclosure and all-trust-root compromise resistance are excluded claims.
