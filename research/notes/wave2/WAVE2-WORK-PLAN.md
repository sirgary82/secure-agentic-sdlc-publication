# Wave 2 catalog work plan

**Scope:** complete the normative catalog following human approval of the golden milestone. Architecture v0.1 remains frozen. This work does not authorize Wave 3, a release, website work or a commercial assessment implementation.

## Baselines and roles

- Frozen architecture: `7f57d0e39e3c3336e796558d5edc14c67f35941b`.
- Approved golden snapshot: `5fd34ad`; preserve the eight YAML records, reading copy, evidence, adversarial review, decision and regression artifacts.
- Astra decides property boundaries, difficult semantics, assurance distinctions and final acceptance. Sol derives and drafts properties. Luna retrieves and qualifies evidence and performs mechanical validation. A second Astra reviewer challenges boundaries and the completed catalog.
- The existing sixteen families are an inventory, not a control-count target. Preserve accepted IDs; record combinations and rejected candidates without reusing IDs.

## Dependency groups and review gates

1. Establish C01/C16 scope, effective policy and assurance-record contracts.
2. Complete C02/C03/C04 identity, credential custody, operation authority and aggregate delegation.
3. Complete C06/C07 data/context trust and recipient-aware communication.
4. Complete C08/C09/C10 execution, reused state and admitted materials.
5. Complete C11 build lineage, inputs and transfer.
6. Complete C05/C12/C13 source acceptance, verification and consequential use.
7. Consolidate C14/C15 evidence and effective withdrawal/recovery; integrate C16 across all families.
8. Run a bounded catalog-level red team, repair control-level defects, validate and record the completion decision.

Drafting order follows the approved plan. Evidence, acceptance, withdrawal and assurance contracts apply from the first dependent transition; later consolidation is not a deployment exemption. Shared contracts and review dependencies may be cyclic; runtime bootstrapping must start from protected administration and authentic witnesses.

For each group: existing primary evidence → candidate properties → Astra KEEP/SPLIT/COMBINE ruling → Sol draft → Astra hard review and bypass challenge → revision → Luna validation → Astra acceptance → logical commit. No valid YAML is accepted solely because it parses.

## Representation and separation

`controls/controls.yaml` will hold complete records in the unchanged frozen schema. The eight golden entries will remain structurally equal to their approved standalone records. Human-readable family documents and the catalog index will expose properties and assessment expectations without dumping every field.

A separate catalog index may record family membership, explanatory classification and typed dependency relationships. It cannot weaken normative applicability or invent new schema fields. Dependency conditions must identify the path or transition that requires them.

Human profile choices (losses, classifications, permitted autonomy, threat assumptions, resources and residual risk) remain distinct from reusable requirements. Actual identities, targets, settings, bounds, timestamps, observations, exceptions and results belong in future assessment instances. No deployment conformance is established by authoring the catalog.

## Validation and completion

Preserve original research and golden bytes. Validate strict YAML, frozen schema, IDs, predicate/evidence joins, registered source URLs, families, dependency references, readable coverage and internal links. Reuse historical regression fixtures without overwriting their results; add focused reusable failure cases where needed. Distinguish synthetic checks and constructed traces from runtime product evidence.

Complete only after all families have a disposition, all accepted controls have a primary owner and reading copy, traceability/evidence/dependency/adversarial records exist, assessment-boundary notes exist, checks pass and no catalog-level blocker remains. Architecture defects require an explicit proposal; they must not be silently repaired.

## Progress

- Approved golden snapshot validated and committed.
- Property derivation, independent boundary review and family evidence inventory in progress.
