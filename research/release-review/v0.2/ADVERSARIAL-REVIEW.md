# Adversarial release review

Lead Astra reconciled a fresh Astra review, Sol semantic review and Luna official-source review. Final executable subject: `1fed951486e9776b3f602f65ef3ba12a9e612051`. Reviewers received exact entry/candidate revisions and bounded read-only scope. Their agreement is not independent deployment assurance.

## Findings and dispositions

| ID | Severity | Evidence | Disposition / retest |
|---|---|---|---|
| RR-01 / AE-001 | Medium for automated L3 assurance claims | Existing assessment validator can accept a supported CONFIG challenge whose survivor is globally compromised; whole workflow remains partial. Code and historical reproducer unchanged. | Remains separately owned. Release notes disclose mandatory manual reconciliation; no complete-L3 validator claim. Not a blocker to this bounded research release. |
| RR-02 / AE-002 | Medium for complete authoring validation claims | Empty parsed comma-only reference sets escape authoring reciprocity checks; actual frozen records have valid links and immutable hashes. | Remains separately owned. Manual nonempty/resolved/reciprocal review disclosed; current catalog independently checked. No claim of a completed fix. |
| RR-03 | Medium, release evidence binding | Old runner started on cb9ad2f and could label results with later HEAD; most checks used working files while mapping used committed clone. A reviewer observed this race. | Corrected in 1fed951: reject tracked/staged dirt and non-report untracked inputs; capture/recheck HEAD. Dirty-input, untracked-code and actual HEAD-movement tests reject; fresh clean 85-test/full gate passes. No existing validator changed. |

## Fifteen challenges

| Challenge | Evidence and disposition |
|---|---|
| Frozen drift disguised as editorial/generated work | 282 entry blobs compared; exact three-file metadata delta reviewed; all frozen hashes pass. No unapproved normative drift. |
| Old evidence promoted to current pass | RR-03 corrected; results bind exact source. Historical failed mapping scope is visible, with specific independently checked exceptions. |
| L1 waiver or N/A hiding delayed reach | Profiles reduce actual scope rather than obligations. BUILD absence needs route/state/authority proof; corresponding synthetic examples remain UNKNOWN when proof is missing. |
| Wrong/stale/compromised-root evidence | Current negative suites/replay reject relevant wrong scope/version/observer cases. RR-01 remains expressly limited; no universal consistency claim. |
| Dependency cycles bypass bootstrap | Protected administrative roots authorize constrained staging; observation does not authorize activation. Exact conditional joins remain intact. |
| Multiple agents/accounts/models treated as independent | Common-root analysis and predicate-specific acceptance reject mere labels or model variety. |
| Hidden normative mapping obligations | Source practice, framework inference and implementation limits remain separate; authoritative controls prevail. |
| Unknown/partial promoted to supported | All base workflow examples remain partially supported; target level is separate from result. Missing material evidence blocks dependent support. |
| Prompts/hooks/skills treated as unavoidable gates | ANT-HOOKS explicitly requires actual effect/recipient and alternate-route coverage; skill admission does not grant authority. |
| Cancellation hides surviving effects | REVOKE/DELEG/EVID cover descendants, tokens, queues, retries, uncertainty and persistent reentry; future fencing does not refund possible past use. |
| Assessor gains management power | Assessor threat model separates read/test authority from production management and independent acceptance. |
| Anthropic misrepresentation | Live official-source review supports all 12 attributed practices and credits described governance; absence claims are scoped. |
| Human equivalence omits effective reach | HVA mapping covers task grants, service credentials, state, queued effects and use binding for equivalent assets/losses. |
| Weakened tests or broad exceptions | Existing validators/tests unchanged. Freeze assertions run unmodified; mapping exceptions only named new report paths and exact metadata. RR-03 strengthens the new harness. |
| Release implies certification/runtime proof | README and release notes expressly bound research/synthetic results and retain unknown deployment facts; no broad runtime or empirical usability claim. |

No unresolved material architecture/catalog/mapping defect blocks this scoped release. Known draft-tool limitations remain real and prevent stronger automated-assurance claims. No new control, schema migration, authority or applicability change was introduced.
