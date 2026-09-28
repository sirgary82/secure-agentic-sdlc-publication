# Wave 3 input inventory

**Source commit:** `68bac1543911dcaafe782852d9f0bb1ae6857bb1`
**Manifest:** [`INPUT-MANIFEST.json`](INPUT-MANIFEST.json)
**Purpose:** mechanical composition of frozen contract requirements. This inventory describes catalog structure; it records no deployed implementation, evidence result, assessment, or security assurance.

## Verified catalog inventory

- Controls: **17**.
- Material predicates: **37**, identified within their controls by stable predicate IDs.
- Evidence procedures: **36**, each a normative procedure and acceptance rule, not a collected evidence artifact.
- Enforcement-point records: **37**. The frozen schema assigns no point-level normative IDs, so graph point handles are marked as generated structural IDs and retain their exact source pointers.
- Conditional dependency joins: **135** — 122 prerequisites and 13 supporting relationships.
- Joins are directed from the dependent control to the required/supporting control named by the index; preserve the exact `when` condition. Cycles and reciprocal joins are valid.

## Controls, owners and family associations

| Control | Domain | Accountable owner | Primary family | Additional families | Predicates | Evidence procedures |
|---|---|---|---|---|---:|---:|
| `SASDLC-CONFIG-001` | D4 | D4 effective workflow configuration and topology owner. | W1-C01 | — | 2 | 2 |
| `SASDLC-ASSURE-001` | D7 | D7 joined-assurance owner for the named workflow. | W1-C16 | — | 2 | 2 |
| `SASDLC-ACCEPT-001` | D7 | D7 material-transition acceptance owner. | W1-C12 | W1-C05, W1-C13 | 3 | 3 |
| `SASDLC-AUTH-001` | D2 | D2 task authorization owner. | W1-C03 | — | 2 | 2 |
| `SASDLC-DELEG-001` | D2 | D2 aggregate-admission owner for the named workflow. | W1-C04 | — | 3 | 3 |
| `SASDLC-EGRESS-001` | D5 | D5 network and actual-recipient enforcement owner. | W1-C07 | — | 2 | 2 |
| `SASDLC-EXEC-001` | D4 | D4 execution and consumer owner. | W1-C08 | W1-C09 | 2 | 2 |
| `SASDLC-REVOKE-001` | D8 | D8 response and recovery owner. | W1-C15 | — | 3 | 2 |
| `SASDLC-SUPPLY-001` | D6 | D6 component-admission owner. | W1-C10 | — | 2 | 2 |
| `SASDLC-EVID-001` | D8 | D8 evidence-policy and custody owner. | W1-C14 | — | 2 | 2 |
| `SASDLC-IDENTITY-001` | D2 | D2 identity issuer and verifier policy owner. | W1-C02 | — | 2 | 2 |
| `SASDLC-SECRET-001` | D2 | D2 credential and key custody owner for the named workflow. | W1-C02 | — | 2 | 2 |
| `SASDLC-DATA-001` | D1 | D1 data observation and context-trust policy owner. | W1-C06 | W1-C09 | 2 | 2 |
| `SASDLC-RETAIN-001` | D1 | D1 sensitive-data lifecycle owner. | W1-C06 | W1-C09 | 2 | 2 |
| `SASDLC-BUILD-001` | D6 | D6 build and release-lineage owner. | W1-C11 | W1-C05, W1-C13 | 2 | 2 |
| `SASDLC-VERIFY-001` | D7 | D7 verification-coverage and finding-disposition owner. | W1-C12 | W1-C05, W1-C13 | 2 | 2 |
| `SASDLC-VULN-001` | D8 | D8 vulnerability response and closure coordinator. | W1-C15 | W1-C10 | 2 | 2 |

The catalog uses 16 Wave 1 family IDs (`W1-C01` through `W1-C16`); they appear as primary and additional navigation associations. Association is not a normative applicability decision. The exact source relations and text are hash-pinned in the manifest.

## Preservation baseline

The following are source inputs and must remain byte-identical during Wave 3 composition work: the canonical framework (`FRAMEWORK.md`, `framework/**`); full schema, full control records and index; human catalog, family map, dependency graph and all 16 family documents; Wave 2 decision, derivation, evidence, adversarial and traceability records; assessment boundary and model notes; and selected Wave 1.5 architecture, authority, acceptance, execution-boundary, assurance, taxonomy, adversarial, and candidate-schema sources. `INPUT-MANIFEST.json` records SHA-256 and byte length for each listed file at the source commit.

Generated Wave 3 artifacts are excluded from this source manifest. Do not use generated graph coverage as a substitute for human semantic review, deployment-specific evidence, or assurance findings.

## Composition boundaries and ambiguity handling

- Copy exact control, predicate, evidence, and enforcement identifiers and preserve their full normative content without renaming or interpretation.
- Preserve every index join as a directed conditional relation with source and target control IDs, join kind, and verbatim condition. Do not topologically sort, flatten cycles, turn a prerequisite into an always-on fact, or infer transitive applicability.
- Keep the graph about required properties, decision owners, enforcers, and evidence procedures. It must not claim that any deployed component exists, is independent, passed a procedure, or enforces a boundary.
- Mark unresolved role/transition linkage as an interpretation question for Astra; only emit joins mechanically explicit in the source fields.
- Keep structural counts and referential checks separate from assurance or attack-evaluation results. No composition test result is recorded before root confirms the metadata-only catalog freeze.

## Hashed input groups

- `frozen_framework`: 7 files.
- `normative_catalog`: 22 files.
- `wave2_decision_derivation_evidence_adversarial_traceability`: 7 files.
- `assessment_boundary`: 2 files.
- `wave1_5_architecture_and_relevant_decisions`: 15 files.
