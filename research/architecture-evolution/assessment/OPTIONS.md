# Options and architectural challenge

Source `8dbb3d66cb292b937f1c824d45258d7e5b66c632`. This compares decision candidates; it does not adopt new requirements. Findings and their dispositions are authoritative in [FINDINGS](FINDINGS.md).

## Architecture candidates: current answer versus smallest improvement

| Candidate | Strongest current explanation | Smallest useful improvement | Positive / adverse / boundary challenge | Recommendation and evidence that would change it |
|---|---|---|---|---|
| Workflow fault envelopes (AE-003) | Threat record states supported combinations; ASSURE joins every material dependency under current scope; L3 requires actual surviving roots. | Assessment matrix naming a fault scenario, all affected predicates/transitions, surviving enforcers/observers and restricted behavior. | Broker compromised with independent ledger/receiver / same admin controls supposed receiver / A or B supported separately but A+B excluded. | Design a lower-layer view alongside AE-001; defer architecture extension. Reopen if a necessary scenario cannot be expressed or rejected without a new architectural concept. |
| Formal transition/conditional-join model (AE-004) | Current graph deliberately preserves cycles; bootstrap is constrained staging → observation → independent acceptance → bound activation, with protected administrative roots. | Worked bootstrap trace, stable adjunct join IDs and view of activation/nonactivation decisions. | Bounded hostile inspection then exact activation / installer borrows release authority before acceptance / no safe inspection available so activation withheld. | Keep the architecture; defer a normative dependency language until consumer requirements demonstrate benefit beyond documentation. Reopen if the current rules require an unguarded bootstrap step. |
| New AI/orchestration domain or axis (AE-008) | Seven substantive owners plus workflow owner cover components, coordination, recipients, effects and evidence; effective capability is transitive and delayed. | Better cross-domain transition navigation, retaining D3 reserved. | A1 draft behind genuine new grant / automatic privileged CI mislabelled A1 / limited PR A3 without production reach. | Reject taxonomy expansion. Reopen for a concrete unowned security property or inability to represent an important capability distinction. |
| Settlement/uncertainty architectural extension (AE-006) | Aggregate committed-plus-outstanding invariant and EVID unknown-outcome rule retain possible consumption after future fencing. | Explicit settlement decision table; separately governed clause clarification only if needed. | Verified unused outcome / commit then lost receipt and future fence / receiver indefinitely unavailable. | Documentation suffices. Reopen if a full-contract-compliant refund can exceed the limit. |

None supplies an unsafe outcome while all applicable frozen requirements are met. The two executable counterexamples target draft validator acceptance. They make the argument for improving assurance machinery stronger without manufacturing a normative architecture defect.

## Consequences across layers

| Option | Controls / normative schema | Dependencies / profiles | Assessments / evidence | Mappings / compatibility |
|---|---|---|---|---|
| KEEP_CURRENT architecture plus AE-001/002 tool proposals | Exact frozen bytes retained; no new controls. | Existing obligations unchanged. | Reject explicit contradictions and empty parsed joins; valid existing examples should retain outcomes. | References remain stable; disclose tightened validator behavior. |
| Optional fault-scenario representation | No new protection unless a separate proposal explicitly changes supported-compromise obligations. | Associate actual joins with each named scenario; do not conjoin every per-control fault by default. | May need versioned scenario IDs, migration, preserved UNKNOWN and evidence scope. | Describe old instances' unscoped scenarios honestly; do not silently upgrade them. |
| Native reference arrays / typed joins | Format migration even if normative meaning unchanged; old identifiers and serialized evidence cannot be rewritten silently. | Preserve exact prerequisite/supporting kinds and conditions. | Migrate references, generators and proofs with traceable old→new IDs; revalidate. | Update readers/indexes/backlinks, retain historical hash manifests. |
| Authoring templates and compact views | Retain required normative fields and underlying facts. | Reuse decisions only when subject, predicate, scope and assumptions match. | Generated summaries must expose UNKNOWN, contradictions and mandatory failed dependencies. | Human catalog remains normal reading surface; pilot before claiming usability improvements. |
| Settlement explanation | New prose must preserve DELEG and EVID meaning. | Sponsor-wide charge/history survives roots, retries and recovery. | Distinguish receiver commitment from cessation; require corresponding observations. | No compatibility change for conforming deployments; frozen wording edits still need approval. |

An additive field can change which evidence is mandatory or invalidate old positive results. The decision task must explicitly distinguish optional view data from new assessment acceptance conditions. A proposal must never reinterpret missing new fields as an automatically supported property.

## Coverage of the requested architecture questions

| Dimension | Existing answer / concrete challenge | Assessment conclusion |
|---|---|---|
| Scope, losses, accountability | Threat record, ASSURE-P1, profile human decisions; wrong scope with genuine evidence (W3-X18/X20). | Expressed; truth and owner competence remain evidence/judgment (AE-007/009). |
| Domain and cross-domain ownership | Domain definitions and EGRESS D1/D2/D5, DELEG D2/D4, workflow owner joins. | No orphan shown; keep seven domains and reserved D3 (AE-008). |
| Lifecycle and material transitions | Iterative six-stage tags, trust-boundary state machine, walkthrough transitions. | No need for extra stage/axis; bootstrap illustration useful (AE-004). |
| Effective capability | Follow helper, CI, state and genuinely new authorization edges (W3-X04/X05). | A0–A3 already expresses delayed reach; use descriptors (AE-008). |
| Cumulative assurance and trusted base | Same claim at L1–L3, stated common-root combinations; W3 common causes. | Architecture adequate; L3 record consistency and views improve (AE-001/003). |
| Delegation and aggregate authority | DELEG-P1/P2/P3, sponsor-wide bounds, cross-root histories (W3-X12–X15). | No new envelope terminology required; settlement clarity useful (AE-006). |
| Execution, queues and recovery | EEB separates scope graph from externally enforced limits (W3-X04/X05/X17/X22). | Helpers and retained consumers covered; route truth remains external (AE-008/009). |
| Predicate-specific acceptance | ACCEPT-P1/P2/P3 plus VERIFY, W3-X09/X10/X18. | Independent relevant evidence and actual veto already required. |
| Through-use binding | AUTH-P2, CONFIG-P2, ACCEPT-P2/P3, W3-X11/X24. | Mutable artifact/target/policy invalidation covered; no “approved once” exception. |
| Conditional composition/bootstrap | All 135 joins, exact nonactivation proof, independently authorized staging. | Machine IDs and worked trace optional; no DAG conversion (AE-004). |
| Invalidation/revocation/settlement | REVOKE, EVID, VULN, W3-X15/X16/X20/X23/X25. | No missing primitive; distinguish stopping future effects from past consumption (AE-006). |
| Property/profile/deployment separation | Assessment schema and four worked instances. | Earlier proposed split already implemented (AE-007). |
| Practical implementation/assessment | Human catalog, mappings and profile guide; raw-instance volume. | Lower-layer authoring and pilots justified; no measured usability claim (AE-005/009). |

## Separate decisions for the next task

1. **Repository release:** provisionally v0.2/0.2.0 may package the accepted architecture/catalog, Wave 3 and explanatory material with disclosed limitations. This assessment does not choose or bump that version. Historical “v0.1 draft” recommendations do not determine the next repository label.
2. **Architecture:** retain v0.1. No demonstrated defect or extension requiring a successor is supported by this review. Freeze governance permits future successors; it is not the reason for retaining this one.
3. **Normative catalog:** retain v0.1 and all 17 records. No new control, split or semantic correction justified. Any later canonical settlement wording clarification needs explicit human approval and a decision about catalog/architecture version impact.
4. **Normative format:** retain `wave1.5-proposed` and index `wave2-index-1` during this stage. Decide typed-join migration independently if real consumers warrant it.
5. **Assessment and catalog-authoring tools:** correct AE-001 and AE-002 through a later authorized tooling proposal. An AE-001 check over existing fields may need only a validator revision. Scenario-specific fields could require a new assessment-format ID and explicit migration; do not change `wave3-assessment-instance-1` silently.

## Release gates and safe deferral

There is no demonstrated architecture/catalog blocker to a bounded framework draft. There **are** two blockers to advertising the current tools as complete checks for L3 survivor consistency and required nonempty reference joins. Fix them before making those claims, or ship them as draft tools with exact manual-review limitations. Neither outcome grants deployment support.

Typed joins, authoring automation, a fault-envelope view and reader pilots are optional improvements. Deferring them does not waive any current protection. A real deployment missing applicable L1 enforcement, relevant evidence or coherent fault assumptions still must restrict the path or withhold support; a release note or accepted business risk cannot cure that gap.
