# Wave 3 instruction recheck

## Answer

The initial work was completed. Wave 3 includes the catalog freeze, composition model, profiles, human selection guide and assessment-instance work, as well as the attack program and final red team. No requested phase was skipped. This recheck found and corrected one additional assessment-validator omission; the initial completion did not establish that the draft tooling was defect-free.

The reposted instructions match [the saved specification](WAVE3-SPEC.md) after removing Markdown escaping, heading/separator formatting and whitespace. The continuation from Phase 5 was included in the work. Root reran the strict validator and inspected the substantive early artifacts; Sol independently reviewed Phases 0–5.

## Where the work is

The original project checkout remains on `viz-prototype` at Wave 2 commit `68bac15`. Wave 3 was completed separately on branch `wave3-composition` in the managed worktree. Looking only at the original checkout or its current branch will not show these additions. No merge, branch switch or push is part of this recheck.

## Phase-by-phase evidence

| Phase | Actual work and evidence | Initial commit |
|---|---|---|
| 0 — Freeze | [Catalog freeze](../../../controls/CATALOG-FREEZE.md), exact file/record hashes, separate architecture/catalog/release status; 17 normative records unchanged | `5258fdd` |
| 1 — Composition | [Security properties](../../../composition/security-properties.md), [trust boundaries](../../../composition/trust-boundaries.md), machine graph of 17 controls/37 predicates/135 conditional joins, 16 invariants and staged reciprocal dependencies | `5d6ba33` |
| 2 — Attack program | 25 multi-control traces covering all 24 specified classes; actual predicate/evidence joins and explicit residuals; six executable finite projections | `d34552f`, `069d5ad` |
| 3 — Profiles | [Four worked profiles](PROFILE-VALIDATION.md); 17 applicability decisions each, effective capability, human authority, level distinctions, evidence, conditional dependencies and cost/scope trade-offs | `4b47f59` |
| 4 — Assessment | [Schema and guide](../../../assessment/ASSESSMENT-GUIDE.md), four synthetic examples, typed authority/execution/state/evidence facts, all predicate and dependency decisions; no percentage scoring | `544ceee`, `3e9237d` |
| 5 — Human decisions | [Selection guide](../../../profiles/PROFILE-SELECTION-GUIDE.md) covers all ten questions and the complete context-to-profile path; insufficient budget narrows scope rather than waiving a boundary | `4b47f59` |
| 6 — Coverage | [Per-control composition coverage](../../../composition/CONTROL-COMPOSITION-COVERAGE.md), all eight requested questions, exact joins and dependency hubs without treating degree as importance | `4b47f59` |
| 7 — Common causes | [Seventeen shared roots](../../../composition/COMMON-CAUSE-FAILURES.md), affected controls, coupled failures and L1/L2/L3 assumptions | `5d6ba33` |
| 8 — Assessment agent | [Feasibility](../../../assessment/AGENTIC-ASSESSMENT-FEASIBILITY.md) and [assessor threat model](../../../assessment/ASSESSMENT-AGENT-THREAT-MODEL.md); authority, hostile input, evidence leakage, independent acceptance and revocation | `755a49e` |
| 9 — Usability | [Four-profile walkthrough](HUMAN-USABILITY-REVIEW.md), all requested architect questions, presentation recommendations separate from normative wording | `4b47f59` |
| 10 — Fresh red team | [Complete-corpus review](FINAL-COMPOSITION-RED-TEAM.md), false-acceptance findings, fixes, positive counterparts and executable replay | `5748d5f` |
| Decision and gates | [Final decision](WAVE3-DECISION.md), completion audit, strict integrity/reference/link/generation checks and explicit limits | `21f4ebf` |

Commit boundaries differ from the suggested sequence because some independent work ran in parallel. The fresh final review followed the assembled corpus.

## Additional finding from this recheck — F08

**Primary classification: ASSESSMENT_FAILURE in new draft assessment tooling.** A supported BUILD-absence fixture at `21f4ebf` continued to validate after an unexamined retained-state object or authority edge was added. Its `graph_path_refs` covered execution/data/network paths only. The representation already held state, grants and authority edges, but the absence/nonactivation validation join did not bind their inventory. This was a validation omission, not an unrepresentable fact or frozen normative gap.

The correction adds `graph_context_refs` for all declared retained-state IDs, authority edge IDs and grant IDs. A supported scope challenge must bind that inventory consistently through its owner decision, test, evidence and synthetic fixture. Existing `graph_path_refs` retains its execution/data/network meaning. Adding an unexamined object invalidates the old proof. Six negative combinations test both absence and dependency nonactivation against state, edge and grant additions; positive closed-scope fixtures still pass.

The assessment schema is new Wave 3 draft work. Frozen `controls/control-schema.yaml`, normative controls and architecture were not modified. No normative change proposal is required. The change is additive to history and does not erase the original findings or initial completion record.

## Verification and limits

The assessment suite now passes **52 tests**; together with the 12 catalog and 21 composition tests, the suite contains **85 tests**. The replay now contains 30 baseline/current/adaptive records. The strict Wave 3 validator checks all 12 groups, including frozen bytes, preserved research, references, all four examples, local links and deterministic generated views. Current machine results live in [validation](validation/).

The artifacts are substantive framework/model validation. The 25 full scenarios are constructed traces; six finite models execute selected aspects, not complete attacks against real products. Four profiles are target designs and their assessment examples preserve UNKNOWN facts. Usability was an editorial architect walkthrough, not a participant study. Fresh final review was completed substantively by Astra; root verified its saved corrections after a subagent usage limit interrupted the final verification turn. These limits remain explicit.

The Wave 3 decision remains **WAVE3_VALIDATION_COMPLETE**, with **READY_FOR_FRAMEWORK_V0.1_DRAFT** as the next-stage recommendation after this correction. No release or Wave 4 work has begun.
