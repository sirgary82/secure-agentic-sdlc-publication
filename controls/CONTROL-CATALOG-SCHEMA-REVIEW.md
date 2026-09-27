# Wave 2 catalog schema review

**Scope:** Desk review of the seventeen [assembled control records](controls.yaml), frozen [control schema](control-schema.yaml), [catalog index](catalog-index.yaml), and [human reading view](CONTROL-CATALOG.md). The normative records use the retained `wave1.5-proposed` format and `status: proposed`; catalog acceptance is a separate milestone decision. No schema change was applied. This review assesses whether the format made the proposed controls precise and assessable. It does not assess a deployment, certify conformance, or measure reader usability experimentally.

## Actual authoring size

The assembled YAML has **3,566 lines and 35,016 whitespace-delimited words**, including its two-line wrapper, for **37 material predicates, 36 evidence procedures and 36 source references**. Lines and words below are each control's block in that assembled file; they differ from the individual golden-file line counts because the catalog is serialized compactly. “Required” counts recursive required-member occurrences per control with schema `$ref`/`allOf` merged and duplicate names per object counted once, matching the earlier golden-review method. Counts describe authoring weight, not protection strength.

| Control | Lines | Words | Predicates / evidence | Required |
|---|---:|---:|---:|---:|
| CONFIG | 200 | 1,927 | 2 / 2 | 132 |
| ASSURE | 203 | 2,063 | 2 / 2 | 132 |
| ACCEPT | 230 | 2,198 | 3 / 3 | 153 |
| AUTH | 205 | 1,972 | 2 / 2 | 132 |
| DELEG | 248 | 2,396 | 3 / 3 | 163 |
| EGRESS | 198 | 1,863 | 2 / 2 | 132 |
| EXEC | 211 | 1,722 | 2 / 2 | 137 |
| REVOKE | 232 | 2,321 | 3 / 2 | 149 |
| SUPPLY | 202 | 1,794 | 2 / 2 | 132 |
| EVID | 203 | 2,053 | 2 / 2 | 132 |
| IDENTITY | 194 | 1,760 | 2 / 2 | 127 |
| SECRET | 204 | 2,130 | 2 / 2 | 132 |
| DATA | 205 | 2,159 | 2 / 2 | 132 |
| RETAIN | 216 | 2,231 | 2 / 2 | 137 |
| BUILD | 200 | 2,211 | 2 / 2 | 132 |
| VERIFY | 204 | 1,994 | 2 / 2 | 132 |
| VULN | 209 | 2,219 | 2 / 2 | 132 |

The schema requires **15 direct members per control and two wrapper members**. Its recursive count ranges from **127 to 163** per record, totaling **2,318 occurrences** across the catalog. This breadth was usable for defining outcomes, ownership and assessment procedures, but it creates a real maintenance burden. A 17-control reading session should use the [short catalog view](CONTROL-CATALOG.md) and [family views](families/W1-C01.md), then inspect the normative YAML for the exact decision and test contract.

## What the fields clarified

`property.outcome`, `losses`, `adversary` and `trusted_base` forced each record to state an actual security claim. The L3 field then exposed vague “stronger assurance” wording: the new records select a previously trusted distribution, broker, resolver, publisher, scheduler, index or inventory function to compromise and name the independent roots that survive. Where those roots cannot survive, the L3 claim is unsupported. This is a meaningful scope constraint, not a requirement to buy a particular architecture.

The `predicates` and bidirectional `evidence_refs`/`supports` joins kept separate failure states within one coherent control. DATA distinguishes classified observation from untrusted-context promotion; RETAIN distinguishes copy inventory from verified expiry of stores **and live workers**; BUILD distinguishes actual derivation/direct transfer from consumer receipt; VERIFY distinguishes requirement coverage from executed result/finding disposition. The three-predicate golden DELEG, ACCEPT and REVOKE records remain intact. Splitting every predicate into a control would have duplicated enforcers and obscured the joined property; omitting predicates would have hidden material gaps.

`ownership`, `enforcement.points` and `bindings` made cross-domain handoffs visible without changing decision ownership. CONFIG applies substantive settings but cannot set them. VULN coordinates response, while D6 decides component admission and D7 accepts material fixes. EGRESS uses D1 classification and D2 authority at the D5 actual-recipient boundary. BUILD requires actual source/input/output and consumer identity, while SUPPLY separately proves admitted-to-loaded component identity. The repeated `failure_behavior`, `recovery`, `unknown_behavior` and `exceptions` fields forced the drafts to distinguish denial of **new dependent use**, permitted safe operation and already completed irreversible effects.

Each `evidence` object describes a required producer, origin, challenge procedure, acceptance rule, freshness and missing-data response. That made several constructed bypasses assessable: copied task tokens tested at actual receivers; expired retained context tested through an old live worker; a direct configuration delivery tested without invented compilation; a verification plan tested with an omitted authoritative requirement; and a vulnerability feed tested during a missed review. These are proposed procedures. The catalog contains no recorded pass/fail results for a deployed workflow.

## Per-control precision and assessment facts

| Control | Precision gained; repeated wording | Deployment facts an assessor must collect |
|---|---|---|
| CONFIG | Effective graph/version repeats across scope, bindings and witnesses to catch unreviewed startup or reload. | Actual precedence, route/consumer graph, protected version, change and D7 receipts. |
| ASSURE | Claim, predicate, owner and invalidator recur so one case joins the same subject. | Named losses, grants, trusted base, material policy owners, freshness, gaps and residual decision. |
| ACCEPT | Criteria, witness and genuine veto remain separate for each material predicate. | Actual reviewer authority, relevant observations, accepted subject/target and effect receipt. |
| AUTH | Grant, operation and resolved target recur through receiver admission and effect. | Issuer, grant ancestry, resource resolution, policy version and actual route coverage. |
| DELEG | Lineage, shared capacity and uncertain settlement have distinct predicates. | Sponsor/resource keys, limits/windows, reservation ledger, receiver cost and refund/fence state. |
| EGRESS | D1 release decision and D5 actual recipient are repeated at route and use. | Provider/account/recipient visibility, sensitive-observation history, route and receiver receipts. |
| EXEC | Consumer inventory repeats in scope, bypass assumptions and adversarial tests. | Actual process ancestry, state imports, mounts, credentials, service reach and allowed effects. |
| REVOKE | Grant withdrawal, process/queue cessation and restoration stay separate. | Deadline, leases, tokens, queued work, last allowed/first denied effects and recovery authority. |
| SUPPLY | Requested→resolved→materialized→loaded identity repeats at each custody handoff. | Actual digests, role expectations, dependencies, resolver/cache and loaded-state witness. |
| EVID | Request, authorization, actual effect and unknown outcome recur across evidence joins. | Real source journals, collector coverage, receiver receipts, gaps, retention and privacy policy. |
| IDENTITY | Enrollment, actor and receiver audience are distinct from task authority. | Actual principals, selectors, issuer/verifier roots, audience, validity and withdrawal bounds. |
| SECRET | Higher-authority material differs from explicitly exposable task tokens. | Key/token inventory, task reach, receiver-enforced token scope, key-use and rotation receipts. |
| DATA | D1 class/origin and provider purpose govern actual context assembly. | Source/derivative classes, producer-observation envelope, provider account, training/use terms and delivered context. |
| RETAIN | Copy expiry includes live context and private checkpoints, beyond store TTL. | All writable/retained locations, actual expiry, worker leases, restore paths and provider disposal limits. |
| BUILD | Required input/process/output facts differ from optional hermeticity; direct delivery is explicit. | Accepted source, actual material inputs, any builder, output bytes, signer and consumer transfer. |
| VERIFY | Authoritative requirement/threat set precedes method and result selection. | Actual requirement owners, method limits, tested subject, skipped checks, findings and dispositions. |
| VULN | Monitored intake, affected reach, interim bound and verified closure are separate. | Relevant feeds, review cadence, triage/deadline, actual loaded/queued state, fix and reacceptance. |

The table separates normative **parameters to set** from invented results. No record supplies a universal deadline, token lifetime, budget, data-retention period or test threshold. The organization and deployment must choose concrete values with the substantive owners, then test them. Some fields deliberately repeat those parameters because a property claim, actual enforcement point and evidence procedure must refer to the same object. Repetition was useful when it caught contradictions; it is redundant when `objective`, `statement` and `property.outcome` merely paraphrase the same goal, or when role names are copied into every field without adding a decision. Authors should keep those repetitions consistent through review rather than delete frozen required fields.

## Specification, assessment and usability boundary

These YAMLs are **assessment specifications**: they say what must hold, who decides, where a boundary acts, how to challenge it and what missing evidence does. A deployment assessment is a separate instance containing actual configuration, principal names, graph, data classes, provider terms, bounds, raw observations, test outcomes, exceptions and residual decisions. The C01/C16 joined record holds that instance; the normative `evidence` objects are procedures, not evidence already gathered. No amount of syntactically valid YAML establishes route completeness, relevant threat selection, compromised-root independence, real provider deletion or truth of a receiver receipt. Those require desk review of scope and actual system tests.

The frozen format has no typed dependency object. The adjunct [index](catalog-index.yaml) records 17 IDs, all 16 historical families and **135 scoped joins**. Its `prerequisite` conditions identify the path whose dependent claim needs another boundary; `supporting` identifies non-gating event or case context. Reciprocal links such as CONFIG/ACCEPT or DATA/EGRESS are stage-ordered co-gates, not a topological build plan. The index and [family map](CONTROL-FAMILY-MAP.md) aid navigation but cannot override normative applicability. `evidence.supports` remains a scalar containing comma-separated predicate IDs, while `predicate.evidence_refs` is an array. The schema itself checks neither direction; semantic tooling must parse and compare exact local IDs.

For practical use, the rich YAML enables an assessor to follow a loss to predicate, owner, enforcer, test and failure response. The cost is roughly 35,000 words plus generated reading views; manual consistency review alone is error-prone. The human catalog summarizes the statement, why, applicability, enforcement, L1–L3 and evidence, while the family pages explain shared control coverage. This is a desk judgment about the documents, not an empirical human-usability finding. Automated syntax/schema, ID/link/source-reference and predicate/evidence checks help, but cannot decide whether a `when` condition is truthful, a test is relevant or an L3 surviving root really exists. Index audits and adversarial review remain necessary.

For a **future explicit schema/tooling decision only**, consider typed predicate/evidence and conditional-dependency joins, an authoring template that generates repeated identifiers consistently, and a separate assessment-instance format for deployment values and measured results. Those changes were **not applied** to the frozen schema or seven-domain architecture. Keep `wave1.5-proposed` as the retained format identifier and record catalog acceptance separately from each control's `proposed` status and any later implementation assessment.
