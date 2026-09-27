# Assurance — Architecture v0.1

**Status:** Architecture v0.1 — FROZEN. No organization or implementation receives a rating. Historical [D profiles](../research/notes/wave1.5/D-assurance-profiles.md) and the [decision](../research/notes/wave1.5/ARCHITECTURE-DECISION.md) define the approved basis and limitations.

## Cumulative levels for the same scoped security property

| Level | Meaning and material change |
|---|---|
| L1 Baseline | Credible conventional Secure SDLC for the assessed workflow, with every relied-on boundary and evidence dependency already mandatory. Hostile agent output and enabled untrusted execution cannot bypass the declared task, data, acceptance or effect limits under the named trusted base. |
| L2 Hardened | L1 plus materially reduced exposure, standing/ambient authority and shared state; stronger task/role compartments and coherently administered enforcement, revalidation and evidence correlation. |
| L3 High Assurance | L2 plus an explicit stronger compromise/failure model, supported by a maintained argument and deeper independent challenge. Identify which additional failures the limits survive, which roots remain trusted and what residual effects remain. |

L2 inherits L1; L3 inherits L2. Compare the same workflow claim, losses and consequence scope, recording changed adversary/trust assumptions. Not every dimension needs another mechanism at every level: stronger independent evidence can improve confidence in an unchanged boundary. Explain why each improvement matters.

## One applicability rule

Enabled capability, reachable paths, data, consequences and prerequisites determine applicability. Every boundary and evidence dependency relied upon for the claim is required already at L1. Conflicting independent level/capability optionality flags are rejected. Missing mandatory protection means restrict/disable the path or withhold the dependent claim; absence requires evidence. Stage tags and a lower capability label cannot waive a required property.

Release-producing scope requires authentic linkage of accepted source, actual output and relevant build/transfer identity and parameters at L1, plus consumer verification against protected expectations. Compiled outputs use build lineage; interpreted/configuration delivery uses authenticated content/transfer linkage without requiring a fictional compilation. Stronger closure or independent reproduction must address a named threat; provenance and reproducibility do not prove benign semantics.

## Protection and evidence remain distinct

A security property states outcome, losses, adversary, trusted base and residuals. Enforcement identifies protected decisions and transitions across every relevant path. Evidence identifies surviving observers, coverage, methods, binding, freshness and limits. Protection strength and confidence in that protection can improve separately; neither averages away a failed mandatory property. This record structure introduces no fourth axis or numeric score.

Acceptance requires independent authority, criteria, execution and observations for each material predicate. Exact identity/budget checks, bounded test/scan observations, fallible semantic judgment and business authority are distinct. Model diversity is not proof of statistical independence. Missing mandatory evidence blocks dependent acceptance; a signed false transcript remains inadequate.

The [schema](../controls/control-schema.yaml) records evidence requirements, not completed observations. Shape validation cannot establish semantic reference resolution, owner independence, actual coverage/applicability or evidence sufficiency. Outcomes retain satisfied, failed, unknown and authorized-exception distinctions; exceptions cannot waive a boundary required by the claim.

## Calibration and limits

The three worked profiles in [D](../research/notes/wave1.5/D-assurance-profiles.md) cover sensitive read/modify/test work without release rights, Restricted analysis/delivery, and autonomous PR creation with low-trust CI. They are constructed targets, not product tests. Revocation latency, supported atomicity, provider behavior, review effectiveness and numerical loss bounds need deployment evidence. L3 does not imply safety-critical accreditation or resistance to all trust roots failing together. No numeric equivalence to SLSA, ASVS, SAMM, OSPS or SSDF is asserted.
