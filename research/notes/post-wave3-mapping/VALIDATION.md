# Explanatory mapping validation

Scope: documentation and traceability over the [entry baseline](BASELINE.md). This is a desk review and read-only repository validation, not a deployment assessment, user study or a new Wave 3 program. No product runtime test was performed.

## Commands and evidence

Run from the completed Wave 3 worktree:

```sh
PYTHONDONTWRITEBYTECODE=1 python research/notes/post-wave3-mapping/validate_mapping.py
PYTHONDONTWRITEBYTECODE=1 python composition/validation/validate_wave3.py --require-complete --output research/notes/post-wave3-mapping/final-wave3-integrity.json
git diff --check
git status --short
```

[Documentation results](documentation-checks.json), [final Wave 3 integrity results](final-wave3-integrity.json), [entry validation](entry-validation.json), [all baseline hashes](baseline-hashes.json) and [source fingerprints](source-fingerprints.json) are separate evidence artifacts. The documentation checker parses local links/anchors, exact control metadata and forward/reverse row edges; it does not establish semantic truth. The existing Wave 3 validator completed all twelve checks with no errors or pending items, including frozen hashes, schemas/examples, references and deterministic generated graph checks.

The first documentation pass found no mapping or preservation error; it reported only the then-unwritten VALIDATION/DECISION files and the link to VALIDATION. Those completion records are created in this closing step. The closing documentation recheck passed with zero errors. Final counts and status are recorded in the generated JSON; the closing decision records the bounded completion state.

## Coverage and preservation review

| Check | Method and inspected scope | Result / limit |
|---|---|---|
| Entry gate | Live decision, final composition review, F01–F08 correction history and instruction recheck; fresh strict integrity validator | Entry passed. No contradictory unresolved normative blocker. Original Wave 2 checkout remains separate. |
| Frozen integrity | Compare every one of 234 pre-existing tracked files against entry SHA-256; inspect `git diff` | No tracked file changed. This includes architecture, catalog, schemas, profiles and completed research. |
| Change scope | Inspect worktree/untracked inventory and original checkout status | Only new docs/navigation and mapping provenance/check artifacts. No operational config, CI policy, control, profile or Wave 3 edit. |
| Control coverage | Parse actual catalog IDs/titles/domains/lifecycle tags against reverse entries | All 17 controls, 16 historical families preserved; D3 remains historical, D4–D8 retain their IDs. No new catalog. |
| References | Resolve new Markdown file and anchor links; compare control IDs, scenario IDs and exact metadata to current repository | Mechanical checks cover local references. No new normative predicate identifiers are introduced; selected semantic requirements link to full control records. |
| Bidirectionality | Parse TRAD/ANT/HVA/WALK cards and compare every exact control reference with its reverse links | 181 control-to-row edges, checked in both directions. RETAIN's external-play absence is explicit. |
| Lifecycle | Read six stage sections and recurring-stage diagram; inspect Maintain/retirement and cross-stage condition warnings | 12 traditional rows across six iterative stages. Stage placement cannot waive applicability. |
| Playbook | Refresh article, course and all twelve individual lessons; compare titles and attributed practice/governance | 12 rows; introduction and closing explicitly excluded as framing. Product documentation, vendor self-account and source guidance remain separate. |
| Human/agent comparison | Compare each of file 04's 17 intents with corresponding HVA card | All 17 include ordinary practice, changed failure, boundary, owner/enforcer/witness/acceptor, control and activity links, evidence and limits. Three required failures plus positive branch/credential example included. |
| Source fidelity | Read primary source sections; inspect cited SSDF tasks in actual PDF; distinguish each attributed paragraph from interpretation | 18 indispensable/used official sources refreshed and fingerprinted. Optional oversized settings-reference not relied on for per-key behavior. No version compatibility or vendor assurance claim. |
| Example integrity | Follow one change through nine transitions; compare profile, grants, artifacts, recipients and outcomes | Explicitly synthetic; development scope and later independently authorized release are distinct. Allowed private PR, denied public recipient and unknown provider evidence remain distinguishable. |
| Usability | Three desk journeys below; inspect stage diagram, role table and short cards | Navigable without raw YAML; exact authority remains reachable. No participant timing, usability study or empirical readability score. |

## Ten semantic challenges

These were active attempts to misread the finished guides, checked against the frozen statements and Wave 3 findings.

| Incorrect reading | Counterexample / resolution in the guide | Assessment |
|---|---|---|
| 1. No stage cell means exemption | Traditional introduction and reverse index say actual reach/conditions govern; BUILD's tagged stages and release trigger are explicitly distinguished | No exemption created |
| 2. Skill, hook or vendor name proves protection | ANT-SKILLS distinguishes advisory knowledge; ANT-HOOKS separates a string/variable example from actual receiver binding and protected effective settings | Unsupported equivalence rejected |
| 3. A second reviewer is independent | HVA-ACCEPT, ANT-REVIEW and WALK-04 name criteria, raw observations, veto and shared context/CI administration | Predicate-specific independence preserved |
| 4. Provenance/tests imply semantic safety | TRAD-BUILD-02, HVA-BUILD/VERIFY and WALK-06 separate identity, bounded methods and harmful semantics | Coverage limits remain |
| 5. Approval survives target/artifact/retry changes | TRAD-DEPLOY-01 and WALK-05/07 bind actual subject, route, policy and operation; unknown committed effects are reconciled | No perpetual approval inferred |
| 6. PR-only means no production effect | HVA-EXEC failure example and WALK-03 challenge later privileged CI; only a genuinely new separately held grant ends current reach | Hidden A2/A3 effects remain in scope |
| 7. Allowed host permits every recipient | TRAD-DEPLOY-02, HVA-EGRESS and WALK-05 deny attacker/public on the same approved service | Actual tenant/resource remains decisive |
| 8. Parent cancellation stops all effects | HVA-REVOKE, TRAD-MAINTAIN-02 and WALK-09 distinguish withdrawal, termination, remote cessation and retained state | In-flight/completed residuals explicit |
| 9. Mapping/profile selection proves L1/L2/L3 | Every page carries a non-normative notice; README explains target vs result and cumulative levels; existing synthetic instances retain unknowns | No level awarded |
| 10. Unmatched external practice needs a new control | Anthropic conclusion rejects that inference; reverse RETAIN record records bounded source absence rather than manufacturing equivalence | No normative addition or proposal needed |

## Composition and shared-root review

Read the selected joins against the frozen catalog/index and [Wave 3 common causes](../../../composition/COMMON-CAUSE-FAILURES.md). The guides do not turn 135 reciprocal conditions into a staged implementation DAG. Constrained inspection comes before activation; material admission, loaded-state binding and assembled-workflow acceptance remain separate. Subsequent changes invalidate affected evidence through use. Selected links are explicitly non-exhaustive.

The creator and reviewer can share source, model, context, CI administration, policy, credentials, storage and an approver. Naming separate roles does not prove independence. L1 declares surviving trusted roots; L2 reduces exposure/ambient authority/shared state; L3 needs a named additional fault and surviving mechanisms/observers. The educational workflow targets L1 only and does not borrow L3 from the linked release profile. Its named enforcers and witnesses are proposed functions, not observed independent deployment roots.

The hook comparison was checked against both the lesson's example/managed-settings sections and actual AUTH/ACCEPT statements. It is a potential insufficiency if a reader treats the sample variable as authentic bound acceptance or ignores alternate routes. The lesson's own customization and managed administration guidance is credited. No product bypass was executed; this is not a defect in the frozen requirements. The separate Anthropic security account is not merged into the playbook or treated as independent assurance evidence.

## Shared walkthrough consistency

- Intent v1 and protected requirements precede workflow w1. Source s0 becomes draft s1, then protected tests/review address that exact subject. The provider P1 condition is hypothetical and required; P2 has explicitly missing facts and receives no Confidential source.
- The private PR op7 is A3 and its low-trust CI is A2. Public recipient substitution is denied. A lost receipt can leave an already committed effect and a held reservation.
- Release workflow R receives gR from a separately held authority with protected criteria/evidence/veto and actual-use binding. The development profile itself still has no production rights. BUILD activates for R; no change is made to the profile's conditional N/A record.
- Build expectations s1/m2/p1 produce h1 in the synthetic branch. Op8 targets the named north production service under current gR/p2; h2 or another target requires fresh acceptance and authorization.
- A new advisory about m1 invalidates affected use despite unchanged bytes. Incident response covers grants, credentials, queue/lease effects, copies, live contexts and uncertain budgets. Restoration is independently accepted; completed disclosure cannot be undone.
- Missing mandatory protection/evidence holds the dependent transition. Separately authorized safe work is not subject to an invented global shutdown rule.

## Three desk reader journeys

| Reader | Path walked | Question answered and remaining limit |
|---|---|---|
| Developer | [entry](../../../docs/explanatory/README.md) → [Build/Test/Deploy](../../../docs/explanatory/SDLC-TO-SASDLC.md) → HVA-SECRET/ACCEPT → catalog → WALK-03–07 | Finds secrets, CI, review and release; distinguishes actual test evidence from approval and later receiver binding. Full applicable joins still need deployment scope. |
| Platform lead | Entry → [ANT-HOOKS/CONTEXT/PARALLEL/DELIVERY](../../../docs/explanatory/ANTHROPIC-SDLC-TO-SASDLC.md) → CONFIG/EXEC reverse entries → common roots → WALK-02/03/07 | Locates protected ownership, loaded settings, alternate routes and aggregate budgets. A repository hook or current docs page alone does not validate an installed version. |
| Security reviewer | [EGRESS reverse record](../../../docs/explanatory/CONTROL-MAPPING-INDEX.md#map-egress) → control → standard profile → [assessment guide](../../../assessment/ASSESSMENT-GUIDE.md) → WALK-05/09 | Traces class/recipient property to human scope decisions, actual enforcement, required current evidence, unknown outcomes and irreversible residual. No global percentage or unsupported level follows. |

During drafting, HVA dependency cues were expanded into exact links and added to reverse mappings; domain names were made visible beside IDs; every ANT row gained a condition-specific evidence check. The reading entry explains predicate, claim and effective reach before detailed records. Cards avoid a single excessively wide table. These are editorial improvements, not experimentally demonstrated usability gains.

## Limits that do not block this mapping

No deployment, provider internals, installed Claude Code build, actual independent root or human competence was tested. These guides never assert those facts. The settings-reference page exceeded the retrieval tool limit; no key-specific runtime or version compatibility claim is made, so removing that optional detail leaves the required practice mapping intact. Public pages may change; dates, locators and fingerprints qualify the snapshot. Real semantic verification and complete route discovery remain limitations already preserved by Wave 3.

No control, schema or architecture change proposal is required for the explanatory relationships. No original research, normative record, profile or assessment instance was rewritten.
