# Diff inventory

Entry subject: `143be8b4725f3448603d7ea88bc6609ffc0ad2ad`; base: `7f57d0e39e3c3336e796558d5edc14c67f35941b`. All 203 entry differences are listed below. Both merge-base (`main...entry`) and resulting-tree (`main entry`) file sets match because main is an ancestor. `git merge-tree --write-tree main entry` succeeds with the exact entry tree. No conflict resolution is needed.

The frozen catalog addition is compared with its later approved Wave 2 source, not incorrectly rejected because main contains an empty catalog. Validators/tests/fixtures are added Wave 2/3 code: no existing tests are removed or disabled. There are no CI definitions. Current release deltas are restricted to the metadata manifest, release notes and this review root; the final gate records the full candidate inventory.

| Status | Primary category | Path |
|---|---|---|
| M | DOCUMENTATION | `CONTRIBUTING.md` |
| M | ARCHITECTURE | `FRAMEWORK.md` |
| M | DOCUMENTATION | `README.md` |
| A | ASSESSMENT | `assessment/AGENTIC-ASSESSMENT-FEASIBILITY.md` |
| A | ASSESSMENT | `assessment/ASSESSMENT-AGENT-THREAT-MODEL.md` |
| A | ASSESSMENT | `assessment/ASSESSMENT-GUIDE.md` |
| A | ASSESSMENT | `assessment/ASSESSMENT-MODEL-NOTES.md` |
| A | ASSESSMENT | `assessment/README.md` |
| A | SCHEMA | `assessment/assessment-schema.yaml` |
| A | VALIDATION / TOOLING | `assessment/examples/build_examples.py` |
| A | ASSESSMENT | `assessment/examples/hardened-enterprise-l2-graph-fixture.yaml` |
| A | ASSESSMENT | `assessment/examples/hardened-enterprise-l2-identity-fixture.yaml` |
| A | ASSESSMENT | `assessment/examples/hardened-enterprise-l2-relay-fixture.yaml` |
| A | ASSESSMENT | `assessment/examples/hardened-enterprise-l2.yaml` |
| A | ASSESSMENT | `assessment/examples/high-security-product-l3-graph-fixture.yaml` |
| A | ASSESSMENT | `assessment/examples/high-security-product-l3-identity-fixture.yaml` |
| A | ASSESSMENT | `assessment/examples/high-security-product-l3.yaml` |
| A | ASSESSMENT | `assessment/examples/local-isolated-development-graph-fixture.yaml` |
| A | ASSESSMENT | `assessment/examples/local-isolated-development-identity-fixture.yaml` |
| A | ASSESSMENT | `assessment/examples/local-isolated-development-state-fixture.yaml` |
| A | ASSESSMENT | `assessment/examples/local-isolated-development.yaml` |
| A | ASSESSMENT | `assessment/examples/standard-enterprise-l1-graph-fixture.yaml` |
| A | ASSESSMENT | `assessment/examples/standard-enterprise-l1-identity-fixture.yaml` |
| A | ASSESSMENT | `assessment/examples/standard-enterprise-l1.yaml` |
| A | VALIDATION / TOOLING | `assessment/test_validate_instance.py` |
| A | VALIDATION / TOOLING | `assessment/validate_instance.py` |
| A | COMPOSITION | `composition/COMMON-CAUSE-FAILURES.md` |
| A | COMPOSITION | `composition/CONTROL-COMPOSITION-COVERAGE.md` |
| A | COMPOSITION | `composition/attack-scenarios.yaml` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X01.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X02.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X03.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X04.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X05.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X06.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X07.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X08.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X09.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X10.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X11.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X12.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X13.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X14.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X15.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X16.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X17.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X18.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X19.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X20.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X21.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X22.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X23.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X24.md` |
| A | COMPOSITION | `composition/attack-scenarios/W3-X25.md` |
| A | VALIDATION / TOOLING | `composition/attack-scenarios/render_scenarios.py` |
| A | COMPOSITION | `composition/common-cause.yaml` |
| A | COMPOSITION | `composition/composition-invariants.md` |
| A | INDEX / GENERATED VIEW | `composition/control-graph.yaml` |
| A | COMPOSITION | `composition/invariants.yaml` |
| A | COMPOSITION | `composition/security-properties.md` |
| A | COMPOSITION | `composition/trust-boundaries.md` |
| A | VALIDATION / TOOLING | `composition/validation/extract_control_graph.py` |
| A | VALIDATION / TOOLING | `composition/validation/finite_models.py` |
| A | VALIDATION / TOOLING | `composition/validation/render_coverage.py` |
| A | VALIDATION / TOOLING | `composition/validation/replay_assessment_redteam.py` |
| A | VALIDATION / TOOLING | `composition/validation/test_finite_models.py` |
| A | VALIDATION / TOOLING | `composition/validation/test_validate_wave3.py` |
| A | VALIDATION / TOOLING | `composition/validation/validate_wave3.py` |
| A | VALIDATION / TOOLING | `composition/validation/verify_phase0_snapshot.py` |
| A | VERSION / RELEASE | `controls/CATALOG-FREEZE.md` |
| A | DOCUMENTATION | `controls/CONTROL-CATALOG-SCHEMA-REVIEW.md` |
| A | INDEX / GENERATED VIEW | `controls/CONTROL-CATALOG.md` |
| A | INDEX / GENERATED VIEW | `controls/CONTROL-DEPENDENCY-GRAPH.md` |
| A | DOCUMENTATION | `controls/CONTROL-FAMILY-MAP.md` |
| A | DOCUMENTATION | `controls/GOLDEN-CONTROL-SCHEMA-REVIEW.md` |
| A | VERSION / RELEASE | `controls/catalog-freeze.yaml` |
| A | INDEX / GENERATED VIEW | `controls/catalog-index.yaml` |
| M | NORMATIVE CONTROL | `controls/controls.yaml` |
| A | INDEX / GENERATED VIEW | `controls/families/W1-C01.md` |
| A | INDEX / GENERATED VIEW | `controls/families/W1-C02.md` |
| A | INDEX / GENERATED VIEW | `controls/families/W1-C03.md` |
| A | INDEX / GENERATED VIEW | `controls/families/W1-C04.md` |
| A | INDEX / GENERATED VIEW | `controls/families/W1-C05.md` |
| A | INDEX / GENERATED VIEW | `controls/families/W1-C06.md` |
| A | INDEX / GENERATED VIEW | `controls/families/W1-C07.md` |
| A | INDEX / GENERATED VIEW | `controls/families/W1-C08.md` |
| A | INDEX / GENERATED VIEW | `controls/families/W1-C09.md` |
| A | INDEX / GENERATED VIEW | `controls/families/W1-C10.md` |
| A | INDEX / GENERATED VIEW | `controls/families/W1-C11.md` |
| A | INDEX / GENERATED VIEW | `controls/families/W1-C12.md` |
| A | INDEX / GENERATED VIEW | `controls/families/W1-C13.md` |
| A | INDEX / GENERATED VIEW | `controls/families/W1-C14.md` |
| A | INDEX / GENERATED VIEW | `controls/families/W1-C15.md` |
| A | INDEX / GENERATED VIEW | `controls/families/W1-C16.md` |
| A | DOCUMENTATION | `controls/golden/GOLDEN-CONTROLS.md` |
| A | DOCUMENTATION | `controls/golden/acceptance.yaml` |
| A | DOCUMENTATION | `controls/golden/authorization.yaml` |
| A | DOCUMENTATION | `controls/golden/delegation.yaml` |
| A | DOCUMENTATION | `controls/golden/egress.yaml` |
| A | DOCUMENTATION | `controls/golden/execution.yaml` |
| A | DOCUMENTATION | `controls/golden/revocation.yaml` |
| A | DOCUMENTATION | `controls/golden/supply-chain.yaml` |
| A | DOCUMENTATION | `controls/golden/telemetry.yaml` |
| A | VALIDATION / TOOLING | `controls/validation/render_catalog.py` |
| A | VALIDATION / TOOLING | `controls/validation/render_traceability.py` |
| A | VALIDATION / TOOLING | `controls/validation/test_validate_catalog.py` |
| A | VALIDATION / TOOLING | `controls/validation/validate_catalog.py` |
| A | INTERPRETATION / ADOPTION | `docs/README.md` |
| A | INTERPRETATION / ADOPTION | `docs/explanatory/ANTHROPIC-SDLC-TO-SASDLC.md` |
| A | INTERPRETATION / ADOPTION | `docs/explanatory/CONTROL-MAPPING-INDEX.md` |
| A | INTERPRETATION / ADOPTION | `docs/explanatory/HUMAN-VS-AGENT-CONTROLS.md` |
| A | INTERPRETATION / ADOPTION | `docs/explanatory/README.md` |
| A | INTERPRETATION / ADOPTION | `docs/explanatory/SDLC-TO-SASDLC.md` |
| A | INTERPRETATION / ADOPTION | `docs/explanatory/SOURCES.md` |
| A | INTERPRETATION / ADOPTION | `docs/explanatory/WORKED-WALKTHROUGH.md` |
| A | PROFILE | `profiles/PROFILE-SELECTION-GUIDE.md` |
| A | PROFILE | `profiles/hardened-enterprise-l2.md` |
| A | PROFILE | `profiles/high-security-product-l3.md` |
| A | PROFILE | `profiles/local-isolated-development.md` |
| A | INDEX / GENERATED VIEW | `profiles/profile-index.yaml` |
| A | VALIDATION / TOOLING | `profiles/render_profile_index.py` |
| A | PROFILE | `profiles/standard-enterprise-l1.md` |
| A | RESEARCH | `research/architecture-evolution/assessment/BASELINE.md` |
| A | RESEARCH | `research/architecture-evolution/assessment/FINDINGS.md` |
| A | RESEARCH | `research/architecture-evolution/assessment/HANDOFF.json` |
| A | RESEARCH | `research/architecture-evolution/assessment/OPTIONS.md` |
| A | RESEARCH | `research/architecture-evolution/assessment/RECOMMENDATION.md` |
| A | RESEARCH | `research/architecture-evolution/assessment/REVIEW-NOTES.md` |
| A | RESEARCH | `research/architecture-evolution/assessment/VALIDATION.md` |
| A | RESEARCH | `research/architecture-evolution/assessment/experiments/README.md` |
| A | RESEARCH | `research/architecture-evolution/assessment/experiments/probe-results.json` |
| A | VALIDATION / TOOLING | `research/architecture-evolution/assessment/experiments/probe_validator_boundaries.py` |
| A | VALIDATION / TOOLING | `research/architecture-evolution/assessment/experiments/verify_assessment.py` |
| A | RESEARCH | `research/architecture-evolution/assessment/feature-inventory.json` |
| A | RESEARCH | `research/architecture-evolution/assessment/input-hashes.json` |
| A | RESEARCH | `research/architecture-evolution/assessment/logs/catalog.json` |
| A | RESEARCH | `research/architecture-evolution/assessment/logs/check-01.log` |
| A | RESEARCH | `research/architecture-evolution/assessment/logs/check-02.log` |
| A | RESEARCH | `research/architecture-evolution/assessment/logs/check-03.log` |
| A | RESEARCH | `research/architecture-evolution/assessment/logs/check-04.log` |
| A | RESEARCH | `research/architecture-evolution/assessment/logs/check-05.log` |
| A | RESEARCH | `research/architecture-evolution/assessment/logs/check-06.log` |
| A | RESEARCH | `research/architecture-evolution/assessment/logs/check-07.log` |
| A | RESEARCH | `research/architecture-evolution/assessment/logs/check-08.log` |
| A | RESEARCH | `research/architecture-evolution/assessment/logs/checks.json` |
| A | RESEARCH | `research/architecture-evolution/assessment/logs/mapping.json` |
| A | RESEARCH | `research/architecture-evolution/assessment/logs/mapping.log` |
| A | RESEARCH | `research/architecture-evolution/assessment/logs/output-checks-initial.json` |
| A | RESEARCH | `research/architecture-evolution/assessment/logs/output-checks.json` |
| A | RESEARCH | `research/architecture-evolution/assessment/logs/wave3.json` |
| A | RESEARCH | `research/architecture-evolution/decisions/RELEASE-DECISION.md` |
| A | RESEARCH | `research/architecture-evolution/decisions/RELEASE-HANDOFF.json` |
| A | RESEARCH | `research/architecture-evolution/decisions/VALIDATION.md` |
| A | RESEARCH | `research/change-proposals/control/README.md` |
| A | RESEARCH | `research/change-proposals/schema/README.md` |
| A | RESEARCH | `research/notes/post-wave3-mapping/BASELINE.md` |
| A | RESEARCH | `research/notes/post-wave3-mapping/DECISION.md` |
| A | RESEARCH | `research/notes/post-wave3-mapping/VALIDATION.md` |
| A | RESEARCH | `research/notes/post-wave3-mapping/baseline-hashes.json` |
| A | RESEARCH | `research/notes/post-wave3-mapping/documentation-checks.json` |
| A | RESEARCH | `research/notes/post-wave3-mapping/entry-validation.json` |
| A | RESEARCH | `research/notes/post-wave3-mapping/final-wave3-integrity.json` |
| A | RESEARCH | `research/notes/post-wave3-mapping/source-fingerprints.json` |
| A | VALIDATION / TOOLING | `research/notes/post-wave3-mapping/validate_mapping.py` |
| A | RESEARCH | `research/notes/wave2/CONTROL-ADVERSARIAL-REVIEW.md` |
| A | RESEARCH | `research/notes/wave2/CONTROL-DERIVATION-LOG.md` |
| A | RESEARCH | `research/notes/wave2/CONTROL-EVIDENCE-REGISTER.md` |
| A | RESEARCH | `research/notes/wave2/CONTROL-TRACEABILITY.md` |
| A | RESEARCH | `research/notes/wave2/GOLDEN-CONTROL-ADVERSARIAL-REVIEW.md` |
| A | RESEARCH | `research/notes/wave2/GOLDEN-CONTROL-DECISION.md` |
| A | RESEARCH | `research/notes/wave2/GOLDEN-CONTROL-EVIDENCE.md` |
| A | RESEARCH | `research/notes/wave2/WAVE2-DECISION.md` |
| A | RESEARCH | `research/notes/wave2/WAVE2-WORK-PLAN.md` |
| A | VALIDATION / TOOLING | `research/notes/wave2/validation/catalog-results.json` |
| A | VALIDATION / TOOLING | `research/notes/wave2/validation/catalog_regressions.json` |
| A | VALIDATION / TOOLING | `research/notes/wave2/validation/catalog_regressions.py` |
| A | VALIDATION / TOOLING | `research/notes/wave2/validation/composition-results.json` |
| A | VALIDATION / TOOLING | `research/notes/wave2/validation/render-results.json` |
| A | VALIDATION / TOOLING | `research/notes/wave2/validation/results.json` |
| A | VALIDATION / TOOLING | `research/notes/wave2/validation/schema-shape-results.json` |
| A | VALIDATION / TOOLING | `research/notes/wave2/validation/validate_golden.py` |
| A | RESEARCH | `research/notes/wave3/ASSESSMENT-DESIGN.md` |
| A | RESEARCH | `research/notes/wave3/ASSESSMENT-MODEL-VALIDATION.md` |
| A | RESEARCH | `research/notes/wave3/COMPLETION-AUDIT.md` |
| A | RESEARCH | `research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md` |
| A | RESEARCH | `research/notes/wave3/COMPOSITION-VALIDATION.md` |
| A | RESEARCH | `research/notes/wave3/FINAL-COMPOSITION-RED-TEAM.md` |
| A | RESEARCH | `research/notes/wave3/HUMAN-USABILITY-REVIEW.md` |
| A | RESEARCH | `research/notes/wave3/INPUT-MANIFEST.json` |
| A | RESEARCH | `research/notes/wave3/INSTRUCTION-RECHECK.md` |
| A | RESEARCH | `research/notes/wave3/INVENTORY.md` |
| A | RESEARCH | `research/notes/wave3/PROFILE-VALIDATION.md` |
| A | RESEARCH | `research/notes/wave3/WAVE3-DECISION.md` |
| A | RESEARCH | `research/notes/wave3/WAVE3-SPEC.md` |
| A | RESEARCH | `research/notes/wave3/WAVE3-WORK-PLAN.md` |
| A | VALIDATION / TOOLING | `research/notes/wave3/validation/README.md` |
| A | VALIDATION / TOOLING | `research/notes/wave3/validation/assessment-redteam-results.json` |
| A | VALIDATION / TOOLING | `research/notes/wave3/validation/existing-catalog-validation.json` |
| A | VALIDATION / TOOLING | `research/notes/wave3/validation/finite-model-results.json` |
| A | VALIDATION / TOOLING | `research/notes/wave3/validation/phase0-snapshot.json` |
| A | VALIDATION / TOOLING | `research/notes/wave3/validation/regression-results.json` |
| A | VALIDATION / TOOLING | `research/notes/wave3/validation/wave3-validation.json` |
| M | RESEARCH | `research/sources.md` |

## Release-stage delta beyond entry

README.md and CONTRIBUTING.md receive the exact RELEASE_STATUS_METADATA deltas; docs/README.md receives navigation only. All entry-path classifications above remain applicable; no file is deleted or renamed. Additional paths below complete the candidate inventory.

| Category | Path |
|---|---|
| VERSION / RELEASE | `docs/releases/v0.2.md` |
| RESEARCH | `research/release-review/v0.2/ADVERSARIAL-REVIEW.md` |
| RESEARCH | `research/release-review/v0.2/DIFF-INVENTORY.md` |
| RESEARCH | `research/release-review/v0.2/FREEZE-INTEGRITY.md` |
| RESEARCH | `research/release-review/v0.2/INTERPRETATION-REVIEW.md` |
| RESEARCH | `research/release-review/v0.2/MERGE-DECISION.md` |
| RESEARCH | `research/release-review/v0.2/RELEASE-BASELINE.md` |
| RESEARCH | `research/release-review/v0.2/VALIDATION.md` |
| RESEARCH | `research/release-review/v0.2/release-metadata.json` |
| VALIDATION / TOOLING | `research/release-review/v0.2/validate_release.py` |
| RESEARCH | `research/release-review/v0.2/validation/catalog-render.log` |
| RESEARCH | `research/release-review/v0.2/validation/catalog.json` |
| RESEARCH | `research/release-review/v0.2/validation/catalog.log` |
| RESEARCH | `research/release-review/v0.2/validation/coverage.log` |
| RESEARCH | `research/release-review/v0.2/validation/dirty-input-guard.json` |
| RESEARCH | `research/release-review/v0.2/validation/examples.log` |
| RESEARCH | `research/release-review/v0.2/validation/finite.log` |
| RESEARCH | `research/release-review/v0.2/validation/freeze.log` |
| RESEARCH | `research/release-review/v0.2/validation/graph.log` |
| RESEARCH | `research/release-review/v0.2/validation/head-movement-guard.json` |
| RESEARCH | `research/release-review/v0.2/validation/mapping-raw.log` |
| RESEARCH | `research/release-review/v0.2/validation/mapping.json` |
| RESEARCH | `research/release-review/v0.2/validation/profiles.log` |
| RESEARCH | `research/release-review/v0.2/validation/release-integrity.json` |
| RESEARCH | `research/release-review/v0.2/validation/replay.log` |
| RESEARCH | `research/release-review/v0.2/validation/results.json` |
| RESEARCH | `research/release-review/v0.2/validation/scenarios.log` |
| RESEARCH | `research/release-review/v0.2/validation/traceability-render.log` |
| RESEARCH | `research/release-review/v0.2/validation/unit-assessment.log` |
| RESEARCH | `research/release-review/v0.2/validation/unit-composition.log` |
| RESEARCH | `research/release-review/v0.2/validation/unit-controls.log` |
| RESEARCH | `research/release-review/v0.2/validation/wave3.json` |
| RESEARCH | `research/release-review/v0.2/validation/wave3.log` |

Total base-to-final-report-candidate changed paths: **236**. Every non-entry path is listed above; no OTHER or unrelated checkout material is imported. Git integration is rechecked against the remote base at execution.
