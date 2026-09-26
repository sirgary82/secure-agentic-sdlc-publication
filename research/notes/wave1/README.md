# Wave 1 research record

The sections below preserve the original Wave 1 record. For the current proposal and its evidence, see [Post-reconciliation completion and current research proposal](#post-reconciliation-completion-and-current-research-proposal).

## Scope and status

Execute the six bootstrap assignments independently, then reconcile them in `SYNTHESIS.md`. Stop after synthesis and `OPEN-QUESTIONS.md`; domain/control drafting is outside this run.

The initial directory was a bootstrap file tree with an empty `.git` directory and no Git history. Git was initialized locally for the requested incremental research record. The first commit preserves the supplied bootstrap and this protocol. No prior history was rewritten.

## Method

- Evidence cutoff: 2026-09-26. Access dates record when sources were inspected; later source content is not evidence for this cutoff.
- A–F receive the same user request and original bootstrap. They may read the assignments but may not read another workstream's conclusions before submitting their own.
- The environment permits three concurrent researchers alongside the coordinator; six independent contexts are scheduled as slots become available.
- Each workstream owns one report and one source-register fragment under `sources/`. The coordinator integrates shared outputs after the independent reports are complete.
- Separate FACT, INFERENCE, RECOMMENDATION and OPEN QUESTION. Record whether sources are standards, official product documentation, original disclosures, studies or commentary.
- A primary-source claim requires inspection of the underlying source. Search snippets and inaccessible documents are not verified primary evidence. Unknown publication dates, versions, affected populations and incident status stay explicit.
- Source IDs are namespaced by workstream (for example A-S01). Repeated URLs retain these IDs to preserve provenance; the consolidated register records overlap.
- Candidate controls remain research proposals. Each must identify threat, property, enforcement, agent ability to alter/bypass it, verification, assurance and capability applicability, lifecycle, prerequisites, and boundary strength.
- Synthesis may compare reports, reject weak candidates and recommend structural changes. The constitution, taxonomy, levels and schema remain unchanged pending a later adoption decision.
- Contradictions and negative results are preserved. No domain chapters or approved control catalog are produced.

## Workstream outputs

| Workstream | Report |
|---|---|
| A — Existing security frameworks | `A-existing-frameworks.md` |
| B — Frontier/platform practices | `B-frontier-practices.md` |
| C — Incidents and failure modes | `C-incidents-failures.md` |
| D — Conventional secure SDLC | `D-secure-sdlc-baseline.md` |
| E — High assurance | `E-high-assurance.md` |
| F — Framework red team | `F-framework-red-team.md` |

Integration: [source register](../../sources.md), [related work](../../../mappings/related-work.md), [synthesis](SYNTHESIS.md), [open questions](OPEN-QUESTIONS.md), and the completion/verification record below.

## Bootstrap fingerprints

SHA-256 before research. These fingerprints distinguish the supplied hypotheses from later proposals. `mappings/related-work.md` is intentionally expanded in integration; the other files are retained.

| File | SHA-256 |
|---|---|
| `README.md` | `214c3fc9afbf420a08c1510f7a01bbda723aaba98132993d2651638a299f97d7` |
| `FRAMEWORK.md` | `46422e6c2897c73f254912e003613bdc1c5a8b15f375f1430eb5a7c96b618860` |
| `CONTRIBUTING.md` | `b24855348c0f52958152a9edcdd71feebe6e11ef5375222c9b6ab57c91c2d88b` |
| `framework/assurance-levels.md` | `f44d18b0c9e9801de2ec03590a998673c6d47310f3d0455f3085b0ebf371726b` |
| `framework/capability-levels.md` | `a325437fb72adacbf7c2563690e62c381ce4bbc55a0b62c1bdc17e987038f958` |
| `framework/domains/README.md` | `f5777f0b1dbf411fa90db8ea8cea835aa0a35bf899efc57b5a78217a643f6198` |
| `framework/domains.md` | `2a157bb716cb4f7d34e8741e1868cd82192deba24e9b54562edacd1614e0a83a` |
| `framework/lifecycle.md` | `4672ecdb6380411c5ecf75f65a7ecdcdc6c62a28d26f6e1986c3b16eabbc44a0` |
| `framework/threat-model.md` | `ff80e07e2363e064303564caa58e795c44bc09cf61bf784c0be54eca101cb787` |
| `research/README.md` | `828cfb5d53c732f844c15e96a49ba04ddd6a2f144bd8decdabe9b2b9f6c70549` |
| `research/agents/01-existing-frameworks.md` | `14b113d1a67f802e99b7842e427fd235e8f53fe5e2d606a06c2ec4b274d9d930` |
| `research/agents/02-frontier-platform-practices.md` | `84946378a98387f7e8a066c6fd6636b73e1e1f516115cbeb8433db47a1c2f40b` |
| `research/agents/03-incidents-failures.md` | `51f07024dc2e9cfdaa16d2335b7a8b036c775cb2739f95347e142185ef8132e2` |
| `research/agents/04-traditional-secure-sdlc.md` | `24f72344016e64d5ab100ced27818c6cb4ed206679fd06cf35914cc0b2c6d727` |
| `research/agents/05-high-assurance.md` | `5e9f30a709b60c21ba0979f5c4887d108953dc7c7a18f4d1a55ef57f6e50db1e` |
| `research/agents/06-red-team-framework.md` | `016b7a47ce9ec25504dc6370b63f31915dfaf52f2767396b2a9b50711e97bd84` |
| `research/agents/07-synthesis-after-wave1.md` | `3c829e161559fe4ce5bcb9958edaf97be3b7a9b2589f9d39e7b5fd0581df2090` |
| `controls/control-schema.yaml` | `997bd58f9ca27dc84be1b755f540ee50fdf9ce57b6c4f4e913989fb77f11c7b1` |
| `controls/controls.yaml` | `0a6a7d8e15f882608ef1184af4f7edbf06adefcec6516f0f964c3afb6c4a042e` |
| `mappings/related-work.md` | `5b43933ef3b23c72e660ebbbf9680a4936f1bd7d25c9d44ded4d3be529c4c945` |

## Independent-analysis completion gate

All six independent reports were completed before the synthesis assignment was dispatched on 2026-09-26 UTC. Three researcher slots were reused with fresh contexts for D, E and F. No prior workstream conclusions were supplied to those researchers. B completed a bounded additional reading of the remaining Anthropic playbook text before synthesis; its independent conclusions were unchanged.

The following hashes identify the report inputs at synthesis dispatch. Source metadata may receive separately recorded audit corrections; the original report decisions remain preserved in Git.

| Report | SHA-256 at synthesis dispatch |
|---|---|
| [A-existing-frameworks.md](A-existing-frameworks.md) | `6f4944d869c729363b4a6b2f4eb440bbe9a5ae0b2ee2f2b5eea9e39594cc7210` |
| [B-frontier-practices.md](B-frontier-practices.md) | `573f3666e22be887b9f58e08fb01f452016988ed97d16cf7e5d410ba1c831f79` |
| [C-incidents-failures.md](C-incidents-failures.md) | `84b666b6454460634b03539977f7693be786dc4b0f1cb7e12219eb171034c317` |
| [D-secure-sdlc-baseline.md](D-secure-sdlc-baseline.md) | `168e6161066a21d0ae0ad149276ea0b04db29dd01b8589a6138a0a925d4bca0d` |
| [E-high-assurance.md](E-high-assurance.md) | `ab28e09353c74df1f978d7112e14b26f0449436193c613f45de5c2574dcd26c4` |
| [F-framework-red-team.md](F-framework-red-team.md) | `344781b0b91e357d5305225f6309243ac09797305b88ace4da93c5f0b65dfb01` |

## Post-completion source review

[REVIEW.md](REVIEW.md) records fourteen risk-selected primary-source claim checks. After synthesis dispatch, C-09 received one additional primary-source citation supporting its already-attributed impact statement; its wording and conclusions were unchanged. C-S18/C-S19 received package-specific Nx timing qualifications. The hashes above intentionally identify the earlier synthesis inputs; Git and the review record preserve these provenance repairs. F corrected its RFC bibliography during its own final checks before commitment. No independent workstream conclusion was removed or rewritten to fit synthesis.

## Original Wave 1 completion and verification

Wave 1 is complete. The synthesis retains all eight foundational principles, proposes revisions to the eight-domain index, and groups all 50 original candidate controls into 16 traceable families. Every family answers the ten control-quality questions. Eight bounded Wave 1.5 packages identify the decisions and evidence still needed; Q1–Q5 are required gates before domain/control drafting. Those packages have not been executed.

Final repository checks found no missing outputs, unresolved source IDs, broken local file-link targets, internal tool citation tokens, or whitespace errors. All 19 protected bootstrap fingerprints remain unchanged. The 115 registered source records preserve repeated references; they do not represent 115 independent studies. The separate source review sampled 14 claim groups. These checks verify the research artifacts and provenance structure, not the operation of any security control. No runtime tests or attack experiments were performed.

### Files created or changed

The initial commit records the supplied bootstrap. Research then added the following 17 files and expanded one existing file:

| Status | Repository file |
|---|---|
| Created | [research/notes/wave1/README.md](README.md) |
| Created | [research/notes/wave1/A-existing-frameworks.md](A-existing-frameworks.md) |
| Created | [research/notes/wave1/B-frontier-practices.md](B-frontier-practices.md) |
| Created | [research/notes/wave1/C-incidents-failures.md](C-incidents-failures.md) |
| Created | [research/notes/wave1/D-secure-sdlc-baseline.md](D-secure-sdlc-baseline.md) |
| Created | [research/notes/wave1/E-high-assurance.md](E-high-assurance.md) |
| Created | [research/notes/wave1/F-framework-red-team.md](F-framework-red-team.md) |
| Created | [research/notes/wave1/sources/A-sources.md](sources/A-sources.md) |
| Created | [research/notes/wave1/sources/B-sources.md](sources/B-sources.md) |
| Created | [research/notes/wave1/sources/C-sources.md](sources/C-sources.md) |
| Created | [research/notes/wave1/sources/D-sources.md](sources/D-sources.md) |
| Created | [research/notes/wave1/sources/E-sources.md](sources/E-sources.md) |
| Created | [research/notes/wave1/sources/F-sources.md](sources/F-sources.md) |
| Created | [research/notes/wave1/REVIEW.md](REVIEW.md) |
| Created | [research/notes/wave1/SYNTHESIS.md](SYNTHESIS.md) |
| Created | [research/notes/wave1/OPEN-QUESTIONS.md](OPEN-QUESTIONS.md) |
| Created | [research/sources.md](../../sources.md) |
| Expanded | [mappings/related-work.md](../../../mappings/related-work.md) |


## Post-reconciliation completion and current research proposal

**Status:** the earlier completion and manifest sections above describe the original independent Wave 1 and pre-pack synthesis. The current [SYNTHESIS.md](SYNTHESIS.md) and [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md) now incorporate the prior evidence pack, verified I/L/P findings, [Evidence Reconciliation](EVIDENCE-RECONCILIATION.md), and [F2 post-reconciliation red team](F2-post-reconciliation-red-team.md). The pre-pack proposal at `701eff4` is preserved in history and was treated as a hypothesis. Evidence cutoff remains **2026-09-26 UTC**.

**Method and preservation:** the pack was read README → SOURCE-REGISTER → PRIOR-SYNTHESIS → all six topic files; all six original reports, core framework and completed reconciliation/F2 inputs were read. Decisions use primary-source scope, enforcement, objective tests and simpler equivalent architecture, not author votes. Original A–F reports/source fragments, the imported pack and core framework/schema/catalog remain preserved. The [input manifest](reconciliation/INPUT-MANIFEST.json) records the supplied inputs. Reconciliation added **54 records to the original 115, for 169 combined records**; repeated sources and supplier lineages are not independent studies. F2 added **twelve constructed cases**, not observed incidents or experimental results. No runtime test, exploit reproduction, tenant change or Wave 1.5/2 experiment was performed.

| Post-pack artifact | Purpose |
|---|---|
| [Original evidence pack](../../evidence-pack/README.md) | Preserved prior research and H01–H14 hypotheses; not ground truth |
| [Evidence Reconciliation](EVIDENCE-RECONCILIATION.md) | Primary-evidence reconciliation, corrections, fourteen verdicts and seven invariant families |
| [F2 red team](F2-post-reconciliation-red-team.md) | Twelve constructed counterexamples and bounded correction/closure proposals |
| [I findings](reconciliation/I-incidents.md) / [RI source fragment](reconciliation/RI-sources.md) | Incident mechanisms, prerequisites, independent-investigation limits and unresolved corroboration |
| [L findings](reconciliation/L-prior-related.md) / [RL source fragment](reconciliation/RL-sources.md) | LKDV lineage, canonical Academy comparison, Tenable and Google qualifications |
| [P findings](reconciliation/P-platform-government.md) / [RP source fragment](reconciliation/RP-sources.md) | Platform scope/default/failure limits and government/source-status distinctions |
| [Input manifest](reconciliation/INPUT-MANIFEST.json) | Provenance of inputs to reconciliation |
| [Revised synthesis](SYNTHESIS.md) / [revised research packages](OPEN-QUESTIONS.md) | Adjudicated structure, sixteen traceable candidate families and finite Q1–Q8 closure plan |
| [Related-work map](../../../mappings/related-work.md) | Concise comparison corrections, without duplicating the evidence inventory |

**Outcome:** the synthesis preserves all principles, proposes seven peer domains with original IDs retained and all D3 duties redistributed, and consolidates governance/assessment records without another score. Q5 must validate that proposal against amended eight-domain ownership before freezing it. All sixteen candidate IDs and fifty original-candidate mappings remain; the seven invariants and twelve F2 cases map to them. H01–H14 remain **five confirmed, eight refined, H14 partially supported**, with literal H13 equivalence rejected inside its refinement. Scanner privilege, each material acceptance predicate, separate-root/shared-service budgets, effective policy and independent effect observations are explicit.

**Readiness:** research reconciliation, F2 and post-reconciliation synthesis are complete. Domain/control requirements are **not ready to freeze**: Q1–Q5 and required baseline evidence under Q6 still need accepted decisions, demonstrated restrictions or narrowed claims. Advanced Q6 and exact source-dependent Q7 claims remain conditional; Q8 is a bounded residual-evidence search. Wave 2 assignments are conditional and no chapters were started. Final artifact checks cover headings, source IDs, local links/anchors, candidate traceability and preservation; they do not establish control effectiveness.
