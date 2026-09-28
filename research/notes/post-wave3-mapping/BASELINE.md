# Mapping baseline and entry decision

Inspected 2026-09-28, before authoring explanatory guides. **Entry gate: PASS.** This is a documentation baseline, not a new framework decision.

## Repository and isolation

Work uses the completed `wave3-composition` worktree at `${WORKTREE}`, revision `1217dc05e801ae241b07d955f3005c154e7ea34f`. It was clean at entry. The user's original checkout remains on `viz-prototype` at `68bac1543911dcaafe782852d9f0bb1ae6857bb1`; its untracked visualization Python/template files, cache and instruction directory are untouched. No branch switch, merge, push or publication is authorized here.

The pack's Wave 2 snapshot is superseded for this mapping by the accessible, completed Wave 3 branch of the same repository. No newer normative semantics are adopted. The original checkout alone would lack the required Wave 3 records; the completed worktree supplies them without changing that checkout.

## Frozen decisions and hashes

Architecture v0.1 was frozen at `7f57d0e`; [FRAMEWORK](../../../FRAMEWORK.md) and the [architecture definitions](../../../framework/domains.md) carry that status. Catalog v0.1 was frozen at `5258fdd43110ebb9a43c8e8e47e6bc58fb925f3c`, adopting approved source `68bac1543911dcaafe782852d9f0bb1ae6857bb1`. The [freeze manifest](../../../controls/catalog-freeze.yaml) pins twelve files and seventeen record hashes. Framework release remains NOT YET RELEASED. Representation fields `proposed` and `wave1.5-proposed` were intentionally retained; they do not reverse these approval decisions.

[baseline-hashes.json](baseline-hashes.json) independently records every tracked file at entry, including README, FRAMEWORK, all normative schemas, profiles and completed research. This stronger preservation scope catches any accidental historical or assessment rewrite. SHA-256 values for the manifest's frozen files:

| File | SHA-256 |
|---|---|
| `controls/controls.yaml` | `236b4aead887525ab0c7db77f7ff062a47950d00478b485501fd5d56ef038fee` |
| `controls/control-schema.yaml` | `63e04ff41cba4069eef264bd84272cab91ba01ae79a525fdab56688f8e2732af` |
| `controls/catalog-index.yaml` | `cd60ce01ea44c675dd6d077952bb8a18eff44f91d7684ad5c669d6442b24ab5e` |
| `controls/CONTROL-CATALOG.md` | `094f0957ed7819dad1a6940bd0614da7cd15c98c58a2627f134083039beb20d1` |
| `controls/CONTROL-FAMILY-MAP.md` | `1abac21fc265cc0745e2954ebc24b0ff870ddadcfcbbe0b754c858e8d0f98fb6` |
| `controls/CONTROL-DEPENDENCY-GRAPH.md` | `b85ce7c0970611b7222f9ef6f33cc287a0ac973eb8295d5bcf5f03e64b40017c` |
| `framework/assurance-levels.md` | `266decc2def042b43efb93cf100388b90ccb5f8089e3b5281ae42041ee5e446c` |
| `framework/capability-levels.md` | `6af4955eb078fe1d93707f57203e239a53274cfd4dc854e693988e78a389439b` |
| `framework/domains/README.md` | `f5777f0b1dbf411fa90db8ea8cea835aa0a35bf899efc57b5a78217a643f6198` |
| `framework/domains.md` | `aede41759ee2c33a4777ff4b77ba799961e19faf2336b43df3fb1c344b8adf19` |
| `framework/lifecycle.md` | `fc27c75b7b227b5d7b9861a67080048f9dc39c99dc3186e81e6d649a1e037e0c` |
| `framework/threat-model.md` | `99dc0b7fce5fe9b3be208fed5c1c8bdac60235ffbfa0a486fe622f1b73434be0` |

## Live Wave 3 decision and substantive reconciliation

[WAVE3-DECISION](../wave3/WAVE3-DECISION.md), at the entry revision, says **WAVE3_VALIDATION_COMPLETE**. The [final composition review](../wave3/FINAL-COMPOSITION-RED-TEAM.md), [instruction recheck](../wave3/INSTRUCTION-RECHECK.md), persisted completion/validation records and [common-cause analysis](../../../composition/COMMON-CAUSE-FAILURES.md) support that bounded decision. Eight finding groups concerned false acceptance by the new assessment validator; corrections are recorded, including F08's retained-state/authority/grant joins in the entry commit. Earlier counts of 51 assessment tests and 27 replay records are historical; the recheck and live decision give 52 and 30. There is no outstanding frozen architecture, catalog or schema defect proposal in the live records. The proposal directories contain process guidance only; no architecture-proposal directory exists.

Twenty-five scenarios are constructed traces, not demonstrated product exploits. Six finite models execute selected aspects; they do not execute whole real-product scenarios. Provider opacity, actual route completeness, semantic review, owner competence and independent roots remain evidence limits, not assumed facts. They do not block truthful explanatory mappings. No vendor or deployment conformance is asserted.

Fresh read-only execution of `PYTHONDONTWRITEBYTECODE=1 python composition/validation/validate_wave3.py --require-complete --output /tmp/mapping-entry-validation.json` passed all twelve checks; [entry-validation.json](entry-validation.json) preserves the result. This corroborates integrity and structural completion; the substantive reading above establishes why the status is not contradicted by an open blocker.

## Catalog inventory

17 normative controls, 16 historical families; seven peer domains D1, D2, D4–D8, with D3 retired/reserved. [Catalog YAML](../../../controls/controls.yaml) is authoritative; its human rendering and conditional index remain views.

- `SASDLC-CONFIG-001` — Apply only the protected effective workflow configuration (D4).
- `SASDLC-ASSURE-001` — Maintain a scoped joined assurance claim and invalidate it when facts change (D7).
- `SASDLC-ACCEPT-001` — Independently accept each material transition on relevant evidence (D7).
- `SASDLC-AUTH-001` — Authorize each resolved operation through its actual effect route (D2).
- `SASDLC-DELEG-001` — Bound delegated authority and aggregate resource admission (D2).
- `SASDLC-EGRESS-001` — Enforce data release to actual recipients across routes (D5).
- `SASDLC-EXEC-001` — Constrain the effective execution boundary (D4).
- `SASDLC-REVOKE-001` — Establish effective cessation and trusted restoration (D8).
- `SASDLC-SUPPLY-001` — Bind admitted components to actual loaded material (D6).
- `SASDLC-EVID-001` — Preserve trustworthy decision and actual-effect evidence (D8).
- `SASDLC-IDENTITY-001` — Authenticate the actual human, workload and service principal at each trust boundary (D2).
- `SASDLC-SECRET-001` — Keep privileged credentials and keys in protected operation-bound custody (D2).
- `SASDLC-DATA-001` — Admit only policy-permitted data and context to the actual observer (D1).
- `SASDLC-RETAIN-001` — Enforce bounded access and lifetime for sensitive task data and copies (D1).
- `SASDLC-BUILD-001` — Bind accepted source and material inputs to actual release output and transfer (D6).
- `SASDLC-VERIFY-001` — Derive verification coverage from scoped security requirements and threats (D7).
- `SASDLC-VULN-001` — Resolve credible vulnerability and compromise reports against actual affected scope (D8).

## Supporting material and status

| Material | Location | Status and limits |
|---|---|---|
| Human catalog and conditional joins | [catalog](../../../controls/CONTROL-CATALOG.md), [index](../../../controls/catalog-index.yaml), [dependency view](../../../controls/CONTROL-DEPENDENCY-GRAPH.md) | Frozen requirements and derived navigation; 135 reciprocal staged joins, not a DAG |
| Profile decisions | [selection guide](../../../profiles/PROFILE-SELECTION-GUIDE.md), [standard L1](../../../profiles/standard-enterprise-l1.md), [hardened L2](../../../profiles/hardened-enterprise-l2.md), [product L3](../../../profiles/high-security-product-l3.md), [local L2](../../../profiles/local-isolated-development.md) | Four constructed targets; no deployment certification |
| Assessment | [guide](../../../assessment/ASSESSMENT-GUIDE.md), [schema](../../../assessment/assessment-schema.yaml), [standard example](../../../assessment/examples/standard-enterprise-l1.yaml) | Four synthetic instances; narrowly supported finite identity predicate, broader target outcomes partial/unknown |
| Composition | [coverage](../../../composition/CONTROL-COMPOSITION-COVERAGE.md), [invariants](../../../composition/composition-invariants.md), [validation](../wave3/COMPOSITION-VALIDATION.md) | All 17 controls exercised; no demonstrated frozen defect |
| Common causes | [17 shared roots](../../../composition/COMMON-CAUSE-FAILURES.md) | Actual root independence remains a deployment fact |
| Usability | [review](../wave3/HUMAN-USABILITY-REVIEW.md) | Editorial desk review, not a reader study |

## Bounded work plan

1. Refresh the official twelve-play inventory, relevant product documentation and SSDF publication; retain locators and source limits.
2. Add the three explanatory views, shared walkthrough, reverse index, source register and reading entry. Use new `docs/README.md` for unfrozen navigation; existing frozen entry pages stay untouched.
3. Check source fidelity, bidirectional references, all required coverage, ten misinterpretations and three desk reader journeys. Compare all baseline hashes and rerun the existing read-only integrity check.
4. Record the bounded mapping decision and stop with local uncommitted documentation for review. No implementation, framework release or broader wave begins.
