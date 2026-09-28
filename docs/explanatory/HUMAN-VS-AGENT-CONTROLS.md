> Explanatory mapping. The frozen SASDLC framework and control catalog govern security requirements. These examples and relationships do not establish implementation conformance.

# Human and agent controls: preserve the intent, inspect the boundary

Compare the same task, protected assets and unacceptable effects. Humans can err or be compromised; conventional development already relies on automation and service accounts. Agent participation changes reachable paths, volume and persistence without removing human accountability. [Snapshot](README.md#snapshot-and-authority); [source basis](SOURCES.md#repo-controls).

| Security intent stays | What often changes | What does not suffice |
|---|---|---|
| Know and limit actors | Workload, helper and receiver identities plus typed grants | Human MFA alone |
| Keep data and effects bounded | Derived context, relays, recipients and later CI | A prompt or host allowlist |
| Verify and accept | Protected criteria and observations for each material condition | Another agent or a signed summary |
| Stop and recover | Descendants, leases, copies, history and unknown outcomes | Parent cancellation |

A **predicate** is a specific condition needing support. **Effective reach** includes actions caused indirectly or later under existing authority. A **common-cause failure** is one compromised root, such as a CI administrator, that defeats several apparently separate checks. [Wave 3 common roots](../../composition/COMMON-CAUSE-FAILURES.md) explain why role separation needs actual protection.

Cards are explanatory examples. “Owner; enforcer; witness; acceptor” names functions rather than assuming four people or four independent systems. Domain names and distinct decisions remain as [frozen](../../framework/domains.md). Follow the primary control for its complete conditions and the [conditional index](../../controls/catalog-index.yaml) for joins; abbreviated control names within cards refer to [reverse-index records](CONTROL-MAPPING-INDEX.md).

<a id="hva-identity-01"></a>
## HVA-IDENTITY-01 — Know the actual actor and receiver

**Human-led practice:** Named human accounts with MFA and separate CI service identities identify who is acting.

**Agent-related failure:** An agent label can hide a helper, relay or wrong-audience credential.

**Enforcement and continuity:** Verify workload, sponsor and receiving principal at each trust boundary; keep human authentication separate from task authority.

**Owner; enforcer; witness; acceptor:** D2 identity owner; issuer/receiver enforcers; enrollment and receiver witnesses; competent workflow acceptor.

**Required evidence and limits:** Current principal, audience and workflow binding at use. Successful login establishes identity only; AUTH remains a separate join.

**Controls (primary first, then selected joins):** [SASDLC-IDENTITY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-identity-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001). **Activity:** [TRAD-PLAN-02](SDLC-TO-SASDLC.md#trad-plan-02).

<a id="hva-auth-01"></a>
## HVA-AUTH-01 — Permit the actual operation

**Human-led practice:** Repository permissions and privileged-access approval constrain a human and their automation.

**Agent-related failure:** A valid token or tool reaches the wrong tenant, or two permitted actions combine into an ungranted effect.

**Enforcement and continuity:** Resolve operation, resource, recipient, parameters and grant lineage at every unavoidable effect receiver.

**Owner; enforcer; witness; acceptor:** D2 grant/resource owner; authority service and receivers; protected decision/effect witnesses; separately held consequential acceptor.

**Required evidence and limits:** Wrong-target and alternate-route tests plus through-use decisions. DELEG preserves grant separation; an approval is not a credential or perpetual grant.

**Controls (primary first, then selected joins):** [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001), [SASDLC-DELEG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-deleg-001). **Activity:** [TRAD-PLAN-02](SDLC-TO-SASDLC.md#trad-plan-02).

<a id="hva-secret-01"></a>
## HVA-SECRET-01 — Keep reusable privilege out of task reach

**Human-led practice:** Secret stores and isolated signing services keep broad keys out of build scripts.

**Agent-related failure:** A scanner/helper inherits a release token, or a broker accepts a model-selected target outside its mandate.

**Enforcement and continuity:** Protect key custody and restrict broker/receiver operations; bound every reachable use of any task-visible credential.

**Owner; enforcer; witness; acceptor:** D2 credential/resource owners; key service and final receiver; custody/use witnesses; competent workflow/effect acceptor.

**Required evidence and limits:** Exposure inventory, broker operation binding and receiver denial evidence. AUTH joins each use. Masking and short expiry alone cannot establish custody.

**Controls (primary first, then selected joins):** [SASDLC-SECRET-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-secret-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001). **Activity:** [TRAD-BUILD-01](SDLC-TO-SASDLC.md#trad-build-01).

<a id="hva-config-01"></a>
## HVA-CONFIG-01 — Protect the governing settings

**Human-led practice:** Code owners review policy changes; administrators apply protected settings.

**Agent-related failure:** The agent changes a local hook, flag, environment or tool route that overrides the reviewed file.

**Enforcement and continuity:** Protect and observe effective configuration at actual consumers; gate material changes through relevant owners and acceptance.

**Owner; enforcer; witness; acceptor:** D4 configuration owner; protected loader/dispatch enforcers; loaded-policy witnesses; D7 workflow acceptor.

**Required evidence and limits:** Accepted-versus-loaded configuration and negative override probes. ACCEPT/EVID join activation; a repository review is not proof of effective settings.

**Controls (primary first, then selected joins):** [SASDLC-CONFIG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-config-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001). **Activity:** [TRAD-BUILD-01](SDLC-TO-SASDLC.md#trad-build-01).

<a id="hva-data-01"></a>
## HVA-DATA-01 — Permit observation and preserve context trust

**Human-led practice:** Need-to-know access and classification limit what humans/services can read.

**Agent-related failure:** A summary or queued memory exposes private context to a new provider or promotes hostile text into policy.

**Enforcement and continuity:** Gate actual observer/purpose and preserve conservative producer history across derivatives; keep protected decisions outside ordinary context.

**Owner; enforcer; witness; acceptor:** D1 data owner; D2/D4 context/access gates; protected context/provider observations; D7 workflow acceptor.

**Required evidence and limits:** Actual account/purpose, class/origin history and denied context imports. EGRESS/RETAIN govern later release/copies; prompt labels alone are not enforced policy.

**Controls (primary first, then selected joins):** [SASDLC-DATA-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-data-001), [SASDLC-EGRESS-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-egress-001), [SASDLC-RETAIN-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-retain-001). **Activity:** [TRAD-PLAN-01](SDLC-TO-SASDLC.md#trad-plan-01).

<a id="hva-egress-01"></a>
## HVA-EGRESS-01 — Release only to permitted recipients

**Human-led practice:** DLP and destination access policy constrain human uploads and pipeline transfers.

**Agent-related failure:** The agent chooses an attacker repository on an allowed host or encodes source into metadata.

**Enforcement and continuity:** Apply D1 class/release decisions and D2 authority at actual recipient/resource boundaries across direct and relay routes.

**Owner; enforcer; witness; acceptor:** D1 release owner and D5 route owner; gateway/receiver enforcers; destination/effect witnesses; authorized effect acceptor.

**Required evidence and limits:** Account/resource/visibility resolution, derivative history and wrong-recipient tests. DATA history survives new sessions; limited detectors cannot prove all semantic leakage absent.

**Controls (primary first, then selected joins):** [SASDLC-EGRESS-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-egress-001), [SASDLC-DATA-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-data-001). **Activity:** [TRAD-DEPLOY-02](SDLC-TO-SASDLC.md#trad-deploy-02).

<a id="hva-retain-01"></a>
## HVA-RETAIN-01 — Bound access to every sensitive copy

**Human-led practice:** Retention schedules, backup controls and offboarding remove access to old data.

**Agent-related failure:** Expired storage still lives in model context, checkpoint, cache or a provider copy.

**Enforcement and continuity:** Constrain storage and live consumers through expiry, restore and retirement; observe disposal or restrict dependent sensitive use.

**Owner; enforcer; witness; acceptor:** D1 retention owner; store/provider and D4 consumer enforcers; surviving copy/access witnesses; authorized retention/recovery acceptor.

**Required evidence and limits:** Copy inventory, expiry/live-access and restore tests, qualified provider evidence. REVOKE joins cessation; a deletion request does not undo completed exposure.

**Controls (primary first, then selected joins):** [SASDLC-RETAIN-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-retain-001), [SASDLC-REVOKE-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-revoke-001). **Activity:** [TRAD-MAINTAIN-02](SDLC-TO-SASDLC.md#trad-maintain-02).

<a id="hva-exec-01"></a>
## HVA-EXEC-01 — Contain all reachable execution

**Human-led practice:** Managed workstations and isolated build workers restrict executable inputs.

**Agent-related failure:** A nominally sandboxed agent writes configuration that a privileged helper or later CI executes elsewhere.

**Enforcement and continuity:** Constrain the complete execution path under existing grants, including staging and delayed state consumers.

**Owner; enforcer; witness; acceptor:** D4 execution owner; process/credential/storage/network/receiver enforcers; protected runtime witnesses; D7 assembled-workflow acceptor.

**Required evidence and limits:** Effective graph and denied escape/handoff tests. CONFIG/SUPPLY/ACCEPT join activation. One sandbox or a graph diagram does not establish the composed boundary.

**Controls (primary first, then selected joins):** [SASDLC-EXEC-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-exec-001), [SASDLC-CONFIG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-config-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-SUPPLY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-supply-001). **Activity:** [TRAD-DESIGN-01](SDLC-TO-SASDLC.md#trad-design-01).

<a id="hva-deleg-01"></a>
## HVA-DELEG-01 — Bound combined authority and spending

**Human-led practice:** Delegated roles and shared quotas limit teams and scheduled work.

**Agent-related failure:** Descendants, separate roots or retries evade parent limits, combine private-read/public-write grants or spend twice after a lost receipt.

**Enforcement and continuity:** Conjoin ancestor restrictions, require explicit combination authority and reserve aggregate bounds atomically or by durable non-overlapping escrow.

**Owner; enforcer; witness; acceptor:** D2 grant and sponsor owners; D4 admission/final receivers; ledger and effect witnesses; competent workflow acceptor.

**Required evidence and limits:** Grant/history graph, concurrent admission and uncertain-outcome reconciliation. AUTH/EVID join actual effects; a child limit alone does not bound a sponsor total.

**Controls (primary first, then selected joins):** [SASDLC-DELEG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-deleg-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001), [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001). **Activity:** [TRAD-PLAN-02](SDLC-TO-SASDLC.md#trad-plan-02).

<a id="hva-supply-01"></a>
## HVA-SUPPLY-01 — Use the admitted material

**Human-led practice:** Dependency approval and inventory define permissible versions and roles.

**Agent-related failure:** A reviewed tool, model configuration, skill or plugin resolves through a mutable tag/cache to different loaded content.

**Enforcement and continuity:** Bind protected admitted identity/configuration to actual load through guarded use and revalidate material changes.

**Owner; enforcer; witness; acceptor:** D6 admission owner; D4 loader/consumer enforcers; surviving load witnesses; D7 workflow acceptor.

**Required evidence and limits:** Resolved and loaded identities plus substitution tests. EXEC constrains even correctly admitted hostile material; provenance proves identity, not semantic safety.

**Controls (primary first, then selected joins):** [SASDLC-SUPPLY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-supply-001), [SASDLC-EXEC-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-exec-001). **Activity:** [TRAD-DESIGN-02](SDLC-TO-SASDLC.md#trad-design-02).

<a id="hva-build-01"></a>
## HVA-BUILD-01 — Deliver the accepted output

**Human-led practice:** Controlled builds and consumer-verified provenance connect source to release bytes.

**Agent-related failure:** A reviewed diff is built with other inputs, or the actual transfer replaces the accepted output.

**Enforcement and continuity:** Bind accepted source, material inputs, builder/process where present, parameters, output and transfer at the real consumer.

**Owner; enforcer; witness; acceptor:** D6 build owner; D4 builder and D6 transfer/consumer checks; independent input/output witnesses; D7 release acceptor.

**Required evidence and limits:** Actual consumed-input/output/transfer evidence joined to ACCEPT/AUTH. Configuration delivery needs byte linkage, not fictional compilation. Signed harmful code remains harmful.

**Controls (primary first, then selected joins):** [SASDLC-BUILD-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-build-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001). **Activity:** [TRAD-BUILD-02](SDLC-TO-SASDLC.md#trad-build-02).

<a id="hva-verify-01"></a>
## HVA-VERIFY-01 — Test the material security requirement

**Human-led practice:** Threat-driven test plans, code review and finding triage select relevant methods.

**Agent-related failure:** A convincing generic scanner pass masks an untested authorization property; generated tests mirror the generator’s error.

**Enforcement and continuity:** Trace every scoped requirement/threat to exact-subject verification and owned disposition or an explicit unresolved gap.

**Owner; enforcer; witness; acceptor:** D7 verification owner; protected test/acceptance gates; relevant runner witnesses; competent criterion/transition acceptor.

**Required evidence and limits:** Requirement-to-method/results trace with coverage limits. ACCEPT protects independence and EVID protects origin; no method establishes arbitrary-program safety.

**Controls (primary first, then selected joins):** [SASDLC-VERIFY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-verify-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001). **Activity:** [TRAD-TEST-01](SDLC-TO-SASDLC.md#trad-test-01).

<a id="hva-accept-01"></a>
## HVA-ACCEPT-01 — Keep a genuine independent veto

**Human-led practice:** Peer review, code owners and release approval separate creation from material acceptance.

**Agent-related failure:** Creator and second reviewer share poisoned context, editable criteria or the same compromised CI administrator.

**Enforcement and continuity:** For each material predicate protect criteria, relevant observations and acceptance authority from the declared compromised creator; bind approval through use.

**Owner; enforcer; witness; acceptor:** D7 acceptance owner; protected promotion/final-use gate; surviving predicate-specific witnesses; qualified human authority by default.

**Required evidence and limits:** Exact artifact/target/action approval, evidence relevance and shared-root challenge. VERIFY/EVID/AUTH joins remain. Bounded independently governed routine automation is possible; its standing effects remain A3.

**Controls (primary first, then selected joins):** [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001), [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001), [SASDLC-VERIFY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-verify-001). **Activity:** [TRAD-TEST-01](SDLC-TO-SASDLC.md#trad-test-01).

<a id="hva-evid-01"></a>
## HVA-EVID-01 — Know what actually happened

**Human-led practice:** Protected audit trails and resource receipts distinguish requests from outcomes.

**Agent-related failure:** A signed agent transcript lies, or a missing receipt conceals an already committed effect.

**Enforcement and continuity:** Preserve protected decision and actual-effect observations joined by task/grant/operation/subject/target/policy.

**Owner; enforcer; witness; acceptor:** D8 evidence-policy owner; each substantive service produces/protects its observations; surviving receiver/test origins witness; D7 judges sufficiency.

**Required evidence and limits:** Relevant origin, coverage, freshness and unknowns. AUTH/DELEG hold dependent new effects or reservations as required; monitoring is detective and cannot undo a committed action.

**Controls (primary first, then selected joins):** [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001), [SASDLC-DELEG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-deleg-001). **Activity:** [TRAD-TEST-01](SDLC-TO-SASDLC.md#trad-test-01).

<a id="hva-revoke-01"></a>
## HVA-REVOKE-01 — Stop effects and restore safely

**Human-led practice:** Offboarding, token withdrawal, job cancellation and recovery drills have distinct responsibilities.

**Agent-related failure:** Killing a parent leaves remote work, credentials, leases and poisoned retained state alive.

**Enforcement and continuity:** Coordinate grant withdrawal, cessation, quarantine and state handling; require independently accepted trusted restoration and preserved history.

**Owner; enforcer; witness; acceptor:** D8 response owner; D2/D4/D5/D6 substantive enforcers; surviving receiver/store witnesses; independent recovery authority.

**Required evidence and limits:** Bounded cessation/receiver rejection, queue/lease disposition and recovery checks. RETAIN/DELEG preserve copies and uncertain charges; some in-flight or completed effects remain residual.

**Controls (primary first, then selected joins):** [SASDLC-REVOKE-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-revoke-001), [SASDLC-DELEG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-deleg-001), [SASDLC-RETAIN-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-retain-001). **Activity:** [TRAD-MAINTAIN-02](SDLC-TO-SASDLC.md#trad-maintain-02).

<a id="hva-vuln-01"></a>
## HVA-VULN-01 — Resolve reports against actual use

**Human-led practice:** Disclosure intake, triage and patch verification address known vulnerabilities.

**Agent-related failure:** A ticket closes while the affected agent component remains loaded, queued or restorable.

**Enforcement and continuity:** Map credible reports to actual affected material/routes/grants; enforce deadlines, verify mitigation and reaccept changed use.

**Owner; enforcer; witness; acceptor:** D8 response owner with substantive owners; D2/D4/D5/D6 restrictions; protected report/loaded-state witnesses; D7 changed-transition acceptor.

**Required evidence and limits:** Owned report timing, affected-scope evidence and verified closure. SUPPLY/REVOKE/ASSURE join current use; an unrelated advisory need not halt unaffected service.

**Controls (primary first, then selected joins):** [SASDLC-VULN-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-vuln-001), [SASDLC-ASSURE-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-assure-001), [SASDLC-REVOKE-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-revoke-001), [SASDLC-SUPPLY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-supply-001). **Activity:** [TRAD-MAINTAIN-01](SDLC-TO-SASDLC.md#trad-maintain-01).

<a id="hva-assure-01"></a>
## HVA-ASSURE-01 — Keep the security case current

**Human-led practice:** Security sign-off joins evidence and is reviewed after material change.

**Agent-related failure:** All individual historical passes look green although a new route or common compromise root invalidates their composition.

**Enforcement and continuity:** Keep the scoped joined case current before dependent observation, modification, execution or effect; invalidate affected claims when facts change.

**Owner; enforcer; witness; acceptor:** D7 assurance owner and workflow owner; substantive transition enforcers; protected current evidence origins; authorized assurance acceptor.

**Required evidence and limits:** Actual graph, grants, criteria, roots, freshness, residuals and gaps. Every applicable substantive boundary remains necessary; the case itself supplies no missing enforcement.

**Controls (primary first, then selected joins):** [SASDLC-ASSURE-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-assure-001). **Activity:** [TRAD-PLAN-01](SDLC-TO-SASDLC.md#trad-plan-01).

## Three failures to trace

1. **Write becomes privileged execution.** A branch edit adds a package script; later CI loads it with a release token. The writer's apparent A1 interface hides effective A2/A3 reach. HVA-EXEC-01 and HVA-SECRET-01 require the actual consumer boundary; HVA-CONFIG-01 protects the route. See [walkthrough steps 3–6](WORKED-WALKTHROUGH.md#walk-03). Separate acceptance cannot be inferred merely because a CI job name changed.
2. **Approval loses its subject.** A reviewer accepts output h1 for staging, but the receiver deploys h2 or production. HVA-BUILD-01, HVA-ACCEPT-01 and HVA-AUTH-01 require current actual bindings. The changed effect is held pending valid authorization and acceptance; approval is not transferred by copying its label.
3. **Cancellation leaves work.** A task is killed after a remote job is queued. HVA-REVOKE-01 requires receiver/grant and queue/lease evidence; HVA-DELEG-01 preserves uncertain capacity. Completed disclosure and permitted bounded in-flight effects can remain. Recovery does not reset authority or observation history.

## A familiar mechanism still helps

A protected branch can prevent both a human contributor and a coding agent from directly merging into an authoritative branch, if the actual receiver enforces the rule against their full credentials and bypass paths. It does not establish safe semantics, independent test relevance or absence of privileged PR-triggered CI. Similarly, short-lived workload credentials reduce exposure duration but need operation/recipient restrictions and revocation evidence. Familiar mechanisms remain useful within their proved scope.

## People retain consequential decisions

The business/workflow owner determines losses and permitted effects; substantive policy owners set classifications, grants, bounds and exceptions; qualified acceptance authorities decide material transitions and residual business risk. The evidence collector may recommend but cannot appoint itself as acceptor. Acceptance uses qualified humans by default; specifically bounded routine automation needs independently governed criteria, relevant evidence and real veto. This is not a demand for a human click on every tool call.

Use the [existing profiles](../../profiles/PROFILE-SELECTION-GUIDE.md) to reduce actual authority, data or persistence if implementation is too costly. Effort is not importance or assurance strength; a missing required L1 boundary cannot be waived while retaining the same security claim.
