# Architecture evolution assessment baseline

Assessment date: 2026-09-28. This is evidence preparation for a separate decision-design task. It adopts no proposal and authorizes no release. All clause references in this package refer to the source revision below, not to a future report commit.

## Refs and isolation

| Item | Observed value |
|---|---|
| Repository / fetched origin | https://github.com/sirgary82/secure-agentic-sdlc.git |
| Source branch | `feat/wave2-wave3-review` |
| Actual fetched source commit | `8dbb3d66cb292b937f1c824d45258d7e5b66c632` |
| Selected source tree | `bdebec22592e024ae055b3724f26e858f4718f6a` |
| Fetched main / merge base | `7f57d0e39e3c3336e796558d5edc14c67f35941b` |
| Architecture freeze | `7f57d0e39e3c3336e796558d5edc14c67f35941b` |
| Approved Wave 2 source | `68bac1543911dcaafe782852d9f0bb1ae6857bb1` |
| Catalog freeze | `5258fdd43110ebb9a43c8e8e47e6bc58fb925f3c` |
| Wave 3 instruction recheck | `1217dc05e801ae241b07d955f3005c154e7ea34f` |
| Assessment branch | `assessment/architecture-evolution-v0.2` |
| Assessment worktree | `${WORKTREE}` |

The remote was fetched, rather than treating the supplied old revision as current. It happens still to match that revision. There is no successor ambiguity. The source is 22 commits ahead of main, with 172 changed paths. This work starts a new local branch from that source; it does not push or merge.

### The other Wave 2 checkout

`${WORKSPACE}` is another checkout of the same Git repository, on `wave2-control-catalog` at `68bac1543911dcaafe782852d9f0bb1ae6857bb1`. The source feature contains that commit: `git merge-base --is-ancestor wave2-control-catalog 8dbb3d6` succeeds and `git rev-list --count 8dbb3d6..wave2-control-catalog` returns **0**. Thus all its committed Wave 2 work is included already. No second merge or duplicate import is warranted.

Its untracked graph visualization files (`controls/validation/explorer.template.html`, `render_graph.py`, `test_render_graph.py`), Python cache and `sasdlc-post-wave3-instructions/` were preserved. They are not missing committed Wave 2 normative work. The current task prohibits adopting unrelated implementation. No additional separate SASDLC repository was found in the parent project directory.

## Authority and versions

| Layer | Source of authority / current status | Views and limits |
|---|---|---|
| Constitution and governance | [FRAMEWORK](../../../FRAMEWORK.md), [CONTRIBUTING](../../../CONTRIBUTING.md), canonical [framework definitions](../../../framework/domains.md) | Architecture v0.1 **FROZEN**. Seven domains D1, D2, D4–D8; D3 reserved. Explicit architecture decision required for a successor. |
| Normative catalog | [controls.yaml](../../../controls/controls.yaml), [freeze record](../../../controls/CATALOG-FREEZE.md), [hash manifest](../../../controls/catalog-freeze.yaml) | Catalog v0.1 **FROZEN**, 17 records; [human catalog](../../../controls/CONTROL-CATALOG.md) and family views are projections. Human approval is required for normative corrections. |
| Normative format | [control-schema.yaml](../../../controls/control-schema.yaml) | Retained `wave1.5-proposed` format, records `status: proposed`; these historical identifiers do not reverse the separate catalog freeze. |
| Approved dependency records | [catalog-index.yaml](../../../controls/catalog-index.yaml), `wave2-index-1` | 135 conditional joins, with prerequisite/supporting kinds. Index guides composition and cannot override normative applicability. Preserve it with the baseline. |
| Derived composition | [graph](../../../composition/control-graph.yaml), invariants, attacks, coverage | `wave3-composition-draft-1`; 37 predicates, 16 invariants, 25 constructed scenarios. Reciprocal staged joins form one strongly connected component. |
| Deployment assessment | [schema](../../../assessment/assessment-schema.yaml), [guide](../../../assessment/ASSESSMENT-GUIDE.md), examples and validator | `wave3-assessment-instance-1`, draft assessment machinery. Four synthetic instances; none establishes a complete deployed workflow. |
| Human profiles and mapping | [selection guide](../../../profiles/PROFILE-SELECTION-GUIDE.md), [explanatory guide](../../../docs/explanatory/README.md) | Choices and interpretations, not new normative obligations or conformity results. |
| Repository release | README and freeze records | **NOT_YET_RELEASED**. Proposed next repository version v0.2/0.2.0 needs a later decision; component versions need not match it. |

The Wave 1.5 [architecture decision](../../notes/wave1.5/ARCHITECTURE-DECISION.md) is historical approval provenance; the canonical files govern now. The [Wave 2 decision](../../notes/wave2/WAVE2-DECISION.md) records approval for freeze; Phase 0 subsequently froze it. The [Wave 3 decision](../../notes/wave3/WAVE3-DECISION.md) remains `WAVE3_VALIDATION_COMPLETE`. Its original no-demonstrated-frozen-defect conclusion is supported by this assessment; new draft-tool defects are recorded separately.

The original [completion audit](../../notes/wave3/COMPLETION-AUDIT.md) retains older 84-test/27-replay figures. The later [instruction recheck](../../notes/wave3/INSTRUCTION-RECHECK.md) and live decision record 85/30 after F08. Historical delivery statements about an uncommitted worktree or no push describe their milestone, not current branch state. The subsequent mapping commit is present.

## Inventory and required material

The [path inventory](feature-inventory.json) exhaustively classifies the 172 feature-versus-main changes: 4 normative catalog/index/freeze paths, 3 status/governance files, 35 assessment/validation implementation paths, 46 generated views, 22 composition/profile/explanatory paths, and 62 research/provenance/historical-golden paths. These are primary buckets; a generator is implementation even if its output is a view. Architecture definition files and the normative control schema have no diff from main. Main's formerly empty catalog is populated by the approved Wave 2 work.

Reviewed inputs include the canonical definitions and all 17 control records; family/catalog/dependency views; both schema reviews; Wave 2 derivation, evidence, adversarial and traceability records; Wave 3 decision, audit, recheck and final red team; graph, all scenario records and common causes; four profiles, assessment schema, guide, examples, feasibility and assessor threat model; Traditional SDLC, Anthropic and Human-vs-Agent mappings, reverse index, walkthrough, source register and mapping decision. Generated large records were parsed and checked against their sources, with semantic inspection focused on the joins under challenge. Historical decision packages supply provenance, not an alternative authority.

[Input hashes](input-hashes.json) pin all **251** pre-existing tracked files, including historical and generated material. The handoff separately identifies the material assessment subset and review modes. Hash coverage is not a claim of empirical testing or line-by-line semantic review of every historical artifact.

No required substantive input is missing. `research/change-proposals/control/` and `schema/` contain guidance only; no pending proposal payload exists. No `research/architecture-change-proposals/` directory exists because no such proposal was recorded. Rejected/deferred ideas are in the Wave 1.5 taxonomy decision and both Wave 2 schema reviews. Absence of a proposal directory is not an architecture defect.

There is no tracked CI workflow or dependency lock/install manifest. Current validators require Python, PyYAML and jsonschema; exact executed versions are recorded in validation logs. This is a reproducibility/packaging opportunity, not evidence of a missing security boundary.

## Method and division of work

1. Establish fetched refs, frozen authority, content and preservation hashes.
2. Compare candidate improvements with the strongest current requirements and prior resolutions.
3. Run existing checks and isolated positive/adverse/boundary probes; distinguish tool acceptance from security support.
4. Reconcile findings, options and separate component/repository decisions.
5. Validate links, handoff, input integrity and intended output scope; commit locally.

Luna inventoried history, versions and tools. Sol analyzed representation, assessed L3 joins and produced an isolated counterexample. Astra separately challenged settlement, L3 common causes and bootstrap; lead Astra reproduced the probes and made the recommendation. Agreement between models is not independent operational evidence. The reproducible counterexamples and cited clauses carry the conclusions.

No external research expansion was necessary: the questions concern this exact specification and its executable tools. Existing primary-source mappings were inspected as dated research evidence; their URLs were not freshly fetched and no new product/version claim is made. External content and fixtures were treated as reference data.
