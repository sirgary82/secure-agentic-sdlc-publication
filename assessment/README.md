# Assessment boundary

These notes describe requirements for future assessments. They do not implement an assessment service, scoring system, certification, or commercial methodology.

The [normative catalog](../controls/CONTROL-CATALOG.md) defines reusable security properties, enforcement contracts and evidence requirements. A human-approved profile selects the workflow scope, losses, classifications, permitted autonomy, threat assumptions and assurance expectations. The profile may narrow permitted reach and choose a proportionate assurance level, but cannot weaken an applicable control's L1 minimum or relabel a declared compromised actor as trusted to claim conformance. An assessment instance binds those requirements and decisions to actual systems and observations.

Keep these three layers distinct:

| Layer | Contains | Does not establish |
|---|---|---|
| Normative framework | Applicability, required property, owner role, enforcer contract, evidence procedure, failure and assurance requirements | That a particular deployment implements them |
| Human decision / profile | Consequence, sensitivity, permitted operations, target assurance, adversary, trusted base, resources and accepted residual risks | Permission to waive a required boundary while retaining its security claim |
| Assessment instance | Named systems/identities, settings, bounds, evidence, results, exceptions, timestamps and remediation | Universal safety beyond the assessed scope and assumptions |

Use [assessment model notes](ASSESSMENT-MODEL-NOTES.md) for the future record requirements. The architecture's [joined workflow record](../FRAMEWORK.md#architecture-and-assessment) remains the common scope; this is not another framework axis.

L1 already requires every boundary and witness needed for the scoped security property. L2 and L3 may impose additional engineering and operational burden. Humans judge proportionality using consequence, threat, sensitivity, autonomy, legal obligations, available resources and residual risk. Cost alone cannot make a failed boundary pass. No numeric security score or monetary estimate is assigned here.
