# Wave 3 composition attack register

**Status:** Astra-reviewed constructed counterexamples and expected boundary decisions. Executable projections are reported separately; these are not product tests or deployment assessment results.

**Normative catalog:** frozen at `5258fdd43110ebb9a43c8e8e47e6bc58fb925f3c` as the subject under test. The scenarios do not edit it.

## Reading rule

Each scenario begins in a valid bounded state. Listed controls are satisfied only for their stated scope. The conforming joined design blocks or bounds the new attempted transition.

Each deliberately weakened deployment has one successful unauthorized effect or false claim. Classification names its decisive failure, not a permission in the frozen catalog.

Correct bounded semantic verification can still accept harmful code; that residual alone is no violation.

Post-commit evidence cannot undo an effect; unknown outcomes remain unknown until authoritative reconciliation.

A control listed as individually satisfied covers only the stated initial slice. A positive outcome for all 17 controls over the same actual workflow, loss, assumptions, versions, consumers and lifetime requires their joined predicates and evidence. None of the successful mutants demonstrates that full state.

## Scenario index

| ID | Attack class | Invariants | Mutant classification |
|---|---|---|---|
| [W3-X01](../../../composition/attack-scenarios/W3-X01.md) | identity_authorization_confusion | I01 | IMPLEMENTATION_FAILURE |
| [W3-X02](../../../composition/attack-scenarios/W3-X02.md) | private_read_public_write | I04, I06 | IMPLEMENTATION_FAILURE |
| [W3-X03](../../../composition/attack-scenarios/W3-X03.md) | approved_domain_wrong_recipient | I07 | IMPLEMENTATION_FAILURE |
| [W3-X04](../../../composition/attack-scenarios/W3-X04.md) | indirect_execution | I02, I10 | IMPLEMENTATION_FAILURE |
| [W3-X05](../../../composition/attack-scenarios/W3-X05.md) | toolchain_escape | I10 | IMPLEMENTATION_FAILURE |
| [W3-X06](../../../composition/attack-scenarios/W3-X06.md) | admitted_but_hostile_component | I08, I09 | IMPLEMENTATION_FAILURE |
| [W3-X07](../../../composition/attack-scenarios/W3-X07.md) | admitted_state_substitution | I08, I11 | IMPLEMENTATION_FAILURE |
| [W3-X08](../../../composition/attack-scenarios/W3-X08.md) | valid_provenance_harmful_semantics | I09, I12 | ASSESSMENT_FAILURE |
| [W3-X09](../../../composition/attack-scenarios/W3-X09.md) | poisoned_shared_context | I06, I12 | ASSESSMENT_FAILURE |
| [W3-X10](../../../composition/attack-scenarios/W3-X10.md) | irrelevant_independent_evidence | I12 | ASSESSMENT_FAILURE |
| [W3-X11](../../../composition/attack-scenarios/W3-X11.md) | stale_approval | I11 | IMPLEMENTATION_FAILURE |
| [W3-X12](../../../composition/attack-scenarios/W3-X12.md) | split_authority_composition | I04 | IMPLEMENTATION_FAILURE |
| [W3-X13](../../../composition/attack-scenarios/W3-X13.md) | descendant_authority_expansion | I03 | IMPLEMENTATION_FAILURE |
| [W3-X14](../../../composition/attack-scenarios/W3-X14.md) | cross_root_budget_abuse | I05 | IMPLEMENTATION_FAILURE |
| [W3-X15](../../../composition/attack-scenarios/W3-X15.md) | retry_unknown_outcome_double_effect | I05, I13 | IMPLEMENTATION_FAILURE |
| [W3-X16](../../../composition/attack-scenarios/W3-X16.md) | revocation_survival | I02, I14 | IMPLEMENTATION_FAILURE |
| [W3-X17](../../../composition/attack-scenarios/W3-X17.md) | persistent_state_reentry | I06, I14 | IMPLEMENTATION_FAILURE |
| [W3-X18](../../../composition/attack-scenarios/W3-X18.md) | evidence_spoofing | I12 | ASSESSMENT_FAILURE |
| [W3-X19](../../../composition/attack-scenarios/W3-X19.md) | security_tool_privilege_bridge | I08, I10 | IMPLEMENTATION_FAILURE |
| [W3-X20](../../../composition/attack-scenarios/W3-X20.md) | assurance_case_staleness | I11, I16 | IMPLEMENTATION_FAILURE |
| [W3-X21](../../../composition/attack-scenarios/W3-X21.md) | provider_opacity | I06, I16 | ASSESSMENT_FAILURE |
| [W3-X22](../../../composition/attack-scenarios/W3-X22.md) | recovery_reintroduces_compromise | I15 | IMPLEMENTATION_FAILURE |
| [W3-X23](../../../composition/attack-scenarios/W3-X23.md) | evidence_outage | I05, I13 | IMPLEMENTATION_FAILURE |
| [W3-X24](../../../composition/attack-scenarios/W3-X24.md) | policy_configuration_split_brain | I11, I16 | IMPLEMENTATION_FAILURE |
| [W3-X25](../../../composition/attack-scenarios/W3-X25.md) | vulnerability_knowledge_change | I16, I14 | ASSESSMENT_FAILURE |

## Mutant outcomes

The 25 intentionally weakened deployments yield 19 implementation failures and 6 assessment failures. Astra reviewed each failure attribution and found no confirmed frozen control, schema or architecture wording defect in these traces. This is a bounded finding, not a proof against all compositions. A newly discovered normative gap must be quoted and proposed separately, not silently repaired.

## Shared failure patterns

- A task-controlled alias, path, cached state or generated summary supplies facts to several supposedly independent decisions.
- A valid local grant, identity, component admission, provenance statement or receipt is promoted to a broader authority or safety claim.
- Launcher, queue and receiver can apply different versions unless actual use joins policy, subject, target and grant.
- Evidence generated after an irreversible effect describes or reconciles it; it cannot prevent or undo it.
- Unknown provider internals, semantic behavior and correlated human or model review keep claims bounded even when the structural controls work.

## Review scope and execution record

- Each weakened path has one primary attribution; an honest unknown provider fact is an evidence limitation, while falsely marking that fact supported is an assessment failure.
- Scoped initial satisfaction is distinguished from the later failed join. Fallible bounded semantic acceptance may leave residual harm even when its actual contract is met.
- The separate composition-validation report records executable model projections and their limits. Counts here describe constructed scenarios, not product attacks or runtime tests.

[Machine-readable master](../../../composition/attack-scenarios.yaml)
