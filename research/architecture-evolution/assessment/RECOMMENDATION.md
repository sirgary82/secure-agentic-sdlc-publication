# Architecture evolution recommendation

## Outcome

**KEEP_CURRENT**

Retain **Architecture v0.1** and **Normative Control Catalog v0.1**. The completed Wave 2, Wave 3 and explanatory mappings do not demonstrate a missing architectural concept, unowned security property or unsafe effect satisfying the applicable frozen requirements. The strongest extension candidates can currently be addressed more precisely and cheaply in assessment representation, validation and guidance.

This is a technical recommendation at source `8dbb3d66cb292b937f1c824d45258d7e5b66c632`, not human approval or a prohibition on governed successors. A future concrete counterexample or unrepresentable necessary scenario would reopen the decision.

## Findings that matter most

1. **AE-001: L3 contradiction.** The draft assessment validator accepts a supported CONFIG challenge with a required survivor also declared globally compromised. Whole-workflow support remains partial. The architecture already prohibits that contradiction.
2. **AE-002: authoring reference gap.** Comma-only predicate/evidence strings parse to empty sets and pass the authoring validator. The actual frozen catalog contains valid links and its freeze hashes reject mutation. No current normative record is affected.
3. **AE-003/004: better composition views.** Named workflow fault scenarios and stable conditional-join references would help assessors. The existing architecture already requires coherent supported combinations and staged bootstrap; a new domain, axis or universal simultaneous-failure requirement is not justified.
4. **AE-005/006: practical clarity.** Preserve the rich contracts while improving authoring/review views and explicitly separating future fencing from settlement of possible historical consumption.
5. **AE-007/008/009:** deployment facts already have a separate representation; no seventh/eighth-domain redesign is supported; actual deployment effectiveness and empirical usability remain untested.

[The register](FINDINGS.md) records nine distinct findings, including addressed and rejected ideas, with exact evidence, uncertainty and release consequences. [Options](OPTIONS.md) challenges architecture candidates against positive, adverse and boundary cases.

## Handoff to a separate decision-design task

Prepare these bounded packages, retaining a no-change option in each:

| Priority / package | Findings | Decision question and acceptance evidence |
|---|---|---|
| First — validator consistency | AE-001, AE-002 | Specify smallest checks over existing fields. Reproduce the adverse records, preserve valid counterpart behavior and all current examples, distinguish scope-specific fault alternatives, and show no normative or approved-index bytes change. A later authorized implementation must add regressions. |
| Next — L3 scenario view | AE-003 linked to AE-001 | Can a view over existing facts expose every affected prerequisite and surviving observer/enforcer under each named fault? Only propose a versioned assessment extension if a view cannot do so. Explicitly exclude unsupported fault combinations. |
| Next — authoring and reproducibility | AE-005 | Choose shared-object entry/rendering and a reproducible test environment. Pilot one ordinary and one L3 assessment task before removing any normative fields or claiming reduced human error. |
| Next — settlement explanation | AE-006 | Approve a decision table and worked lost-receipt example preserving committed charges. If canonical wording is to change, submit the separately governed clarification and decide component-version impact explicitly. |
| Deferred — format migration | AE-004 | Require a concrete consumer/interoperability need, exact equivalence mapping, preserved dependency conditions and historical hashes before typed normative-reference or join migration. |

Do not duplicate the separate assessment-instance format already supplied by Wave 3 (AE-007). Do not revive D3 or add an assurance/capability axis without a demonstrated missing property (AE-008). Deployment and reader pilots reduce AE-009 uncertainty; they are not prerequisite research for retaining the present architecture.

## Version and release recommendation

- **Next repository release:** provisionally v0.2/0.2.0 is compatible with retaining component v0.1. A later human decision chooses that label and release scope. This task neither bumps nor releases it.
- **Architecture:** no successor recommended by current evidence. Keep seven domains D1, D2, D4–D8; reserve D3; preserve A0–A3, cumulative L1–L3, iterative lifecycle, EEB, authority/history and predicate-specific acceptance.
- **Normative catalog:** no successor required; preserve all 17 control records. Any approved wording correction remains governed separately.
- **Normative schema/index:** no migration adopted. Retain `wave1.5-proposed` and `wave2-index-1` until a format decision is made.
- **Assessment tooling:** a validator revision is justified. AE-001's immediate check and AE-002's parsed-reference check do not require architecture or control changes. A scenario-aware assessment format may require a distinct format version and migration; preserve `wave3-assessment-instance-1` now.

## What may release and what may not be claimed

There is no demonstrated frozen architecture/catalog release blocker. A bounded research/framework draft may retain the baseline and clearly disclose the draft-tool limitations. **Do not claim that current validator success establishes L3 survivor consistency or complete authoring-reference integrity.** Either correct those checks through the next authorized task or require and disclose manual review for those facts.

Optional typed joins and ergonomic improvements can be deferred without changing the existing security obligations. Deferral never turns a missing substantive boundary, stale evidence or unknown route into support. No result here certifies a deployment, proves semantic safety, verifies provider internals or establishes empirical usability.

## Evidence and delivery

Fresh baseline checks pass: 85 regressions, 31 frozen snapshot checks, 12 strict Wave 3 groups, six finite models, 30 replay records, and the mapping checker at the exact source revision. The two targeted adverse probes expose the new limitations while positive/boundary counterparts confirm narrower checks work. See [VALIDATION](VALIDATION.md) for PASS/FAIL/NOT RUN distinctions.

No required input is missing for this conclusion. Unknown external deployment facts and human usability remain explicit limitations rather than hidden numerical confidence. All 251 input files are pinned and preserved. The other local Wave 2 branch contributes no missing commits; its committed work is already in the analyzed feature branch.

Use [HANDOFF.json](HANDOFF.json) from local branch `assessment/architecture-evolution-v0.2` in `${WORKTREE}`. The delivery commit is reported to the user after creation; reports intentionally identify the analyzed input revision rather than recursively embedding their own future hash. No push, merge, adoption, tag, public release or next-wave implementation is included.
