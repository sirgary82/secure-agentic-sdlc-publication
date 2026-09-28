# Wave 2 normative control catalog decision

**Decision:** WAVE2_CONTROL_CATALOG_COMPLETE

**Technical authority:** Astra, lead orchestrator.

**Date:** 2026-09-27.

**Scope:** completion of the normative catalog after human approval of the golden milestone. Architecture v0.1 remains frozen; the framework remains unreleased. This decision does not establish deployment conformity or authorize Wave 3, a website, commercial assessment implementation or release work.

## 1. Accepted catalog and family dispositions

Accept **17 controls**: eight preserved golden records and nine additions. The number follows distinct security properties and assessment boundaries; it was not a target. All sixteen families were processed. The [derivation log](CONTROL-DERIVATION-LOG.md) records KEEP/SPLIT/COMBINE decisions, and [traceability](CONTROL-TRACEABILITY.md) retains all fifty original proposals, seven reconciliation invariants, twelve F2 cases and former D3 duties.

| Family | Primary control count | All mapped controls, including shared membership |
|---|---:|---|
| C01 | 1 | CONFIG |
| C02 | 2 | IDENTITY, SECRET |
| C03 | 1 | AUTH |
| C04 | 1 | DELEG |
| C05 | 0 | ACCEPT, BUILD, VERIFY |
| C06 | 2 | DATA, RETAIN |
| C07 | 1 | EGRESS |
| C08 | 1 | EXEC |
| C09 | 0 | EXEC, DATA, RETAIN |
| C10 | 1 | SUPPLY, VULN |
| C11 | 1 | BUILD |
| C12 | 2 | ACCEPT, VERIFY |
| C13 | 0 | ACCEPT, BUILD, VERIFY |
| C14 | 1 | EVID |
| C15 | 2 | REVOKE, VULN |
| C16 | 1 | ASSURE |

Names abbreviate `SASDLC-<NAME>-001`. Shared membership produces 27 family-to-control links, not 27 controls. C05, C09 and C13 have no exclusive primary control because their outcomes are assessed through explicitly shared records, not omitted. Every control has exactly one domain and primary family.

| Primary domain | Controls |
|---|---:|
| D1 — Code & Data | 2 |
| D2 — Identity, Authorization & Delegation | 4 |
| D4 — Execution Environment | 2 |
| D5 — Network & Communications | 1 |
| D6 — Software & Agentic Supply Chain | 2 |
| D7 — Verification & Assurance | 3 |
| D8 — Evidence, Response & Recovery | 3 |

D3 remains retired/reserved. D4–D8 were not renumbered. Classification is **4 CONVENTIONAL, 0 AGENTIC, 13 MIXED**. SECRET, RETAIN, BUILD and VERIFY are conventional properties; the other records materially extend established practices to agentic reach, history, delegation, composition or lifetime. VULN has a conventional response core, extended to actual loaded/queued/restored consumers and affected joined claims. Classification describes lineage, not novelty, importance or strength. No agent-only category was filled for symmetry.

## 2. Astra's final per-control acceptance

A valid YAML record was never sufficient for acceptance. Luna verified source facts and mechanical joins; Sol proposed property boundaries and wording; Astra made granularity and hard-semantic decisions, reviewed revisions and bypasses, and considered the independent Astra catalog review. The [adversarial record](CONTROL-ADVERSARIAL-REVIEW.md) names predicates, witnesses, permitted counterparts, inadequate implementations and resolved defects.

| Control | Disposition | Security boundary and reason for keeping it |
|---|---|---|
| CONFIG | ACCEPT, new | Effective loaded configuration and routes match protected owner decisions; protects activation and fallback, beyond a configuration file's existence. |
| ASSURE | ACCEPT, new | Current scoped argument and actual dependent-use invalidation; joins evidence without replacing domain enforcement. |
| IDENTITY | ACCEPT, new | Actual principal/issuer/audience binding; authentication does not confer operation authority. |
| SECRET | ACCEPT, new | Protected higher-authority credential custody and independently bounded use, including stolen task-token residuals. |
| AUTH | ACCEPT, preserved golden | Actual resolved operation, target, grant and conditions at every reachable effect route. |
| DELEG | ACCEPT, preserved golden | Derived authority and qualitative history plus aggregate admission and durable uncertain settlement across descendants and roots. |
| DATA | ACCEPT, new | Permitted actual observation and provider processing, with protected origin/classification across context and derivatives. |
| RETAIN | ACCEPT, new | Access and lifetime across stores, live context, private checkpoints, providers and restore. |
| EGRESS | ACCEPT, preserved golden | D1 release decisions enforced for actual recipient/resource/visibility across routes. |
| EXEC | ACCEPT, preserved golden | Whole effective execution boundary, including helpers, hostile analysis, transitive and delayed consumers. |
| SUPPLY | ACCEPT, preserved golden | Admitted role/material identity remains bound through actual loading; no semantic-safety inference. |
| BUILD | ACCEPT, new | Actual source/material-input/process/output/transfer lineage and consumer expectation checks; direct delivery needs no fictional compiler. |
| VERIFY | ACCEPT, new | Relevant coverage of authoritative security requirements and threats, actual results and finding disposition. |
| ACCEPT | ACCEPT, preserved golden | Predicate-specific protected criteria, relevant independent observations, genuine veto and approval binding through use. |
| EVID | ACCEPT, preserved golden | Relevant protected decision/effect observations and explicit gaps; evidence custody is distinct from truth and prevention. |
| REVOKE | ACCEPT, preserved golden | Actual withdrawal, process/queue/resource cessation and separately authorized trusted restoration. |
| VULN | ACCEPT, new | Maintained intake/monitoring, actual affected scope, bounded response and verified disposition; disabled feeds cannot create nonapplicability. |

No accepted ID was renumbered or repurposed. All eight golden YAMLs, their human view, evidence/review/decision and original validation artifacts remain unchanged. The current family map was explicitly updated; its historical source remains in Wave 1.

## 3. Applicability and assurance

All 17 records express cumulative **L1, L2 and L3** requirements, conditional on their applicability. L1 already requires every boundary and witness on which the enabled property relies. Missing mandatory support requires restriction of dependent use or withholding the unsupported assertion; it cannot preserve the same harmful path under a nominal exception. L2 materially reduces exposure, ambient authority, shared-state influence, stale decisions or inconsistent enforcement. L3 names a stronger compromise/failure assumption and surviving roots, then requires independent challenge. It is not a claim to survive compromise of every root or a universal business recommendation.

Sixteen controls carry A0–A3 tags; BUILD carries A1–A3. Sixteen carry all six lifecycle tags; BUILD carries Design/Build/Test/Deploy/Maintain. These are navigation cues. Actual indirect/delayed reach, data sensitivity and consequence govern applicability. An A0-labelled worker that can cause privileged CI effects is not exempt from execution or consequential-use controls. Permitted A3 PR creation does not imply permission to release or deploy.

Humans choose profile scope, classifications, allowed autonomy, consequence, threat assumptions, assurance, resources and residual decisions. A profile cannot weaken an applicable control's L1 minimum or relabel the declared compromised actor as trusted. L2 may strengthen the same scoped property; L3 additionally states stronger compromise/failure assumptions and surviving roots. A deployment supplies actual identities, mechanisms, bounds, observations and test results. Higher assurance can impose significant engineering and operational burden; no price, ROI figure or synthetic security score is assigned.

## 4. Dependencies and combinations

The [dependency index](../../../controls/catalog-index.yaml) records **135 scoped edges: 122 prerequisites and 13 supporting relationships**. Its conditions cannot override normative applicability. Supporting relationships describe reciprocal context or event sources; they never demote a mandatory boundary or witness.

Important joins include identity and custody into current authorization; authorization into aggregate admission; classified observation into actual-recipient release; admitted material into effective execution; source/output lineage plus relevant verification into independent acceptance; and actual-effect evidence into cessation, response and current assurance. A mandatory property can share a gateway, launcher or witness with another, but each needs its own supported result.

CONFIG/ACCEPT, IDENTITY/configuration and EVID/consumer dependencies have cycles. The [graph](../../../controls/CONTROL-DEPENDENCY-GRAPH.md) resolves their operation through protected administrative roots, constrained staging, actual observations, owner decisions, D7 composition acceptance and bound activation. Cycles do not permit agent-created trust or unprotected bootstrap. Full Wave 3 composition analysis remains deferred.

C05/C13 reuse ACCEPT, AUTH, VERIFY and BUILD at their respective transitions. C09 reuses EXEC for consumers, DATA for observation/origin, RETAIN for lifetime and SUPPLY for executable identity. Stronger input closure/reproduction stays a conditional BUILD requirement, not a universal L1 mandate. New adverse facts about unchanged components are handled by VULN rather than another admission record. Prompt obedience, a scanner pass, signatures alone, per-child quotas and fresh-session history resets were rejected as sufficient boundaries.

## 5. Representation and assessment findings

The frozen schema remains byte-for-byte unchanged. Its `wave1.5-proposed` identifier and `status: proposed` record values describe the retained format; this decision records catalog acceptance. The separate index provides families, explanatory classification and conditional dependency navigation without adding normative schema fields.

The catalog has **37 material predicates and 36 evidence procedures** in 3,566 YAML lines, approximately 35,016 whitespace-delimited words. The [schema review](../../../controls/CONTROL-CATALOG-SCHEMA-REVIEW.md) reports 15 required top-level members per control and 127–163 recursive required occurrences. Rich scope, adversary, binding, evidence-origin, freshness, exception and L3 fields exposed real drafting defects. Repeated outcomes, roles and identifiers create maintenance cost; typed joins and authoring support are future proposals, not changes applied here.

The [human catalog](../../../controls/CONTROL-CATALOG.md) and sixteen family pages project selected fields instead of dumping the YAML. Editorial inspection found the contracts reviewable, but some remain dense. No empirical assessor usability study has been performed.

The [assessment boundary](../../../assessment/README.md) and [model notes](../../../assessment/ASSESSMENT-MODEL-NOTES.md) distinguish normative requirements, accountable human profiles and deployment-specific instances. Procedures are not completed evidence; actual deadlines, budgets, systems, results, exceptions and freshness belong in instances. Future collection/remediation agents require bounded authority and containment themselves. No commercial method or service was built.

## 6. Bounded red-team result and evidence limits

The final catalog review found no unresolved control-level or architectural blocker after revision. Twenty-one manual constructed traces cover the thirteen recurring failure patterns plus the new properties. The review explicitly asks all nine catalog-level questions from the user request. It found and closed gaps including an overbroad secret-custody prohibition, expired store objects with surviving live copies, narrowing mandatory build claims, insufficiently stronger L3 assumptions, incomplete verification coverage and disabled vulnerability intake. Metadata dependencies were also corrected and scoped.

Existing primary evidence supplies factual foundations; the [evidence register](CONTROL-EVIDENCE-REGISTER.md) separates SOURCE FACT, FRAMEWORK INFERENCE and NORMATIVE DECISION for every control. No source census or vendor effectiveness claim was added. Source/date/version qualifications and unavailable or earlier-only retrievals remain explicit.

Limitations remain: real route and state discovery; opaque provider processing/deletion; complete threat and requirement selection; independent semantic judgment; distributed fencing/accounting behavior; assurance usability and quantitative effectiveness. A signature or genuine unrelated receipt cannot prove actual local execution, safe semantics or required coverage. Missing mandatory facts restrict dependent use. These are assessment obligations and evidence limits, not unresolved architectural blockers.

## 7. Validation record

Completed checks:

- Frozen Draft 2020-12 schema accepts all 17 controls; IDs, domains, 135 dependency edges, 36 source references and reciprocal 37-predicate/36-evidence joins resolve.
- All 12 validator negative tests pass, including intentionally missing final output, changed golden content, dangling references and lost baseline files.
- Unchanged schema-shape regression accepts two positive fixtures and rejects fourteen invalid shapes; [new result](validation/schema-shape-results.json).
- Unchanged composition reference model passes eleven paired families and three positive controls; the weak check/reserve design violates the bound in four of six schedules; [new result](validation/composition-results.json).
- Five new finite models pass across 3,765 input assignments and twenty representative traces; [result](validation/catalog_regressions.json). Counts describe bounded reference models, not product attack coverage.
- The final strict full-output, local-link, source/reference and preservation gate passes with zero issues, warnings, missing outputs or pending integrations; [result](validation/catalog-results.json). It compares all 84 frozen-baseline and 100 golden-snapshot tracked files, allowing only the explicitly reviewed catalog/status changes and append-only source notes.
- Regenerating the human catalog, all sixteen family views and traceability produces byte-identical output for all eighteen files; [result](validation/render-results.json).

Reproduce checks with Python 3, PyYAML and jsonschema:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 controls/validation/validate_catalog.py --require-complete --results /tmp/wave2-catalog-results.json
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s controls/validation -p 'test_*.py' -v
PYTHONDONTWRITEBYTECODE=1 python3 research/notes/wave1.5/validation/schema_shape_check.py controls/control-schema.yaml
PYTHONDONTWRITEBYTECODE=1 python3 research/notes/wave1.5/validation/composition_model.py --output /tmp/wave2-composition-results.json
PYTHONDONTWRITEBYTECODE=1 python3 research/notes/wave2/validation/catalog_regressions.py --output /tmp/wave2-catalog-regressions.json
```

These checks do not determine adequate threat selection, real independence, complete route discovery, runtime containment or semantic safety. The historical golden validator/results retain their original empty-catalog phase assumptions and remain preserved; the new catalog validator checks the current assembly and golden equality without rewriting historical evidence.

## 8. Provenance, files and commits

The frozen architecture baseline is `7f57d0e39e3c3336e796558d5edc14c67f35941b`; approved golden artifacts were preserved in `5fd34ad`. Wave 1, Wave 1.5, the evidence pack, frozen framework definitions and schema remain intact. Current README/constitution/contribution edits update catalog status and navigation without altering architecture semantics. Source-register additions are append-only verification notes.

Deliverables: full catalog and adjunct index; human catalog; updated family map; sixteen family pages; dependency graph; full-catalog schema review; derivation, evidence, adversarial, traceability and decision records; assessment boundary/model notes; validator/renderer and regression scripts with results. Historical golden scripts/results remain untouched.

Logical commits already created:

1. `5fd34ad` — preserve approved golden control milestone.
2. `9e55237` — configuration and assurance foundations.
3. `86e4150` — identity and credential custody.
4. `68bb48a` — data exposure and retained copies.
5. `6278fb4` — release lineage and actual use.
6. `059dbcc` — relevant verification and vulnerability disposition.
7. `b73e37a` — catalog views and scoped dependency joins.
8. `aa88ac1` — catalog validator and preserved/new regression results.

The completion commit containing this decision records the remaining evidence, traceability, review, assessment clarifications and current-status updates. Its hash is available from repository history; it is not embedded recursively in its own contents.

## 9. Next decision

Human review should consider this catalog, its dependency conditions, evidence limits and the schema/assessment findings. If accepted, separately authorize the planned Wave 3 cross-control attack review. Do not infer a framework release or deployment certification from this milestone. Wave 3 has not begun.
