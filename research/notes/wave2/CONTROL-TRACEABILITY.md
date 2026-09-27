# Wave 2 control traceability

This is a derived navigation and lineage report. The original Wave 1 synthesis mappings remain authoritative for historical proposal-to-family lineage; `controls/controls.yaml` is the normative Wave 2 record set, and `controls/catalog-index.yaml` supplies the accepted family associations. A family association does not imply that every historical proposal was adopted as a separate requirement. The Wave 2 records consolidate, refine, or reject proposal-level wording as recorded in the [derivation log](CONTROL-DERIVATION-LOG.md) and decision.

See the frozen [Wave 1 proposal traceability table](../wave1/SYNTHESIS.md#traceability-and-rejected-interpretations), [seven invariants and F2 cases](../wave1/SYNTHESIS.md#reconciliation-invariants-and-f2-coverage), and [former D3 owner assignments](../wave1/SYNTHESIS.md#redistribute-every-d3-responsibility-without-losing-accountability).

## All 16 families and accepted records

Primary/additional roles below are copied from the accepted catalog index. A record can appear in multiple families; do not sum these rows to infer a control count.

| Family | Primary records | Additional records |
|---|---|---|
| W1-C01 | `SASDLC-CONFIG-001` | — |
| W1-C02 | `SASDLC-IDENTITY-001`, `SASDLC-SECRET-001` | — |
| W1-C03 | `SASDLC-AUTH-001` | — |
| W1-C04 | `SASDLC-DELEG-001` | — |
| W1-C05 | — | `SASDLC-ACCEPT-001`, `SASDLC-BUILD-001`, `SASDLC-VERIFY-001` |
| W1-C06 | `SASDLC-DATA-001`, `SASDLC-RETAIN-001` | — |
| W1-C07 | `SASDLC-EGRESS-001` | — |
| W1-C08 | `SASDLC-EXEC-001` | — |
| W1-C09 | — | `SASDLC-EXEC-001`, `SASDLC-DATA-001`, `SASDLC-RETAIN-001` |
| W1-C10 | `SASDLC-SUPPLY-001` | `SASDLC-VULN-001` |
| W1-C11 | `SASDLC-BUILD-001` | — |
| W1-C12 | `SASDLC-ACCEPT-001`, `SASDLC-VERIFY-001` | — |
| W1-C13 | — | `SASDLC-ACCEPT-001`, `SASDLC-BUILD-001`, `SASDLC-VERIFY-001` |
| W1-C14 | `SASDLC-EVID-001` | — |
| W1-C15 | `SASDLC-REVOKE-001`, `SASDLC-VULN-001` | — |
| W1-C16 | `SASDLC-ASSURE-001` | — |

## Original 50 proposals to current records

Wave 1’s reverse map is preserved below. “Historical destination” is copied from the Wave 1 synthesis; “current records” is mechanically expanded from those families using the current index. This expansion is navigation, not a claim that each record fully satisfies an original proposal.

| Original proposal | Wave 1 family destination(s) | Current indexed record(s) |
|---|---|---|
| A-C01 | W1-C01, W1-C05 | `SASDLC-ACCEPT-001`, `SASDLC-BUILD-001`, `SASDLC-CONFIG-001`, `SASDLC-VERIFY-001` |
| A-C02 | W1-C03, W1-C04 | `SASDLC-AUTH-001`, `SASDLC-DELEG-001` |
| A-C03 | W1-C08, W1-C09 | `SASDLC-DATA-001`, `SASDLC-EXEC-001`, `SASDLC-RETAIN-001` |
| A-C04 | W1-C10 | `SASDLC-SUPPLY-001`, `SASDLC-VULN-001` |
| A-C05 | W1-C05, W1-C13 | `SASDLC-ACCEPT-001`, `SASDLC-BUILD-001`, `SASDLC-VERIFY-001` |
| A-C06 | W1-C04, W1-C14, W1-C15 | `SASDLC-DELEG-001`, `SASDLC-EVID-001`, `SASDLC-REVOKE-001`, `SASDLC-VULN-001` |
| B-C01 | W1-C01 | `SASDLC-CONFIG-001` |
| B-C02 | W1-C03, W1-C04 | `SASDLC-AUTH-001`, `SASDLC-DELEG-001` |
| B-C03 | W1-C02, W1-C03 | `SASDLC-AUTH-001`, `SASDLC-IDENTITY-001`, `SASDLC-SECRET-001` |
| B-C04 | W1-C05, W1-C12, W1-C13 | `SASDLC-ACCEPT-001`, `SASDLC-BUILD-001`, `SASDLC-VERIFY-001` |
| B-C05 | W1-C07 | `SASDLC-EGRESS-001` |
| B-C06 | W1-C06 | `SASDLC-DATA-001`, `SASDLC-RETAIN-001` |
| B-C07 | W1-C04, W1-C14, W1-C15 | `SASDLC-DELEG-001`, `SASDLC-EVID-001`, `SASDLC-REVOKE-001`, `SASDLC-VULN-001` |
| C-CC01 | W1-C01 | `SASDLC-CONFIG-001` |
| C-CC02 | W1-C08, W1-C09 | `SASDLC-DATA-001`, `SASDLC-EXEC-001`, `SASDLC-RETAIN-001` |
| C-CC03 | W1-C03, W1-C08 | `SASDLC-AUTH-001`, `SASDLC-EXEC-001` |
| C-CC04 | W1-C02, W1-C03, W1-C04, W1-C06 | `SASDLC-AUTH-001`, `SASDLC-DATA-001`, `SASDLC-DELEG-001`, `SASDLC-IDENTITY-001`, `SASDLC-RETAIN-001`, `SASDLC-SECRET-001` |
| C-CC05 | W1-C07 | `SASDLC-EGRESS-001` |
| C-CC06 | W1-C06, W1-C10 | `SASDLC-DATA-001`, `SASDLC-RETAIN-001`, `SASDLC-SUPPLY-001`, `SASDLC-VULN-001` |
| C-CC07 | W1-C09 | `SASDLC-DATA-001`, `SASDLC-EXEC-001`, `SASDLC-RETAIN-001` |
| C-CC08 | W1-C11, W1-C13 | `SASDLC-ACCEPT-001`, `SASDLC-BUILD-001`, `SASDLC-VERIFY-001` |
| C-CC09 | W1-C14 | `SASDLC-EVID-001` |
| C-CC10 | W1-C04, W1-C15 | `SASDLC-DELEG-001`, `SASDLC-REVOKE-001`, `SASDLC-VULN-001` |
| D-C01 | W1-C01, W1-C16 | `SASDLC-ASSURE-001`, `SASDLC-CONFIG-001` |
| D-C02 | W1-C02, W1-C06 | `SASDLC-DATA-001`, `SASDLC-IDENTITY-001`, `SASDLC-RETAIN-001`, `SASDLC-SECRET-001` |
| D-C03 | W1-C05 | `SASDLC-ACCEPT-001`, `SASDLC-BUILD-001`, `SASDLC-VERIFY-001` |
| D-C04 | W1-C02 | `SASDLC-IDENTITY-001`, `SASDLC-SECRET-001` |
| D-C05 | W1-C10 | `SASDLC-SUPPLY-001`, `SASDLC-VULN-001` |
| D-C06 | W1-C08, W1-C09 | `SASDLC-DATA-001`, `SASDLC-EXEC-001`, `SASDLC-RETAIN-001` |
| D-C07 | W1-C02, W1-C03 | `SASDLC-AUTH-001`, `SASDLC-IDENTITY-001`, `SASDLC-SECRET-001` |
| D-C08 | W1-C11, W1-C13 | `SASDLC-ACCEPT-001`, `SASDLC-BUILD-001`, `SASDLC-VERIFY-001` |
| D-C09 | W1-C12 | `SASDLC-ACCEPT-001`, `SASDLC-VERIFY-001` |
| D-C10 | W1-C13 | `SASDLC-ACCEPT-001`, `SASDLC-BUILD-001`, `SASDLC-VERIFY-001` |
| D-C11 | W1-C14 | `SASDLC-EVID-001` |
| D-C12 | W1-C15 | `SASDLC-REVOKE-001`, `SASDLC-VULN-001` |
| E-C01 | W1-C01, W1-C03, W1-C08 | `SASDLC-AUTH-001`, `SASDLC-CONFIG-001`, `SASDLC-EXEC-001` |
| E-C02 | W1-C02, W1-C03, W1-C04 | `SASDLC-AUTH-001`, `SASDLC-DELEG-001`, `SASDLC-IDENTITY-001`, `SASDLC-SECRET-001` |
| E-C03 | W1-C07 | `SASDLC-EGRESS-001` |
| E-C04 | W1-C09 | `SASDLC-DATA-001`, `SASDLC-EXEC-001`, `SASDLC-RETAIN-001` |
| E-C05 | W1-C10, W1-C11 | `SASDLC-BUILD-001`, `SASDLC-SUPPLY-001`, `SASDLC-VULN-001` |
| E-C06 | W1-C11, W1-C13 | `SASDLC-ACCEPT-001`, `SASDLC-BUILD-001`, `SASDLC-VERIFY-001` |
| E-C07 | W1-C05, W1-C12 | `SASDLC-ACCEPT-001`, `SASDLC-BUILD-001`, `SASDLC-VERIFY-001` |
| E-C08 | W1-C04, W1-C08, W1-C15 | `SASDLC-DELEG-001`, `SASDLC-EXEC-001`, `SASDLC-REVOKE-001`, `SASDLC-VULN-001` |
| E-C09 | W1-C14 | `SASDLC-EVID-001` |
| E-C10 | W1-C01, W1-C16 | `SASDLC-ASSURE-001`, `SASDLC-CONFIG-001` |
| F-C01 | W1-C03, W1-C06, W1-C07, W1-C09 | `SASDLC-AUTH-001`, `SASDLC-DATA-001`, `SASDLC-EGRESS-001`, `SASDLC-EXEC-001`, `SASDLC-RETAIN-001` |
| F-C02 | W1-C05, W1-C09, W1-C10, W1-C13 | `SASDLC-ACCEPT-001`, `SASDLC-BUILD-001`, `SASDLC-DATA-001`, `SASDLC-EXEC-001`, `SASDLC-RETAIN-001`, `SASDLC-SUPPLY-001`, `SASDLC-VERIFY-001`, `SASDLC-VULN-001` |
| F-C03 | W1-C01, W1-C05 | `SASDLC-ACCEPT-001`, `SASDLC-BUILD-001`, `SASDLC-CONFIG-001`, `SASDLC-VERIFY-001` |
| F-C04 | W1-C04, W1-C15 | `SASDLC-DELEG-001`, `SASDLC-REVOKE-001`, `SASDLC-VULN-001` |
| F-C05 | W1-C12, W1-C14, W1-C16 | `SASDLC-ACCEPT-001`, `SASDLC-ASSURE-001`, `SASDLC-EVID-001`, `SASDLC-VERIFY-001` |

## Seven reconciliation invariants

Invariant family destinations below are copied from the Wave 1 synthesis. Record IDs are expanded from those destination families.

| Invariant | Historical families | Current indexed records |
|---|---|---|
| I1 | W1-C01, W1-C03, W1-C05, W1-C16 | `SASDLC-ACCEPT-001`, `SASDLC-ASSURE-001`, `SASDLC-AUTH-001`, `SASDLC-BUILD-001`, `SASDLC-CONFIG-001`, `SASDLC-VERIFY-001` |
| I2 | W1-C02, W1-C03, W1-C06, W1-C07, W1-C13 | `SASDLC-ACCEPT-001`, `SASDLC-AUTH-001`, `SASDLC-BUILD-001`, `SASDLC-DATA-001`, `SASDLC-EGRESS-001`, `SASDLC-IDENTITY-001`, `SASDLC-RETAIN-001`, `SASDLC-SECRET-001`, `SASDLC-VERIFY-001` |
| I3 | W1-C08, W1-C09 | `SASDLC-DATA-001`, `SASDLC-EXEC-001`, `SASDLC-RETAIN-001` |
| I4 | W1-C05, W1-C10, W1-C11, W1-C13 | `SASDLC-ACCEPT-001`, `SASDLC-BUILD-001`, `SASDLC-SUPPLY-001`, `SASDLC-VERIFY-001`, `SASDLC-VULN-001` |
| I5 | W1-C05, W1-C12, W1-C13, W1-C16 | `SASDLC-ACCEPT-001`, `SASDLC-ASSURE-001`, `SASDLC-BUILD-001`, `SASDLC-VERIFY-001` |
| I6 | W1-C04, W1-C15 | `SASDLC-DELEG-001`, `SASDLC-REVOKE-001`, `SASDLC-VULN-001` |
| I7 | W1-C14, W1-C16, W1-C12, W1-C13 | `SASDLC-ACCEPT-001`, `SASDLC-ASSURE-001`, `SASDLC-BUILD-001`, `SASDLC-EVID-001`, `SASDLC-VERIFY-001` |

## Twelve F2 counterexamples

Case names, classifications, historical family destinations, and the statement that Wave 1 fixtures were not executed are retained from the synthesis. Current records are the index expansion of the named families. This trace does not claim that the finite Wave 2 models execute these cases.

| Case | Classification and decision | Wave 1 family destinations | Current indexed records |
|---|---|---|---|
| F2-X01 | F; G in applicability precedence. Require effective session/client/policy state. | W1-C01, W1-C06, W1-C08, W1-C16 | `SASDLC-ASSURE-001`, `SASDLC-CONFIG-001`, `SASDLC-DATA-001`, `SASDLC-EXEC-001`, `SASDLC-RETAIN-001` |
| F2-X02 | F. Preserve trusted policy through wrappers and environment changes. | W1-C01, W1-C03, W1-C08, W1-C10 | `SASDLC-AUTH-001`, `SASDLC-CONFIG-001`, `SASDLC-EXEC-001`, `SASDLC-SUPPLY-001`, `SASDLC-VULN-001` |
| F2-X03 | F. Include preserved-config delivery and background/later consumers. | W1-C08, W1-C09 | `SASDLC-DATA-001`, `SASDLC-EXEC-001`, `SASDLC-RETAIN-001` |
| F2-X04 | G in C08/I3; F once full authority claim is asserted. Separately justify receiving privilege; analysis admission is not management authority. | W1-C02, W1-C08, W1-C10, W1-C12 | `SASDLC-ACCEPT-001`, `SASDLC-EXEC-001`, `SASDLC-IDENTITY-001`, `SASDLC-SECRET-001`, `SASDLC-SUPPLY-001`, `SASDLC-VERIFY-001`, `SASDLC-VULN-001` |
| F2-X05 | F. Worker-only preflight cannot cover reachable services. | W1-C03, W1-C07, W1-C08, W1-C16 | `SASDLC-ASSURE-001`, `SASDLC-AUTH-001`, `SASDLC-EGRESS-001`, `SASDLC-EXEC-001` |
| F2-X06 | F. Include names/attributes and explicit collaboration grants, not just message contents. | W1-C06, W1-C09, W1-C14, W1-C15 | `SASDLC-DATA-001`, `SASDLC-EVID-001`, `SASDLC-EXEC-001`, `SASDLC-RETAIN-001`, `SASDLC-REVOKE-001`, `SASDLC-VULN-001` |
| F2-X07 | F. Observe and preserve the full identity chain through loading/use. | W1-C10, W1-C11, W1-C13 | `SASDLC-ACCEPT-001`, `SASDLC-BUILD-001`, `SASDLC-SUPPLY-001`, `SASDLC-VERIFY-001`, `SASDLC-VULN-001` |
| F2-X08 | F for no-release claim; R for a truthful narrow detector claim. Restrict unsupported data/routes or explicitly withhold broader assurance. | W1-C03, W1-C06, W1-C07, W1-C16 | `SASDLC-ASSURE-001`, `SASDLC-AUTH-001`, `SASDLC-DATA-001`, `SASDLC-EGRESS-001`, `SASDLC-RETAIN-001` |
| F2-X09 | F. Separate authentication freshness, approval and resolved-effect authority. | W1-C02, W1-C03, W1-C04, W1-C13 | `SASDLC-ACCEPT-001`, `SASDLC-AUTH-001`, `SASDLC-BUILD-001`, `SASDLC-DELEG-001`, `SASDLC-IDENTITY-001`, `SASDLC-SECRET-001`, `SASDLC-VERIFY-001` |
| F2-X10 | F in evidence; G in existential independence wording. Evaluate each material predicate with a surviving observation chain. | W1-C12, W1-C14, W1-C16 | `SASDLC-ACCEPT-001`, `SASDLC-ASSURE-001`, `SASDLC-EVID-001`, `SASDLC-VERIFY-001` |
| F2-X11 | G. Add loss-relevant shared accounting across genuine new grants; distinct from already-prohibited budget resets. | W1-C04, W1-C15, W1-C16 | `SASDLC-ASSURE-001`, `SASDLC-DELEG-001`, `SASDLC-REVOKE-001`, `SASDLC-VULN-001` |
| F2-X12 | R. Separate semantic evidence and residual risk from origin/authorization; do not infer universal secure output. | W1-C11, W1-C12, W1-C16 | `SASDLC-ACCEPT-001`, `SASDLC-ASSURE-001`, `SASDLC-BUILD-001`, `SASDLC-VERIFY-001` |

## Former D3 responsibilities and accountable ownership

Wave 1 retired D3 as a mandatory peer and explicitly assigned its responsibilities to named owners. Historical responsibility and owner wording below comes from Wave 1; the current control mapping is the Astra-approved trace of core properties and named handoffs, not a claim that Wave 1 assigned those current IDs. See the [derivation log](CONTROL-DERIVATION-LOG.md) and the [adversarial coverage report](CONTROL-ADVERSARIAL-REVIEW.md) for the current boundaries and predicate coverage.

**Boundary note:** the historical ‘D6 admission/loader owner’ is source wording. The frozen architecture assigns admission to D6 while D4 owns materialization and actual loading and D7 owns composition acceptance; use the current [derivation log](CONTROL-DERIVATION-LOG.md) and [adversarial coverage report](CONTROL-ADVERSARIAL-REVIEW.md) for current decisions and predicate coverage. ‘D8b’ denotes the historical D8 response function, not a new domain.

| Former responsibility | Wave 1 assigned owner | Wave 1 handoff | Astra-approved current mapping of core property and named handoffs |
|---|---|---|---|
| Model/provider eligibility and new feature admission | D6 supplier/component admission owner | D1 approves data processing policy; D2 grants usable access; C01 independently authorizes material configuration changes. Preferred defaults are not eligibility restrictions. | `SASDLC-SUPPLY-001`, `SASDLC-DATA-001`, `SASDLC-AUTH-001`, `SASDLC-CONFIG-001` |
| Model/tool routing and configured capability manifest | Workflow-platform owner named by C01, implemented by D4 | Routes must use D6-admitted states and satisfy D1/D2/D5 policy; D8 records effective configuration. This owner cannot waive downstream policy. | `SASDLC-CONFIG-001`, `SASDLC-SUPPLY-001`, `SASDLC-DATA-001`, `SASDLC-AUTH-001`, `SASDLC-EGRESS-001`, `SASDLC-EVID-001` |
| Instructions, skills, tools, hooks, schemas and configuration integrity | D6 admission/loader owner | D4 verifies materialization/loading and confines execution; retrieved input remains untrusted even with known origin. | `SASDLC-SUPPLY-001`, `SASDLC-CONFIG-001`, `SASDLC-EXEC-001` |
| Tool discovery, registration and task assignment | Workflow-platform owner for topology; D2 authorization owner for resulting grants | Discovery/assignment cannot create rights; D4 dispatch enforces the selected route and D8 records the decision. These are distinct decisions, not shared approval ownership. | `SASDLC-CONFIG-001`, `SASDLC-AUTH-001`, `SASDLC-EXEC-001`, `SASDLC-EVID-001` |
| Parent/child/queue lineage and operation sequencing | D4 scheduler/platform owner | D2 supplies delegation rules; D8 independently preserves lineage/effects; an optional orchestration profile renders the graph. | `SASDLC-DELEG-001`, `SASDLC-EXEC-001`, `SASDLC-EVID-001` |
| Task and shared-service budgets | Resource/service owner sets the loss-relevant budget; D4 accounting owner enforces it | D2 issuer conditions admission on the authoritative remaining budget. Include separate roots by service, sponsor, tenant or time window as applicable; predeclare overshoot. | `SASDLC-DELEG-001`, `SASDLC-AUTH-001`, `SASDLC-EVID-001` |
| Context assembly, memory trust and data routing | D1 data-policy owner | D4 implements access/import limits; D5 controls releases and D2 controls privileged operations. Model-assigned trust labels are not authoritative. | `SASDLC-DATA-001`, `SASDLC-RETAIN-001`, `SASDLC-EXEC-001`, `SASDLC-EGRESS-001` |
| Approval presentation and dispatch | D7 acceptance owner for predicate/binding; D4 tool/UI operator for execution | Trusted facts, authentic approver/grant and actual target receipt must agree; D2 checks operation authority and D8 preserves evidence. | `SASDLC-ACCEPT-001`, `SASDLC-AUTH-001`, `SASDLC-EXEC-001`, `SASDLC-EVID-001` |
| Policy exceptions, updates and capability expansion | Independent policy/change owner in C01/16 | Reassess changed authority/data flows/assumptions; require effective-policy evidence before use. New capability is a review trigger, not necessarily new topology. | `SASDLC-CONFIG-001`, `SASDLC-ASSURE-001`, `SASDLC-ACCEPT-001` |
| Cancellation, recovery and retirement | D8b response owner | D2 revokes grants, D4 stops jobs and controls state, D5 removes routes, D6 quarantines materials; D8a supplies independent outcome evidence. | `SASDLC-REVOKE-001`, `SASDLC-AUTH-001`, `SASDLC-EXEC-001`, `SASDLC-EGRESS-001`, `SASDLC-SUPPLY-001`, `SASDLC-RETAIN-001`, `SASDLC-EVID-001`, `SASDLC-VULN-001` |

## Reading limits

- Primary-family ownership and additional-family associations are navigational metadata; conditional dependencies in the index apply only under each stated `when` condition.
- Family and proposal lineage does not establish product implementation, test completion, or assessment findings.
- The Wave 1 synthesis’s F2 cases were hypothetical counterexamples; this report does not convert them into observed incidents.
- “Current records” in this file means exact ID joins from the accepted catalog and index at generation time. Regenerate it after any approved index or record change.
