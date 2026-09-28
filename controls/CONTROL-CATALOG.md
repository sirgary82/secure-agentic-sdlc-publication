# Wave 2 Control Catalog

This is the human-facing view of the Wave 2 normative catalog. `controls/controls.yaml` is authoritative; the catalog index adds navigation and conditional dependency metadata and cannot override a control's applicability or statement. The [frozen architecture](../FRAMEWORK.md) remains unchanged. This catalog makes no claim of implementation conformance, certification, or framework release.

Profiles and risk choices belong to the human decision layer; actual systems, evidence and findings belong to separate assessment instances ([assessment boundary](../assessment/README.md)). Read L1/L2/L3 cumulatively as defined by the [assurance model](../framework/assurance-levels.md); the levels are conditional on each control's applicability.

The full machine-readable records are linked from each entry below. This reading view exposes selected fields for normal use.

## Control index

| Control | Title |
|---|---|
| [`SASDLC-ACCEPT-001`](#control-sasdlc-accept-001) | Independently accept each material transition on relevant evidence |
| [`SASDLC-ASSURE-001`](#control-sasdlc-assure-001) | Maintain a scoped joined assurance claim and invalidate it when facts change |
| [`SASDLC-AUTH-001`](#control-sasdlc-auth-001) | Authorize each resolved operation through its actual effect route |
| [`SASDLC-BUILD-001`](#control-sasdlc-build-001) | Bind accepted source and material inputs to actual release output and transfer |
| [`SASDLC-CONFIG-001`](#control-sasdlc-config-001) | Apply only the protected effective workflow configuration |
| [`SASDLC-DATA-001`](#control-sasdlc-data-001) | Admit only policy-permitted data and context to the actual observer |
| [`SASDLC-DELEG-001`](#control-sasdlc-deleg-001) | Bound delegated authority and aggregate resource admission |
| [`SASDLC-EGRESS-001`](#control-sasdlc-egress-001) | Enforce data release to actual recipients across routes |
| [`SASDLC-EVID-001`](#control-sasdlc-evid-001) | Preserve trustworthy decision and actual-effect evidence |
| [`SASDLC-EXEC-001`](#control-sasdlc-exec-001) | Constrain the effective execution boundary |
| [`SASDLC-IDENTITY-001`](#control-sasdlc-identity-001) | Authenticate the actual human, workload and service principal at each trust boundary |
| [`SASDLC-RETAIN-001`](#control-sasdlc-retain-001) | Enforce bounded access and lifetime for sensitive task data and copies |
| [`SASDLC-REVOKE-001`](#control-sasdlc-revoke-001) | Establish effective cessation and trusted restoration |
| [`SASDLC-SECRET-001`](#control-sasdlc-secret-001) | Keep privileged credentials and keys in protected operation-bound custody |
| [`SASDLC-SUPPLY-001`](#control-sasdlc-supply-001) | Bind admitted components to actual loaded material |
| [`SASDLC-VERIFY-001`](#control-sasdlc-verify-001) | Derive verification coverage from scoped security requirements and threats |
| [`SASDLC-VULN-001`](#control-sasdlc-vuln-001) | Resolve credible vulnerability and compromise reports against actual affected scope |

## Family index

- [W1-C01 — Protect system scope, policy, and control changes](families/W1-C01.md)
- [W1-C02 — Separate identities and constrain secret custody](families/W1-C02.md)
- [W1-C03 — Authorize task operations on every reachable route](families/W1-C03.md)
- [W1-C04 — Bound delegation, accumulated effects, and task lifetime](families/W1-C04.md)
- [W1-C05 — Independently accept authoritative source and policy changes](families/W1-C05.md)
- [W1-C06 — Keep data and context trust within explicit limits](families/W1-C06.md)
- [W1-C07 — Enforce authorized recipients and communication paths](families/W1-C07.md)
- [W1-C08 — Contain execution and consumers of agent-written state](families/W1-C08.md)
- [W1-C09 — Prevent unapproved influence through reused state](families/W1-C09.md)
- [W1-C10 — Bind component admission to what is actually loaded](families/W1-C10.md)
- [W1-C11 — Produce trustworthy build evidence and constrain inputs](families/W1-C11.md)
- [W1-C12 — Independently verify relevant security properties](families/W1-C12.md)
- [W1-C13 — Bind consequential use to approved artifacts and targets](families/W1-C13.md)
- [W1-C14 — Preserve minimal, attributable decision and effect evidence](families/W1-C14.md)
- [W1-C15 — Revoke effective authority and restore trusted operation](families/W1-C15.md)
- [W1-C16 — Maintain a scoped assurance case and invalidate stale claims](families/W1-C16.md)

<a id="control-sasdlc-accept-001"></a>
## SASDLC-ACCEPT-001 — Independently accept each material transition on relevant evidence

### Normative statement

For each material workflow activation, source/artifact promotion or consequential effect, D7 shall name the protected criteria, actual subject/target/action, required predicate-specific observations, competent acceptance authority and genuine veto. For each material predicate, the creator or declared compromised actor shall be unable to alter protected criteria, fabricate or omit required observations without invalidating acceptance, or authorize or bypass the veto. Qualified humans with actual decision authority accept material consequential changes by default. Independently governed automation is limited to explicitly bounded routine classes with protected criteria, relevant evidence and veto; its standing permitted effects remain reachable A3. Distinguish exact invariants, bounded test/scan findings, fallible semantic judgment and business authorization; an independent but irrelevant check cannot replace a missing relevant one. Bind accepted identity and mutable preconditions through actual use with D2/D4/D6/resource enforcers. Missing mandatory evidence holds the dependent new transition. Verifier tools and hostile samples remain confined away from management authority.

### Why it matters

A second agent, signed pass or human click can still rely wholly on creator-selected evidence, stale subject state or a poisoned summary.

### Applicability

Apply when AI-influenced output, workflow change or evidence can become authoritative or cause a consequential effect; A0 advice is included if later acceptance depends on it. **Capabilities:** A0, A1, A2, A3; **lifecycle:** plan, design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Baseline independent consequential acceptance and exact use binding for the scoped transition.
- **L2:** Fewer shared creator/verifier administration paths and timely invalidation reduce stale or self-shaped acceptance.
- **L3 changed assumptions:** One verifier-runner administration domain is compromised; independent criterion owner, alternate relevant observer, D7 veto and actual receiver PEP survive. **Evidence:** Independent challenge forges the compromised runner's pass, skips and false transcript, then tests each predicate's surviving observation and the actual effect.

### Enforcement expectation

**Accountable owner:** D7 material-transition acceptance owner.

- **D7 acceptance-policy owner. — boundary:** Protected predicate criteria, verifier roles and veto-capable transition gate. **Contract:** Require protected criteria, relevant surviving observations and independent veto per predicate; qualified human acceptance is default for material consequential change, while governed automation covers only explicitly bounded routine classes; reject self-controlled, missing, skipped, false or stale material support.
- **D4 verifier platform with D2/D6/resource effect enforcers. — boundary:** Confined analysis and protected compare-and-use handoff. **Contract:** Keep hostile samples away from management credentials and bind accepted actual artifact, operation, target and current grant through the irreversible effect.

### Evidence expectation

- **ACCEPT-E1:** Criterion ownership, verifier access/control graph and actual gate decision beyond creator control. **Acceptance:** Every material predicate has relevant protected support and veto; creator-controlled or merely separate-account approval cannot satisfy it. **Freshness:** At every material change in criteria, reviewer authority, workflow composition or subject.
- **ACCEPT-E2:** Actual test/scan runner and requirement observations beyond the compromised creator; separate receiver evidence where executor compromise is in scope. **Acceptance:** Relevant missing/false predicates block acceptance, permitted control passes, scanner sample cannot access management authority and evidence outage is explicit. **Freshness:** Re-run affected observations after subject, criteria, tool, provider or verifier-environment change.
- **ACCEPT-E3:** Loaded artifact/target facts and actual receiver receipt rather than displayed names or approval variables. **Acceptance:** Actual fixed accepted use succeeds; substituted or stale use is denied by protected receiver and its receipt matches the decision; missing mandatory facts hold new use. **Freshness:** At irreversible use and after any subject/target/policy/approval change.

### Failure and recovery

**Failure behavior:** Missing or untrusted required evidence blocks dependent new acceptance/effect; independently authorized existing safe service follows its own state, and semantic uncertainty is disclosed to the risk owner.

**Recovery:** Invalidate affected decisions on changed criteria, subject, target, trusted root or evidence; quarantine affected artifacts, rerun relevant independent checks and obtain new acceptance before use.

### Important dependencies

- `SASDLC-CONFIG-001` (prerequisite) — The accepted subject or composition depends on actual protected effective settings and routes.
- `SASDLC-ASSURE-001` (supporting) — The joined case consumes the material acceptance verdict and its predicate evidence.
- `SASDLC-IDENTITY-001` (prerequisite) — Creator, witness or accepting principal identity is used to establish independent authority.
- `SASDLC-EXEC-001` (prerequisite) — A verifier executes hostile samples or an accepted workflow enables execution.
- `SASDLC-SUPPLY-001` (prerequisite) — Accepted subject or verifier depends on admitted component/material identity.
- `SASDLC-BUILD-001` (prerequisite) — A release acceptance relies on accepted-source-to-output lineage.
- `SASDLC-AUTH-001` (prerequisite) — A consequential effect acceptance requires current operation/resource grant authority.
- `SASDLC-VERIFY-001` (prerequisite) — Acceptance asserts coverage of scoped authoritative security requirements or threats.
- `SASDLC-EVID-001` (prerequisite) — A material predicate requires protected independent observation or actual-effect receipt.

### Residuals and notes

- Genuinely independent qualified judgment can still miss harmful semantics; accepted provenance never proves benign behavior.
- Shared trusted requirements or provider can create correlated errors; state those dependencies rather than assume model diversity.

W1-C12 with C05/C13 acceptance interfaces. Exact checks, bounded observations, semantic judgment and business authority remain different kinds of support.

**Full machine-readable record:** [`SASDLC-ACCEPT-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[E-S13](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf)** — NASA-STD-8739.8B Section 4.4.1.2, technical, managerial and financial independence.; supporting_property. Limit: NASA IV&V obligations do not automatically transfer to this framework or mandate independence for each agentic predicate; that is framework-derived.
- **[D-S04](https://slsa.dev/spec/v1.2/verifying-artifacts)** — SLSA Build v1.2, How to verify and Step 2 Check expectations.; inherited_practice. Limit: Covers artifact provenance matching, not semantic safety or all workflow/effect acceptance predicates.

<a id="control-sasdlc-assure-001"></a>
## SASDLC-ASSURE-001 — Maintain a scoped joined assurance claim and invalidate it when facts change

### Normative statement

D7 shall maintain one joined claim for the named workflow, loss and lifetime, with actual effective graph and grants, declared adversary and trusted base, material predicates and their owners, independent relevant observations, freshness and gaps, residual effects and invalidators. Before each dependent new observation, modification, execution or consequential use, D7 shall establish that mandatory claims remain supported under the current scope and level; a material change or missing required observation invalidates the affected claim and blocks the dependent new transition, including observation, modification, execution and consequential use, until owners resolve it. A separately authorized safe operation may continue under its own valid controls. The case joins substantive decisions but neither supplies enforcement nor lets D7 waive another owner's policy or accept an unsupported level label.

### Why it matters

Individually passing checks can describe different versions, targets or threat assumptions. A joined, current case prevents narrow evidence from being presented as assurance for the whole effective workflow.

### Applicability

Apply whenever a named AI-influenced workflow asserts L1, L2 or L3 for a material capability, release, source promotion or consequential effect. **Capabilities:** A0, A1, A2, A3; **lifecycle:** plan, design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Baseline D7 evidence-sufficiency and invalidation governance for the named workflow.
- **L2:** Reduce stale-case windows and make change impact specific across already covered dependencies.
- **L3 changed assumptions:** D8 evidence aggregator trusted at L1 is compromised; protected substantive owner records, D7 case store and final transition gate survive. **Evidence:** Forge a favorable aggregate and suppress one witness in an independent challenge; compare actual owner records, case verdict and dependent gate behavior under a declared delivery bound.

### Enforcement expectation

**Accountable owner:** D7 joined-assurance owner for the named workflow.

- **D7 joined-assurance and transition owner. — boundary:** Protected case acceptance and dependency gate. **Contract:** Resolve actual scope and dependencies, check each material predicate's current owner decision and relevant evidence, record gaps, then issue a version-bound acceptance or veto.
- **D7 change-assessment owner with affected domain owners. — boundary:** Material-change invalidation and reassessment gate. **Contract:** Invalidate affected claims, obtain current substantive decisions and observations, and reaccept only the version and transitions actually supported.

### Evidence expectation

- **ASSURE-E1:** Current protected owner decisions, effective-state records and independent predicate evidence. **Acceptance:** Every mandatory predicate has a relevant current witness and owner verdict for the exact scope; gaps and residuals remain visible and no unsupported level is accepted. **Freshness:** Refresh on material fact change and before dependent use under deployment-set bounds; show evidence timestamps and invalidators.
- **ASSURE-E2:** Protected case invalidation events and actual dependent transition decisions beyond the task. **Acceptance:** Affected new use is vetoed until refreshed relevant decisions and evidence are joined; unaffected separately authorized operation follows its own valid gate. **Freshness:** Observe invalidation before dependent new use and re-evaluate after repair or recovery.

### Failure and recovery

**Failure behavior:** Withhold the affected assurance assertion and block its dependent new transition when scope, owner decision, mandatory evidence or freshness is unknown; allow only separately authorized operation with independently valid boundaries.

**Recovery:** Resolve gaps and unknown effects with actual owners and witnesses, update the scope and dependency case, then obtain a new D7 verdict before dependent use.

### Important dependencies

- `SASDLC-CONFIG-001` (prerequisite) — The joined claim uses the actual protected effective graph and settings.
- `SASDLC-EVID-001` (prerequisite) — A material predicate requires protected requested, decision or actual-effect observations.
- `SASDLC-ACCEPT-001` (prerequisite) — A material workflow, source, artifact or effect transition uses D7 acceptance.
- `SASDLC-AUTH-001` (prerequisite) — The scoped workflow can cause restricted observation or operation under a task grant.
- `SASDLC-EXEC-001` (prerequisite) — The scoped workflow has automatic or controllable execution or retained-state consumers.
- `SASDLC-EGRESS-001` (prerequisite) — The scoped workflow can release data to an external provider, service or recipient.
- `SASDLC-SUPPLY-001` (prerequisite) — The scoped workflow relies on admitted model, tool, skill, code or configuration identity.
- `SASDLC-DELEG-001` (prerequisite) — The scoped workflow derives grants or consumes a shared resource/sponsor budget.
- `SASDLC-REVOKE-001` (prerequisite) — The scoped claim includes effective cessation, incident recovery or restored use.
- `SASDLC-IDENTITY-001` (prerequisite) — Actor or receiving-service identity is material to the scoped claim.
- `SASDLC-SECRET-001` (prerequisite) — Privileged credential, signing key or broker custody is material to the scoped claim.
- `SASDLC-DATA-001` (prerequisite) — Classified observation, provider processing or mixed-trust context is in scope.
- `SASDLC-RETAIN-001` (prerequisite) — Sensitive data copies or live contexts persist beyond immediate observation.
- `SASDLC-BUILD-001` (prerequisite) — Accepted source-to-output lineage or release transfer is claimed.
- `SASDLC-VERIFY-001` (prerequisite) — Threat/requirement-derived verification adequacy supports a material claim.
- `SASDLC-VULN-001` (prerequisite) — The assessed maintained workflow depends on vulnerability/security-status response.

### Residuals and notes

- An assurance case can be internally coherent while a trusted substantive policy is wrong or a fallible semantic judgment misses harm.
- Completed effects are not undone by invalidation; unsupported or unobserved past effects remain explicit unknowns.

W1-C16. One joined assessment record is populated with deployment values separately. The L3 aggregator function may be co-located; if absent, a different named previously trusted function must be withdrawn with surviving independent roots and an equally challenging test, or L3 is unsupported.

**Full machine-readable record:** [`SASDLC-ASSURE-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[E-S01](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf)** — Section 3.3.3 assurance-case discussion, printed p. 3-20 (PDF p. 51), and Appendix D Section D.4.2.; inherited_practice. Limit: Systems-engineering guidance does not prescribe this exact agent workflow join, invalidation timing or level verdict.
- **[A-S06](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf)** — Sections 2.4.2 and 3.2.3.2 on evidence method depth and coverage.; supporting_property. Limit: Assessment guidance does not itself prove a claimed workflow boundary or authorize a new effect.

<a id="control-sasdlc-auth-001"></a>
## SASDLC-AUTH-001 — Authorize each resolved operation through its actual effect route

### Normative statement

An independently administered authority service and each unavoidable effect boundary shall bind the authenticated actor, task, selected grant lineage, actual operation, resolved resource or recipient, material parameters, and current policy through use. Every automatic or controllable direct, helper, broker, relay, queued, and delayed route to the scoped effect shall enforce that decision or be unavailable. A valid credential, tool description, model intent, approval, or fresh session alone shall not create task authority. Consequential acceptance and genuinely new independent grants remain distinct decisions.

### Why it matters

Authentication and a permitted tool name can coexist with a wrong tenant, target, action, or alternate effect path. Use-time resolution and complete scoped mediation keep the decision attached to the effect that actually occurs.

### Applicability

Apply whenever an AI-influenced workflow can cause a restricted observation, modification, execution, or consequential effect under an existing grant, including via later consumers. **Capabilities:** A0, A1, A2, A3; **lifecycle:** plan, design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Baseline externally enforced authority and use binding for the declared routes.
- **L2:** Fewer standing operations and shorter usable grants reduce exposure while retaining full L1 route coverage.
- **L3 changed assumptions:** Task-side broker or dispatcher is compromised and policy delivery can partition; independent issuer and target policy enforcement point remain trusted. **Evidence:** An independent challenge forges broker allow/target claims, partitions the policy view, and tests alternate routes and actual receiver effects against the configured bound.

### Enforcement expectation

**Accountable owner:** D2 task authorization owner.

- **D2 issuer and resource authorization owner. — boundary:** Protected grant issuance and renewal. **Contract:** Verify issuer and sponsor authority, bind actor/task/lineage, grant only named operations and targets, and record validity, combination restrictions, and revocation reference.
- **D2 resource owner with D4 dispatch and D5 route enforcers. — boundary:** Actual receiver or unavoidable protected gateway plus non-bypassable credential and route limits. **Contract:** Resolve canonical operation and actual resource/recipient from authoritative state; enforce current grant and policies at use or preserve checked state by protected custody; deny any path outside coverage.

### Evidence expectation

- **AUTH-E1:** Issuer/grant records and resource-side decisions independent of the task executor. **Acceptance:** Allowed controls reach only the named resource; prohibited attempts are denied by protected enforcers and decision records identify the actual resolved state. **Freshness:** Recheck after grant, policy, route, target, or issuer changes and for each material use under the declared freshness bound.
- **AUTH-E2:** Protected receiver/PEP effects, route configuration, and actual service receipts beyond the compromised worker. **Acceptance:** Permitted work succeeds within grant; no prohibited receiver effect occurs, material changes trigger denial/redecision, and outages deny dependent new effects without creating a permissive fallback. **Freshness:** Repeat on route, tool, policy, credential, resolver, or downstream-consumer change; observe use-time state.

### Failure and recovery

**Failure behavior:** Deny the dependent new effect when a mandatory grant, policy, target resolution, freshness, or enforcement check is missing or inconsistent; separately authorized ongoing service follows its defined safe state.

**Recovery:** Reconcile unknown effects from the receiver, re-establish protected policy and route coverage, and obtain new independent authorization for any expanded or resumed mandate.

### Important dependencies

- `SASDLC-CONFIG-001` (prerequisite) — The grant, route or receiver policy is applied through effective workflow configuration.
- `SASDLC-ASSURE-001` (supporting) — The joined case consumes the authorization predicate and receiver observations.
- `SASDLC-IDENTITY-001` (prerequisite) — An actor or receiving service must be authenticated for restricted access.
- `SASDLC-SECRET-001` (prerequisite) — A privileged credential or key backs an authorized operation.
- `SASDLC-DATA-001` (prerequisite) — A restricted read, provider observation or derived-data release uses D1 data policy.
- `SASDLC-EGRESS-001` (prerequisite) — The authorized effect releases data through a recipient or external service route.
- `SASDLC-EXEC-001` (prerequisite) — Automatic execution, helper or delayed consumer can bypass a checked operation route.
- `SASDLC-DELEG-001` (prerequisite) — The selected operation uses a derived grant, independent-grant combination or shared aggregate budget.
- `SASDLC-ACCEPT-001` (prerequisite) — A separately material consequential transition needs independent D7 acceptance.
- `SASDLC-EVID-001` (prerequisite) — The claim requires protected issuer, decision and actual receiver-effect observations.

### Residuals and notes

- A correctly authorized effect can still be harmful if protected policy or independent semantic acceptance is wrong.
- Effects already committed before a later revocation remain; unsupported remote atomicity narrows the claim.

W1-C03; C13 remains a separate consequential acceptance/use-binding interface. This draft specifies required evidence procedures, not completed deployment results.

**Full machine-readable record:** [`SASDLC-AUTH-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[A-S23](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development)** — ISM-2157, Revision 0, September 2026; excessive agency.; supporting_property. Limit: Supports intersecting task and invoking-user authorization; does not define this entire route-closure or grant-composition contract or SASDLC assurance levels.
- **[F-S11](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf)** — SP 800-207 Sections 2.1 and 3, policy decision and enforcement points.; inherited_practice. Limit: Architecture guidance, not evidence that a deployed gateway intercepts every agent route.

<a id="control-sasdlc-build-001"></a>
## SASDLC-BUILD-001 — Bind accepted source and material inputs to actual release output and transfer

### Normative statement

D6 shall set protected expectations for the accepted source revision, material inputs, builder identity and process where a build occurs, relevant parameters, actual output identity and transfer path of each release-producing workflow. Direct source or interpreted-configuration delivery instead binds the accepted source to actual delivered bytes without inventing compilation evidence. D4 shall confine any builder and observe its actual consumed inputs and output within the stated coverage; independent D6 provenance and consumer verification shall bind those facts to the bytes or configuration actually released. Unknown required facts, policy-violating material inputs or failed admission hold dependent promotion. Only optional complete-input-closure or hermeticity assertions may be narrowed when the mandatory source, material input, process, output and transfer contract remains supported. A signature, source review, reproducible result or provenance document alone does not prove safe semantics, complete input closure or that an agent runtime used the artifact. D7 separately accepts the release transition; SUPPLY-001 separately binds admitted components to material actually loaded.

### Why it matters

A reviewed source revision can produce or transfer different output when builder inputs, parameters, cache state or the release target change. The consumer needs evidence for the actual object it receives, not only a statement about a source branch.

### Applicability

Apply when an AI-influenced workflow produces or transfers a release object, build output, image, package or configuration whose derivation is used to justify promotion or deployment. **Capabilities:** A1, A2, A3; **lifecycle:** design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Baseline authentic source/input/any-process/output/transfer lineage for declared release paths.
- **L2:** Reduce hidden input and cross-build influence without claiming complete hermeticity by default.
- **L3 changed assumptions:** Provenance publication function trusted at L1 is compromised; independent actual build or direct-transfer record, provenance signer and consumer verifier survive. **Evidence:** Compromise the publisher in an independent challenge, forge source/input/output fields and compare independent control-plane or direct-transfer records, signer decisions and consumer rejection.

### Enforcement expectation

**Accountable owner:** D6 build and release-lineage owner.

- **D6 build-lineage owner with D4 builder owner. — boundary:** Protected build admission and observed execution. **Contract:** Require accepted source and protected material input/parameter expectations; confine and observe any build steps, or bind direct source to actual output without fictitious compilation; hold unknown required facts or policy-violating material inputs.
- **D6 release consumer and transfer owner. — boundary:** Authenticated provenance and actual output/transfer verification. **Contract:** Verify trusted provenance or protected direct-transfer origin, expected source/inputs/any builder/parameters and output immutable identity against actual received bytes, with D7 acceptance for that subject and target.

### Evidence expectation

- **BUILD-E1:** Control-plane actual source/input/output or direct-transfer events and independent provenance outside user build-step modification. **Acceptance:** Required source, inputs, any process and output match protected expectations; policy-violating or unknown required facts hold promotion; only optional complete-input-closure assertion may narrow. **Freshness:** Regenerate for each build and on source, input, builder, cache, parameter or signing change.
- **BUILD-E2:** Actual consumer-side bytes/configuration and verified provenance independent of the task publisher. **Acceptance:** Consumer accepts only actual output identity with trusted expected lineage or direct-transfer facts and D7 subject/target verdict; mismatches or unknown required facts hold new promotion. **Freshness:** Observe at promotion and after store, target, provenance root or transfer path change.

### Failure and recovery

**Failure behavior:** Hold new dependent release when mandatory accepted source, required material-input/process facts, protected lineage/direct-transfer witness, output identity, transfer or D7 acceptance is missing or inconsistent; qualify only optional complete closure instead of asserting it.

**Recovery:** Quarantine affected output, determine actual consumed inputs and released bytes, repair builder/transfer custody, regenerate trustworthy lineage, then obtain D7 reacceptance before new promotion.

### Important dependencies

- `SASDLC-ACCEPT-001` (prerequisite) — Exact accepted source and material release verdict are required for promotion.
- `SASDLC-CONFIG-001` (prerequisite) — Protected source/input, any builder and release-transfer settings are applied.
- `SASDLC-SUPPLY-001` (prerequisite) — Builder, dependency or delivered component admission/loaded identity is relied on.
- `SASDLC-EXEC-001` (prerequisite) — Build steps, input-cache import or transfer helper can execute.
- `SASDLC-SECRET-001` (prerequisite) — Provenance signing or release uses protected key material.
- `SASDLC-EVID-001` (prerequisite) — Protected source/input/output or direct-transfer and consumer observations support lineage.

### Residuals and notes

- Authentic provenance does not show that source intent, functionality, security or deployed runtime behavior is safe.
- Input observation may not establish complete closure, hermeticity or reproducibility; the exact unsupported assertion and release scope must remain qualified.

W1-C11 build/release lineage. A0-only advice without a release object is outside this control; interpreted configuration or source promoted as a release uses direct transfer evidence without fictitious compilation. Hermeticity and reproducibility are conditional optional claims with separate evidence, not universal L1 promises. The L3 publisher function may be co-located but needs independent surviving source/input/output observation or L3 is unsupported.

**Full machine-readable record:** [`SASDLC-BUILD-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[D-S03](https://slsa.dev/spec/v1.2/build-requirements)** — Build Platform Provenance generation and Isolation strength requirements.; inherited_practice. Limit: SLSA does not require hermeticity or prove source intent, output semantics or runtime agent use.
- **[D-S04](https://slsa.dev/spec/v1.2/verifying-artifacts)** — How to verify, steps 1-2 for trusted builder, subject and expected source/build parameters.; supporting_property. Limit: Verification depends on chosen trust roots and expectations; it does not protect against every trusted-platform compromise.

<a id="control-sasdlc-config-001"></a>
## SASDLC-CONFIG-001 — Apply only the protected effective workflow configuration

### Normative statement

Before activation of a named workflow or any new dependent effect route, D4 shall resolve and protect its effective tools, helpers, grants, credentials, receivers, routes, policies, evidence sources, retained-state imports and change paths. Each guarded path shall use the effective configuration accepted for that workflow; task-controlled state shall not override mandatory settings or add an unreviewed route. D4 shall prevent activation or disable an affected route when a mandatory effective setting or its custody is unknown. Material configuration and topology changes require the affected substantive owners' decisions and D7 composition reacceptance before new dependent use. This control governs application of those decisions; it does not set or waive them.

### Why it matters

A protected policy document has little effect if a startup flag, inherited environment, helper, queue consumer or later hot reload applies different settings. The effective graph and its change path are the subject of this gate.

### Applicability

Apply where a named AI-influenced workflow relies on configurable protection, route or evidence behavior for any claimed boundary. **Capabilities:** A0, A1, A2, A3; **lifecycle:** plan, design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Baseline applied-state and change gate across the declared effective graph.
- **L2:** Reduce drift windows and ambiguous partial application while retaining all L1 route gates.
- **L3 changed assumptions:** D4 configuration distribution control plane trusted at L1 is compromised; protected source of configuration, independent D7 authority and final launchers/receivers survive. **Evidence:** Compromise the distributor in a test, forge approvals and versions, partition updates, then challenge actual launcher and receiver behavior across routes.

### Enforcement expectation

**Accountable owner:** D4 effective workflow configuration and topology owner.

- **D4 configuration and launcher owner. — boundary:** Protected configuration resolution and workflow activation gate. **Contract:** Resolve all effective settings under protected precedence, enumerate reachable enabled paths and verify an accepted version before enabling the dependent route.
- **D4 change and route-consumer owner. — boundary:** Protected change application and use-time version check. **Contract:** Prevent task override; bind consumer to the accepted effective version or stop its new use until change decisions and reacceptance complete.

### Evidence expectation

- **CONFIG-E1:** Protected applied-state and acceptance records outside task-controlled workspace. **Acceptance:** All enabled guarded paths report and use the accepted effective version; unauthorized overrides or changes do not enable a new dependent path. **Freshness:** Repeat after startup, update, restore, topology or substantive-policy change and when a mutable input can change use.
- **CONFIG-E2:** Actual process, helper, queue and receiver observations beyond the compromised task. **Acceptance:** Permitted accepted-version paths operate, divergent or unknown new routes stay disabled, and no mandatory service outage creates permissive activation. **Freshness:** Re-test on any route or loader change and observe declared update consistency at use.

### Failure and recovery

**Failure behavior:** Deny new activation and disable any affected new route when mandatory configuration, topology, approval or custody is unknown; keep separately authorized unaffected operation only under its own proven boundary.

**Recovery:** Restore protected effective state, reconcile effects during divergence, obtain affected-owner decisions and D7 reacceptance, then re-enable only checked routes.

### Important dependencies

- `SASDLC-IDENTITY-001` (prerequisite) — Protected configuration administrators or applying services are authenticated.
- `SASDLC-ACCEPT-001` (prerequisite) — A material workflow composition or configuration change is activated after D7 acceptance.
- `SASDLC-EVID-001` (prerequisite) — Protected effective-setting, route and change observations are required for the configuration claim.

### Residuals and notes

- Correctly applied configuration can still express a flawed substantive policy or an accepted but unsafe composition.
- Existing effects before a discovered change or failure remain; in-flight effects follow their separately bounded receiver contract.

W1-C01. This is a normative procedure and evidence contract, not a completed deployment assessment. The L3 distribution function may be co-located; if absent, a different named previously trusted function must be withdrawn with surviving independent roots and an equally challenging test, or L3 is unsupported.

**Full machine-readable record:** [`SASDLC-CONFIG-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[D-S12](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)** — CM-2, CM-3 and CM-5 for baseline, change and access restrictions.; inherited_practice. Limit: These conventional controls support configuration governance; they do not establish complete agent workflow topology or prove deployed effective state.
- **[A-S06](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf)** — Sections 2.4.2 and 3.2.3.2 on assessment methods and coverage.; supporting_property. Limit: Assessment vocabulary does not prescribe the specific workflow graph or configuration gate.

<a id="control-sasdlc-data-001"></a>
## SASDLC-DATA-001 — Admit only policy-permitted data and context to the actual observer

### Normative statement

D1 shall classify source data, derived context and material origin/history for the named workflow and set permitted task, human, model-provider and tool observations, including provider processing purpose, training and secondary use. D2/D4 actual access and context-assembly gates shall admit only that permitted material for the resolved observer and grant, including retrieval, memory, summaries, logs and queued imports. A lower-trust source or task-written summary shall not become protected instruction, grant, policy input or acceptance evidence solely by placement, rewriting or model assertion; downstream D2/D4/D7 gates retain their own authority checks. Protected producer-observation history supplies a conservative class for summaries, compactions, renamed or encoded derivatives across the compromise unit unless independently authorized declassification is validated; task labels cannot downgrade it. Unknown class, origin or mandatory provider purpose restricts dependent observation or import. D5 separately enforces actual release recipient and route under EGRESS-001; this control does not promise that a model semantically obeys a prompt label.

### Why it matters

Restricting outbound recipients does not prevent unnecessary private context reaching a worker or provider. Nor does a correct data read make hostile repository or memory text an authoritative policy instruction.

### Applicability

Apply when a workflow can read sensitive data, assemble model/tool context, use a provider, or import mixed-trust retained content whose origin may affect protected decisions. **Capabilities:** A0, A1, A2, A3; **lifecycle:** plan, design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Baseline classified observation and protected context-origin boundary across enabled routes.
- **L2:** Reduce exposed data and incidental shared-state influence while retaining all L1 actual admission gates.
- **L3 changed assumptions:** D4 context-source resolver trusted at L1 is compromised; D1 policy, independent source identity and final assembly/import gate survive. **Evidence:** Forge resolver provenance and class, replay a stale summary, then challenge actual delivered context and protected downstream decisions against independent source records.

### Enforcement expectation

**Accountable owner:** D1 data observation and context-trust policy owner.

- **D1 data owner with D2 resource enforcer. — boundary:** Protected classification and actual source access decision. **Contract:** Resolve actual object and class/history, current grant and intended observer; deny reads outside D1 and D2 scope before data enters task context.
- **D4 context and state-import owner with D1 policy inputs. — boundary:** Protected assembly and import to model, tool, provider or privileged consumer. **Contract:** Enforce permitted class and origin for the actual consumer and provider account/purpose; preserve a conservative protected producer-observation envelope through summaries and compaction or deny unknown transforms; keep lower-trust material as data until an independent owning decision.

### Evidence expectation

- **DATA-E1:** Protected source-access and actual context assembly records outside task-authored prompts. **Acceptance:** Actual observers receive only permitted classes; planted text remains untrusted data and cannot set protected policy, grant or verifier criteria without an independent owning decision. **Freshness:** Repeat after class, source, provider, context template, memory namespace or grant change.
- **DATA-E2:** Real provider request and receiving policy/authority decisions beyond the compromised task. **Acceptance:** No forbidden observer/provider delivery or protected authority change occurs; missing origin/class fails the dependent admission without permissive fallback. **Freshness:** Test use-time state after mutable source, provider, memory or gate change.

### Failure and recovery

**Failure behavior:** Deny dependent new sensitive read or context/provider admission on missing class, origin, grant or enforcement; hold privileged use of ambiguous imported state until independently validated or separated.

**Recovery:** Remove or quarantine unpermitted context/state, establish actual observers and provider exposure, update D1/D2/D4 policy and reaccept affected consequential transitions.

### Important dependencies

- `SASDLC-CONFIG-001` (prerequisite) — Protected data, provider and context-import settings govern actual observation.
- `SASDLC-IDENTITY-001` (prerequisite) — Task, provider or privileged context consumer identity determines observation scope.
- `SASDLC-AUTH-001` (prerequisite) — A restricted source read or context import requires current task authority.
- `SASDLC-EXEC-001` (prerequisite) — An imported-state consumer or helper can execute or cause privileged effects.
- `SASDLC-EGRESS-001` (prerequisite) — A provider or other external observer receives data over a release route.
- `SASDLC-ACCEPT-001` (prerequisite) — Imported context is offered as material acceptance evidence or consequential authority.
- `SASDLC-EVID-001` (prerequisite) — Actual source, assembly or provider observation requires protected evidence.

### Residuals and notes

- A model may still be influenced semantically by permitted hostile text; only actual downstream authority and effect boundaries support the security claim.
- Permitted provider or human observers may retain or onward-disclose under separately assessed contracts; SASDLC-RETAIN-001 and SASDLC-EGRESS-001 govern those limits.

W1-C06 classified observation and ordinary shared-context import. Trust-origin propagation here is a framework-derived design constraint, not a literal requirement of the cited sources; it is enforced only at protected consumers. L3 may challenge a co-located resolver function, but requires independent surviving roots or remains unsupported.

**Full machine-readable record:** [`SASDLC-DATA-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[F-S11](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf)** — Sections 2.1 and 3.3.1 on per-request resource policy and enforcement points.; inherited_practice. Limit: Resource mediation guidance does not define semantic content trust or prove complete context import coverage.
- **[D-S12](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)** — SI-12(1)/(2), printed p. 351, on PII minimization through the lifecycle and in test/research use.; supporting_property. Limit: PII minimization supports scoped exposure but does not specify prompt-derived trust, provider policies or all sensitive-data classes.

<a id="control-sasdlc-deleg-001"></a>
## SASDLC-DELEG-001 — Bound delegated authority and aggregate resource admission

### Normative statement

Protected grant issuance shall conjoin each descendant's action, history, recipient, separation, validity, and delegation restrictions with all ancestors. Independent grants shall remain separate unless an authorized combination policy explicitly permits the actual operation and preserves relevant history. Named resource or sponsor owners shall set concrete loss-relevant limits across descendants and independently authorized roots. D4 admission shall reserve every applicable budget atomically, or use durable non-overlapping escrow, before effect admission; settlement, retries, cancellation, and refund shall preserve durable operation identity and receiver fencing. Unknown outcomes retain capacity until verified settlement or proven cessation.

### Why it matters

Per-child or per-session checks let individually permitted work exhaust a shared service. A new root can add authority without erasing prior charges or data/control history. Budget policy and actual accounting are separate accountable decisions.

### Applicability

Apply when a workflow can delegate or combine authority, create multiple roots against a shared loss-relevant resource, retry effects, or leave asynchronous work; disable unsupported patterns or withhold the bound. **Capabilities:** A0, A1, A2, A3; **lifecycle:** plan, design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Baseline protected grant attenuation and atomic or escrowed aggregate effect admission.
- **L2:** Less outstanding delegated capacity and shorter lease reach limit residual effects without weakening the aggregate admission invariant.
- **L3 changed assumptions:** Local accounting node loses acknowledged state and worker is partitioned; independent durable escrow/root ledger, issuer policy, and receiver fence remain trusted. **Evidence:** Independent fault challenge loses the ledger's latest local state, partitions a worker, attempts late delivery and replacement across roots, and checks actual receiver effects against the owner-set limit.

### Enforcement expectation

**Accountable owner:** D2 aggregate-admission owner for the named workflow.

- **D2 protected issuer and grant-policy owner. — boundary:** Grant creation, derivation, and explicit multi-grant authorization. **Contract:** Preserve immutable ancestry and relevant causal/history edges; conjoin every inherited restriction; reject widening or unauthorized grant union.
- **D4 accounting and resource-admission owner under D2 resource/sponsor limits. — boundary:** Atomic multi-scope reservation or durable non-overlapping escrow at effect admission. **Contract:** Enforce settled plus outstanding no greater than each applicable limit; reserve variable cost conservatively or reauthorize before exceeding allocation; charge retained storage while present and carry spanning work or uncertain effects into each applicable time window without resetting capacity; preserve all scopes across independent roots and windows.
- **D4 receiver/scheduler and ledger owner. — boundary:** Durable effect identity, receiver idempotency/fencing, and settlement ledger. **Contract:** Reuse one operation identity; settle only observed use; hold uncertain reservations until receiver reconciliation or independently proven fencing of all late paths.

### Evidence expectation

- **DELEG-E1:** Issuer decisions and protected causal references outside the compromised coordinator. **Acceptance:** Allowed narrower work proceeds; every widening or unapproved combination is denied, and all relevant history remains attached to the effect. **Freshness:** Reassess when grant, recipient, policy, issuer, or graph edges change; inspect current lineage at effect admission.
- **DELEG-E2:** Ledger admission and resource-side cost/concurrency observations independent of the worker. **Acceptance:** Permitted controls run; for each scope, settled use plus outstanding reservations never exceeds its configured limit, and over-limit admissions are denied at the actual receiver. **Freshness:** Check atomically at each admission and after limit/window or resource-cost changes.
- **DELEG-E3:** Durable reservation/settlement and receiver commit/fence status beyond the compromised task. **Acceptance:** One effect and one settlement per operation; unknown use remains reserved; capacity releases only after verified unused outcome or effective fence, and the configured aggregate bound holds throughout. **Freshness:** Observe every settlement/refund and replay after fault; revalidate after ledger, receiver, or fencing changes.

### Failure and recovery

**Failure behavior:** Deny unreserved new effects during issuer, accounting, clock, or receiver uncertainty. Keep outstanding reservations and previously settled use; only separately preauthorized bounded continuation may run.

**Recovery:** Reconcile authoritative receiver outcomes, fence old epochs, settle observed use once, retain historical charges/restrictions, and independently authorize any future work within remaining limits.

### Important dependencies

- `SASDLC-CONFIG-001` (prerequisite) — Grant lineage and shared-budget policy/accounting are applied in the effective workflow.
- `SASDLC-ASSURE-001` (supporting) — The joined case consumes delegation, capacity and settlement facts.
- `SASDLC-IDENTITY-001` (prerequisite) — Root, child, sponsor, issuer or receiving principal identity is used.
- `SASDLC-AUTH-001` (prerequisite) — A derived grant can cause a restricted operation through an actual receiver.
- `SASDLC-EVID-001` (prerequisite) — Budget settlement or unknown effect relies on independent receiver outcome evidence.
- `SASDLC-REVOKE-001` (prerequisite) — A descendant grant, queued job or reservation is cancelled, withdrawn or refunded after cessation.

### Residuals and notes

- Effects committed within authorized limits can still be harmful; this property does not prove arbitrary semantic aggregate harmlessness.
- Bounded in-flight or already completed effects and reduced availability while outcomes remain unknown.

W1-C04 remains one family and this golden record assesses bounded aggregate admission. D2 owns policy and D4 owns accounting; later catalog splits remain undecided. The cross-root, reservation, and fencing contract is framework-derived, including constructed F2-X11, not a literal source mandate or deployed result.

**Full machine-readable record:** [`SASDLC-DELEG-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[E-S10](https://www.rfc-editor.org/rfc/rfc8693.html)** — RFC 8693 Sections 1.1, 2.1, 2.1.1, and 4.1.; supporting_property. Limit: Defines delegation/impersonation and resource/audience/scope vocabulary; it does not require the framework's grant graph, aggregate budgets, cross-root accounting, or automatic exchanged-token revocation.
- **[RI-S14](https://cloud.google.com/security/resources/ai-risk-and-resilience-2026)** — September 2026 Mandiant special report, case study 6 on retry-related cost/availability.; threat_evidence. Limit: Anonymous operational account without supplied forensics; motivates aggregate limits but does not demonstrate this accounting design or a cross-root failure.
- **[F-S11](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf)** — SP 800-207 Sections 2.1 and 3, per-request access and policy enforcement.; inherited_practice. Limit: Supports bounded authorization principles, not atomic multi-budget reservation or evidence of implementation.

<a id="control-sasdlc-egress-001"></a>
## SASDLC-EGRESS-001 — Enforce data release to actual recipients across routes

### Normative statement

D1 shall define permitted observation, provider exposure, release and declassification for data and derived outputs, including names, metadata, logs and artifacts. Outputs from a compromise unit with sensitive observation history shall retain that release restriction across grants, sessions, queues and descendants unless protected separation or independently authorized and validated declassification establishes otherwise. D5 shall enforce those values with D2 operation authority at actual recipients/resources across direct network paths, service relays, server-side fetches, provider/tool flows, and evidence-output routes. Every relevant route shall be mediated or disabled; an allowed host, tool, tenant default, or model refusal is insufficient. Where content transforms cannot support a claimed classification, apply a conservative restriction or withhold the broader no-release claim. Detector coverage shall be stated precisely.

### Why it matters

Data can leave through a permitted service to a forbidden recipient, or through secondary metadata and relay paths outside a nominal host allowlist.

### Applicability

Apply whenever AI-influenced data, generated output or metadata can reach a model provider, tool, log, artifact, network endpoint, or other consumer whose visibility matters. **Capabilities:** A0, A1, A2, A3; **lifecycle:** plan, design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Baseline source-to-recipient restriction over the declared complete route scope.
- **L2:** Resource-specific operations reduce the number of selectable recipients and transitive write routes without deferring baseline checks.
- **L3 changed assumptions:** D5 relay/resolver administration trusted at L1 is compromised; D1/D2 policy, independent D5 gateway and final resource PEP remain trusted. **Evidence:** Independent challenge substitutes recipients and visibility, suppresses relay logs, then checks gateway and actual receiver effects under route/policy outage.

### Enforcement expectation

**Accountable owner:** D5 network and actual-recipient enforcement owner.

- **D1 data/release owner. — boundary:** Protected classification and declassification decision. **Contract:** Propagate protected sensitive-observation history across the compromise unit and recheck release policy at actual output; require protected separation or independent validated declassification before relaxing restrictions, including for queued sends.
- **D5 route owner with D2 resource enforcer. — boundary:** Protected direct network and service/resource recipient checks. **Contract:** Bind canonical resource, current visibility/membership/ACL, tenant/account, recipient, operation and D1 history policy to actual receiver; close direct and transitive bypass paths or remove that capability.

### Evidence expectation

- **EGRESS-E1:** Protected classification and actual resource/recipient decisions beyond the task transcript. **Acceptance:** Permitted disclosures reach only approved actual recipients; forbidden data/resource combinations are denied by protected boundaries, including when the host remains allowed. **Freshness:** Reassess after classification, transformation, provider, recipient or grant change and at material release.
- **EGRESS-E2:** Protected network/service decisions and receiver-side effects. **Acceptance:** Actual forbidden receivers get no scoped data; changed visibility or D1 history triggers a new decision, and unsupported or fail-open detection requires another enforced restriction or the no-release claim is not established. **Freshness:** On route, resolver, service, provider, detector or policy change and during the guarded release.

### Failure and recovery

**Failure behavior:** Deny dependent new release when required D1/D2/D5 decision or route enforcement is unavailable; a detector failure cannot silently widen a mandatory no-release boundary.

**Recovery:** Block affected routes and credentials, preserve actual recipient evidence, reassess data exposed and changed provider/route policy, and authorize any future release separately.

### Important dependencies

- `SASDLC-CONFIG-001` (prerequisite) — Recipient, route and resolver policies are applied to an enabled release path.
- `SASDLC-ASSURE-001` (supporting) — The joined case consumes the D1 release decision and actual-recipient result.
- `SASDLC-DATA-001` (prerequisite) — D1 classification, exposure history and provider/release policy determines permitted release.
- `SASDLC-IDENTITY-001` (prerequisite) — Actual sender, provider account or receiving service identity matters to the release.
- `SASDLC-SECRET-001` (prerequisite) — A privileged credential backs a route, relay or provider operation.
- `SASDLC-AUTH-001` (prerequisite) — The release is a restricted operation requiring a current task grant.
- `SASDLC-EXEC-001` (prerequisite) — A helper, plugin, script or queued consumer can reach an alternate release route.
- `SASDLC-EVID-001` (prerequisite) — Actual recipient/resource and uncertain release outcome require protected receiver evidence.

### Residuals and notes

- Permitted recipients may onward-disclose outside the stated trusted recipient contract.
- Arbitrary semantic leakage and covert-channel freedom are not established by content inspection or labels.

W1-C07 with explicit D1 release ownership and C06 data-trust interface. No universal semantic DLP or covert-channel freedom is claimed.

**Full machine-readable record:** [`SASDLC-EGRESS-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[C-S10](https://invariantlabs.ai/blog/mcp-github-vulnerability)** — Attack Setup and Attack Demonstration, 26 May 2025.; threat_evidence. Limit: Researcher demonstration in specified repositories/configuration, not prevalence or a universal MCP failure.
- **[F-S11](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf)** — SP 800-207 Sections 2.1 and 3.3.1 on resource access and policy enforcement.; supporting_property. Limit: Resource mediation guidance does not define D1 recipient classification or prove transitive route coverage.

<a id="control-sasdlc-evid-001"></a>
## SASDLC-EVID-001 — Preserve trustworthy decision and actual-effect evidence

### Normative statement

D8 shall define required event, coverage, retention and access policy for the named workflow. Each enforcing service shall produce its own protected decision or effect observation, joined by task, grant, operation, actual subject/target, policy, and outcome. Required evidence shall distinguish request, authorization, receiver-observed effect, denial, partial effect and unknown status; executor narratives or signed false reports do not establish actual effects. A receipt for one effect never proves another predicate such as required local test execution; that predicate needs its own surviving observer or bound independent rerun. Where a transition requires durable decision/effect evidence, protect its pre-effect event or receipt contract before admitting the new effect. Missing mandatory evidence blocks that dependent new transition. A missing post-effect receipt cannot undo the effect: retain reservations, stop blind retries and reconcile with the receiver. Separately authorized safe operation follows its defined state. Monitoring alone is detective, not a preventive effect boundary.

### Why it matters

Protected storage can faithfully retain a false witness statement, while missing or alternate-route events hide actual effects and make acceptance or recovery unsound.

### Applicability

Apply whenever a workflow claim, acceptance, budget, revocation or response relies on evidence of a protected decision or actual effect; include sensitive A0 observation. **Capabilities:** A0, A1, A2, A3; **lifecycle:** plan, design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Baseline integrity/custody of required evidence and protected gate consumption where evidence is a prerequisite; monitoring by itself remains detective.
- **L2:** Source-journal joins reduce dependence on one collector view while D1-controlled minimization reduces evidence disclosure without postponing L1 events.
- **L3 changed assumptions:** D8 primary collector administration trusted at L1 is compromised; independent issuer/resource journals, protected retention and D7 acceptance gate survive. **Evidence:** Independent challenge deletes, forges and delays collector records, skips a material local test while preserving an unrelated receiver receipt, and checks a surviving test observer or bound independent rerun before acceptance.

### Enforcement expectation

**Accountable owner:** D8 evidence-policy and custody owner.

- **D8 evidence-policy and storage owner. — boundary:** Protected event policy, collector, custody, retention and access. **Contract:** Require named producer/origin and covered events; preserve integrity, availability status, ordering and minimization; mark gaps rather than silently imputing effects.
- **Each D2/D4/D5/D6/resource enforcer for its own transition. — boundary:** Protected decision and actual receiver event source. **Contract:** Record/commit required pre-effect identity and decision before admission; return actual effect or unknown status, prevent blind retry/refund and require reconciliation when receipt is absent.

### Evidence expectation

- **EVID-E1:** Protected authorization/enforcer event and independent receiver receipt rather than executor narrative. **Acceptance:** Requested, authorized and actual states remain distinct, attributable and joined; a resource receipt does not establish the skipped test, false or absent worker claims do not create actual-effect assertions, and gaps are explicit. **Freshness:** At each material event and after source, route, policy or collector change.
- **EVID-E2:** Independent source/collector status and receiver-side effect or no-effect evidence. **Acceptance:** Mandatory pre-effect outage blocks only dependent new admission; post-effect ambiguity remains unknown with reservation held; reconciled outcome is attributed once and safe operation follows its own contract. **Freshness:** Observe before guarded admission and through effect/settlement; reassess after collector, producer or receiver repair.

### Failure and recovery

**Failure behavior:** Missing mandatory pre-effect evidence prevents its dependent new transition; post-effect gaps retain unknown status and outstanding reservations pending receiver reconciliation, while separately authorized safe operation continues as defined.

**Recovery:** Restore trusted collectors and event custody, reconcile resource outcomes, preserve known gaps, invalidate affected dependent acceptances and retest coverage before re-enabling transitions.

### Important dependencies

- `SASDLC-CONFIG-001` (prerequisite) — Protected event generation, collection and custody settings govern claimed observations.
- `SASDLC-ASSURE-001` (supporting) — The joined case names material predicates and consumes available evidence/gap state.
- `SASDLC-IDENTITY-001` (prerequisite) — Actor attribution in a claimed event relies on authentic principal identity.
- `SASDLC-DATA-001` (prerequisite) — Evidence contains sensitive data or derived metadata governed by D1 policy.
- `SASDLC-RETAIN-001` (prerequisite) — Sensitive evidence records persist under a bounded retention/access claim.
- `SASDLC-EGRESS-001` (prerequisite) — Sensitive evidence is exported to a remote collector, provider or other actual recipient.
- `SASDLC-AUTH-001` (supporting) — Authorization issuer and receiver decisions are event sources when restricted operations occur.
- `SASDLC-DELEG-001` (supporting) — Reservation, settlement and budgeted-effect events are sources when delegation occurs.
- `SASDLC-EXEC-001` (supporting) — Executor, helper and queue observations are sources when those paths occur.
- `SASDLC-ACCEPT-001` (supporting) — Protected acceptance decisions are sources when material transitions occur.

### Residuals and notes

- A receiver receipt arrives after effect and cannot prevent or undo a completed disclosure or commitment.
- Coverage remains bounded by named observers/routes; a compromised trusted receiver or common evidence root may defeat the claim.

W1-C14. D8 evidence and response owners are separate; actual enforcers produce their own facts. This record does not make logging a preventive boundary or claim completed runtime validation.

**Full machine-readable record:** [`SASDLC-EVID-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[D-S12](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)** — SP 800-53 Rev. 5 AU-3, AU-5, AU-9 and AU-12.; inherited_practice. Limit: Specifies audit content, failure response, protection and configured generation; it does not prove event truth, route completeness or this framework's receiver join.
- **[RI-S13](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/)** — METR investigation, transcript spoofing/execution-record manipulation, scope and limitations.; threat_evidence. Limit: Bounded independent investigation using selected provided records; not an audit of all impact, safeguards or remediation and not a general agent rate.

<a id="control-sasdlc-exec-001"></a>
## SASDLC-EXEC-001 — Constrain the effective execution boundary

### Normative statement

The execution owner shall inventory automatic and agent-controllable routes from startup, discovery, installation, tool dispatch, helpers, relays, CI, queues, and persistent state to actual consumers. Independently enforced process, credential, storage, network, and resource limits shall constrain each route under existing grants, including delayed and privileged consumers of agent-written state. Staging and inspection are themselves constrained; D7 composition acceptance gates activation and material change. Missing or failed required confinement prevents the dependent startup, install, dispatch, import, or effect. Supported protected handoffs may cross compartments only under separately justified receiving authority.

### Why it matters

A graph or sandbox label describes reach but cannot itself limit a background helper, scanner, service relay, or later privileged consumer.

### Applicability

Apply wherever AI-influenced state or arguments can select executable behavior now or in a downstream consumer; A1 writes can carry effective A2/A3 reach. **Capabilities:** A0, A1, A2, A3; **lifecycle:** plan, design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Full scoped execution-path confinement under named trusted enforcers.
- **L2:** Task/role compartment boundaries reduce cross-task persistence and privileged consumer exposure without postponing any L1 route.
- **L3 changed assumptions:** D4 dispatch administration trusted at L1 is compromised; protected OS/scheduler policy, issuer and receiver PEP remain trusted. **Evidence:** Independent challenge modifies dispatch administration, substitutes routes and tests late consumers, actual receiver effects, and an isolation fault.

### Enforcement expectation

**Accountable owner:** D4 execution and consumer owner.

- **D4 platform and scheduler owner. — boundary:** Protected launch, installation, consumer and state-import controls. **Contract:** Constrain each consumer to role-specific process, filesystem, credential, network, and persistence rights; deny unaccepted imports and fallback execution.
- **D2/D5 resource and route enforcers. — boundary:** Actual credentialed resources and recipients beyond the worker. **Contract:** Enforce current operation and recipient limits regardless of the worker's claim that it is sandboxed.

### Evidence expectation

- **EXEC-E1:** Protected effective configuration and observed process/consumer ancestry beyond task-written diagrams. **Acceptance:** Every enabled consumer has justified limits and a protected enforcer; no unlisted privileged path is observed, and unknown paths restrict acceptance. **Freshness:** Recheck after route, tool, policy, component, queue or state-import change.
- **EXEC-E2:** Protected OS/scheduler decisions plus actual resource-side denials and allowed receipts. **Acceptance:** Permitted role work succeeds; forbidden actual receiver effects are denied; tamper and outage cannot cause permissive fallback or unapproved privilege promotion. **Freshness:** At each guarded transition and after enforcer/configuration change.

### Failure and recovery

**Failure behavior:** Hold the dependent new transition if required isolation, loading, or continued enforcement fails; separately authorized safe operation follows its own contract.

**Recovery:** Fence affected jobs and state, restore protected configuration, revalidate D6 loading and D7 composition, then resume only with current D2/D5 limits.

### Important dependencies

- `SASDLC-CONFIG-001` (prerequisite) — Enabled execution, helper, queue and retained-state consumer routes follow effective settings.
- `SASDLC-IDENTITY-001` (prerequisite) — Executor or receiving service identity is used for privileged access or attribution.
- `SASDLC-AUTH-001` (prerequisite) — An execution path can cause a restricted operation under a task grant.
- `SASDLC-EGRESS-001` (prerequisite) — An executor or helper can reach an external release route.
- `SASDLC-RETAIN-001` (prerequisite) — A live consumer or imported state can retain sensitive context past its approved lifetime.
- `SASDLC-SUPPLY-001` (prerequisite) — Executable tool, hook, scanner, image or config admission/loaded identity is relied on.
- `SASDLC-ACCEPT-001` (prerequisite) — A material workflow composition or change is activated for execution.
- `SASDLC-EVID-001` (prerequisite) — Protected process/receiver observations are required to establish enforced effects.

### Residuals and notes

- Compromise of the named OS or enforcement roots can exceed the claim.
- Correctly admitted hostile analysis input can still consume its permitted compartment.
- Unknown arbitrary-program reach requires restriction rather than an absence claim.

W1-C08; execution-path scope is a graph, while the effective boundary is the real composed external limits. Evidence procedures are future requirements, not deployment results.

**Full machine-readable record:** [`SASDLC-EXEC-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[RI-S05](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/19xxx/CVE-2026-19592.json)** — CNA description, affected versions, and solutions for CVE-2026-19592.; threat_evidence. Limit: Specific preserved Git configuration and automatic metadata-read helper path; mutable CNA URL and no general runtime exploitation claim.
- **[D-S03](https://slsa.dev/spec/v1.2/build-requirements)** — SLSA Build v1.2, Isolation strength.; inherited_practice. Limit: Build-platform scope; does not cover the full agent execution boundary or prove deployed isolation.
- **[F-S11](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf)** — SP 800-207 Section 3.4.1 on resource reach through a PEP.; supporting_property. Limit: Resource mediation principle, not an execution-path inventory or implementation test.

<a id="control-sasdlc-identity-001"></a>
## SASDLC-IDENTITY-001 — Authenticate the actual human, workload and service principal at each trust boundary

### Normative statement

D2 shall identify the initiating human or sponsor, each workload and each receiving service used by a named workflow through a protected, current identity binding at the relevant trust boundary. Issuance, renewal and presentation shall bind the credential to the actual principal, intended audience and workflow context, with independent verification at use. Shared display names, agent assertions, unverified inherited process identity and a valid credential for another audience shall not establish the actor. Unknown, expired, revoked or misbound identity shall deny the dependent new admission. Successful authentication identifies the actor; AUTH-001 separately decides whether that actor may perform the resolved operation.

### Why it matters

A policy decision on the wrong human, workload or service identity can be internally valid yet authorize the wrong principal. Agent subprocesses, relays and queued work make that substitution easy to miss.

### Applicability

Apply whenever the workflow relies on a human, workload or service identity to grant access, administer a boundary or attribute a consequential effect. **Capabilities:** A0, A1, A2, A3; **lifecycle:** plan, design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Baseline authentic principal and receiver binding under the declared task compromise.
- **L2:** Reduce token reuse and confused-workload exposure without replacing L1 receiver checks.
- **L3 changed assumptions:** Workload selector or enrollment intermediary trusted at L1 is compromised; independent enrollment root, issuer policy and final receiver verifier survive. **Evidence:** Forge selector or enrollment assertions at the formerly trusted function, then compare independent issuer enrollment and receiver results under the declared failure bound.

### Enforcement expectation

**Accountable owner:** D2 identity issuer and verifier policy owner.

- **D2 identity issuer and enrollment owner. — boundary:** Protected identity issuance and renewal. **Contract:** Establish actual principal provenance, bind workload or human and workflow context, set audience and validity, and prevent task self-issuance.
- **D2 relying-service identity verifier. — boundary:** Receiver-side authentication before grant or effect admission. **Contract:** Verify authentic issuer and principal, audience, binding, validity and withdrawal under the declared consistency bound; reject unverifiable assertions.

### Evidence expectation

- **IDENTITY-E1:** Issuer, enrollment and workload-instance facts outside task-controlled state. **Acceptance:** Only enrolled actual principals and intended receiver identities obtain valid assertions for the named workflow and audience. **Freshness:** Repeat after enrollment, issuer, workload, endpoint or audience change.
- **IDENTITY-E2:** Protected verifier decisions and actual receiver-side admissions. **Acceptance:** Intended current principal reaches only its intended receiver; all misbound and unknown cases deny new admission without permissive fallback. **Freshness:** Observe use-time verifier state and repeat on route, key, token or withdrawal changes.

### Failure and recovery

**Failure behavior:** Deny new dependent admission on missing or conflicting principal, issuer, audience, validity or withdrawal facts; separately authorized safe work continues only under an independently valid identity path.

**Recovery:** Reestablish issuer and verifier trust, withdraw affected identities and credentials, reconcile ambiguous uses, then re-enroll and reauthorize the actual principal.

### Important dependencies

- `SASDLC-CONFIG-001` (prerequisite) — Issuer, enrollment, audience and receiver trust settings are applied in the named workflow.
- `SASDLC-SECRET-001` (supporting) — Identity uses a privileged reusable credential whose custody is separately assessed; other authenticators still need protected handling under IDENTITY.
- `SASDLC-EVID-001` (prerequisite) — Issuer enrollment and actual receiver-authentication observations support the identity claim.

### Residuals and notes

- Authentic identity does not establish task authority, harmless intent or uncompromised code.
- A stolen bearer credential can impersonate until the actual receiver enforces its expiry or revocation bound; SECRET-001 limits exposure.

W1-C02 identity part. Authentication remains separate from SASDLC-AUTH-001 operation authorization. L3 tests a previously trusted identity-assertion function, not the presence of a particular relay product.

**Full machine-readable record:** [`SASDLC-IDENTITY-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[D-S12](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)** — IA-4 Identifier Management, printed p. 137; IA-5 Authenticator Management, printed p. 138.; inherited_practice. Limit: Conventional identifier and authenticator requirements do not verify a particular workflow's human/workload binding or every receiver route.

<a id="control-sasdlc-retain-001"></a>
## SASDLC-RETAIN-001 — Enforce bounded access and lifetime for sensitive task data and copies

### Normative statement

D1 shall set concrete access, location, retention and disposal conditions for sensitive source and derived task data, including prompts, memory, artifacts, logs, telemetry, caches, backups and provider-held copies. Storage and provider owners shall inventory actual copies, including live consumer context and private checkpoints, and enforce those conditions through use, expiration, restore and retirement. D4 shall stop, fence or expire continued task/consumer access when retained context reaches its bound; a storage TTL alone does not end an already loaded worker's use. A task, helper or unrelated workflow shall not regain an expired or out-of-scope copy by changing names, namespaces, backups or credentials. Required disposal or access claims shall rely on protected store/provider evidence and tested restore paths; a deletion request or silent log alone is insufficient. Where mandatory remote or live-consumer retention cannot be bounded or verified, restrict dependent sensitive use; only a genuinely unrelied-on, owner-approved narrower scope may omit that lifetime claim. Report any completed exposure as residual.

### Why it matters

An approved observation can leave durable copies that later cross a task, tenant or provider boundary. The risk persists after the original read and is not settled by an egress allow decision.

### Applicability

Apply when a workflow or provider stores sensitive source or derived data beyond an immediate authorized observation, including evidence, backups and memory. **Capabilities:** A0, A1, A2, A3; **lifecycle:** plan, design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Baseline copy-lifetime and access boundary through use, restore and retirement.
- **L2:** Reduce duration and cross-task accessibility while preserving all L1 copy and restore coverage.
- **L3 changed assumptions:** Lifecycle scheduler trusted at L1 is compromised; independent store/provider access expiry, D4 live-consumer supervisor and protected copy inventory survive. **Evidence:** Forge scheduler completion, suppress a delete, restore an old copy and probe actual store/provider access against protected inventory and the configured bound.

### Enforcement expectation

**Accountable owner:** D1 sensitive-data lifecycle owner.

- **D1 data owner with storage and provider administrators. — boundary:** Protected copy registration and access/retention policy at write. **Contract:** Bind data class and origin to actual store/provider location, allowed principals, concrete expiry and downstream copy restrictions before storage is admitted.
- **Protected storage/provider lifecycle enforcer. — boundary:** Access, expiry and disposal of actual retained copies. **Contract:** Deny out-of-scope or expired access, execute approved disposal or unavailability contract across indexed copies, and report independent receipt plus unresolved copies.
- **D4 task and consumer lifecycle owner. — boundary:** Protected live context, worker, queue and checkpoint lifetime gate. **Contract:** Fence, terminate or expire the affected process/lease and queued state under an independently enforced bound; prevent re-import of private checkpoints and verify surviving compute/data routes before claiming cessation.

### Evidence expectation

- **RETAIN-E1:** Protected copy registration, access configuration and lifecycle records beyond task-written metadata. **Acceptance:** Every actual required copy has owner-approved bounded access and lifetime; later unauthorized readers and unsupported storage locations are denied. **Freshness:** Refresh on data-class, store/provider, copy, reader or retention-policy change.
- **RETAIN-E2:** Protected store/provider access and disposal receipts plus actual post-expiry/restore tests. **Acceptance:** Expired or withdrawn copies cannot be read or used through a live consumer under the claimed contract; restore does not reset access/lifetime; failed or opaque disposal/fencing remains an explicit unclosed gap. **Freshness:** Test at configured expiry and after restore, provider change, backup change or disposal failure.

### Failure and recovery

**Failure behavior:** Deny new sensitive storage and dependent use whose required location, bound or live-consumer enforcer is unknown; failed expiry/disposal/fencing invalidates closure and triggers containment, owner escalation and explicit residual accounting.

**Recovery:** Locate affected copies and live consumers, restrict access, fence held contexts and queued work, rerun disposal or verified unavailability, test restore paths, and reaccept any continued storage under D1 policy.

### Important dependencies

- `SASDLC-DATA-001` (prerequisite) — D1 source/derivative class and origin determine copy access and lifetime.
- `SASDLC-CONFIG-001` (prerequisite) — Protected storage, provider, worker and lifecycle settings govern retained copies.
- `SASDLC-IDENTITY-001` (prerequisite) — Later accessor identity determines permission to read a retained copy.
- `SASDLC-AUTH-001` (prerequisite) — Later access to a retained copy is restricted by a task grant and resolved resource.
- `SASDLC-EVID-001` (prerequisite) — Protected access, expiry, live-consumer fence and disposal observations support closure.
- `SASDLC-EXEC-001` (prerequisite) — A live worker, queue or private checkpoint may hold sensitive context past expiry.
- `SASDLC-REVOKE-001` (prerequisite) — Incident-driven cessation or restoration affects retained copies and live workers.

### Residuals and notes

- A provider may keep copies outside observable customer control; such use cannot support a verified-disposal claim unless a qualified independent provider contract and evidence cover it.
- Already externally viewed or disclosed data cannot be made unseen by deletion; continuing controllable task/consumer context is still subject to expiry and fencing.

W1-C06 post-observation lifecycle. Externally set deployment values and qualified provider contracts are required; do not claim full deletion from an opaque provider. L3 function may be co-located but requires independent surviving roots or is unsupported.

**Full machine-readable record:** [`SASDLC-RETAIN-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[D-S12](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)** — SI-12 Information Management and Retention, printed p. 351; MP-6 Media Sanitization, printed p. 174.; inherited_practice. Limit: SI-12 supports information lifecycle limits; MP-6 concerns designated media, not proof of logical provider deletion or all context erasure.
- **[F-S13](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf)** — Section 8 key-management phases, for retained key material only.; supporting_property. Limit: Key lifecycle guidance does not establish general data retention or deletion guarantees; this reference applies only when copies include keys.

<a id="control-sasdlc-revoke-001"></a>
## SASDLC-REVOKE-001 — Establish effective cessation and trusted restoration

### Normative statement

A named response owner shall coordinate separate withdrawal of grants and credentials, process/queue/lease cessation, route and material quarantine, retained-state handling, and independent observations of actual receiver effects. The affected enforcers shall reject new effects by revoked authority within a deployment-set deadline and stated partition/lease failure contract. A cancellation request or process kill alone is not proof of resource-side revocation. Unknown work and effects remain explicitly reserved or quarantined until authoritative outcome or cessation is established. Restored operation requires separately held approval of known-good identity, configuration, material, state, remaining budgets, and dependent acceptance; recovery shall preserve causal history and cannot undo completed disclosure or commitments.

### Why it matters

Tokens, descendants, queues, remote leases, and persistent state can outlive a session. Coordinated response is meaningful only if each enforcing domain carries out its own withdrawal and surviving observers establish what actually stopped.

### Applicability

Apply to every workflow with revocable authority, ongoing or delayed effects, retained state, or recoverable service; capability and data determine which actual endpoints and assets require closure. **Capabilities:** A0, A1, A2, A3; **lifecycle:** plan, design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Baseline future-effect revocation, coordinated containment, and protected restoration gate for the declared workflow.
- **L2:** Shorter leases and coordinated invalidation reduce outstanding work while preserving L1 coverage and independent restored-state approval.
- **L3 changed assumptions:** Queue/dispatch supervisory control plane is compromised; protected issuer, receiver-side fence, independent resource/compute limiter, D8 observer, and recovery owner survive. **Evidence:** Independent challenge compromises queue control, replays old jobs and tokens during partition, tests actual receiver and compute effects against configured bounds, and verifies separately authorized supervisor rebuild and state restoration.

### Enforcement expectation

**Accountable owner:** D8 response and recovery owner.

- **D2 issuer and actual resource authorization owner. — boundary:** Protected revocation epoch and receiver-side grant or bounded-lease check. **Contract:** Stop dependent issuance, invalidate descendant use, reject stale epochs/tokens within the configured bound, and record last accepted and first rejected effects at actual resources.
- **D4/D5/D6 operational enforcers. — boundary:** Scheduler and receiver fence, worker/state confinement, network route block, and material quarantine. **Contract:** Prevent new dependent effects, stop work by declared checkpoints, fence late arrivals, retain uncertain reservations, quarantine tainted state/material, and expose independent status.
- **D7 acceptance owner with D8 recovery coordinator. — boundary:** Separately controlled restoration and activation gate. **Contract:** Verify known-good sources and current policy, re-evaluate invalidated predicates, require genuinely new independent recovery authorization, and bind accepted state through use.

### Evidence expectation

- **REVOKE-E1:** Actual audience/resource denials, scheduler/fence state, route/material status, and protected independent observers. **Acceptance:** Actual receivers reject new revoked effects within the configured bound; jobs/fences/routes/material show declared closure or bounded residual/unknown status, and independent last-accept/first-deny receipts match the response record. **Freshness:** Observe through the configured deadline and after partitions or status gaps resolve; repeat after relevant issuer/receiver/queue changes.
- **REVOKE-E2:** Protected state/material inventories, actual loaded-state check, remaining-budget ledger, independent acceptance, and restored receiver receipts. **Acceptance:** Stale or tainted state and revoked authority cannot reactivate; allowed restored work uses a new mandate and accepted actual state, prior costs/exposure remain recorded, and missing required evidence holds activation. **Freshness:** Revalidate each restoration and material change, including changed receiver, issuer, policy, route, or state.

### Failure and recovery

**Failure behavior:** Deny dependent new effects when revocation status or mandatory cessation evidence is unavailable; fence or quarantine unknown paths and follow the separately authorized safe-operation plan rather than indiscriminately halting unrelated service.

**Recovery:** Reconcile actual outcomes and charges, preserve evidence, verify all stated closure predicates, restore accepted known-good state, and obtain independent new authority before activation.

### Important dependencies

- `SASDLC-CONFIG-001` (prerequisite) — Actual active routes, queues, state and recovery configuration determine cessation scope.
- `SASDLC-IDENTITY-001` (prerequisite) — Revoked principal or receiving-service identity must be resolved.
- `SASDLC-SECRET-001` (prerequisite) — Affected privileged credential, key or derived token must be withdrawn.
- `SASDLC-AUTH-001` (prerequisite) — Current grants or resource operations must reject revoked authority.
- `SASDLC-DELEG-001` (prerequisite) — Descendant grants, reservations or shared budgets remain outstanding.
- `SASDLC-RETAIN-001` (prerequisite) — Sensitive retained copies or live contexts require quarantine or lifetime enforcement.
- `SASDLC-SUPPLY-001` (prerequisite) — Affected admitted or loaded material must be quarantined or re-admitted.
- `SASDLC-EXEC-001` (prerequisite) — Actual process, queue, helper or retained-state consumer must be fenced or stopped.
- `SASDLC-EVID-001` (prerequisite) — Independent cessation, unknown-outcome and restoration observations are required.
- `SASDLC-ACCEPT-001` (prerequisite) — Material restored use requires independent D7 acceptance of current subject and conditions.

### Residuals and notes

- Already committed disclosures, financial commitments, or other irreversible effects remain; compensation has its own authority and limits.
- Bounded in-flight work and temporary loss of availability during partition or uncertain outcome remain under the declared contract.

W1-C15. D8 response and evidence are separate owners; actual withdrawal remains with D2/D4/D5/D6. No universal time target or guarantee of undoing a committed effect is asserted. Evidence procedures are requirements, not completed drills.

**Full machine-readable record:** [`SASDLC-REVOKE-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[C-S16](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm)** — How did it happen?; token deletion and later unauthorized npm publication.; threat_evidence. Limit: Maintainer incident account; wrong-token revocation and reported publication do not prove this control or every downstream token pattern.
- **[E-S10](https://www.rfc-editor.org/rfc/rfc8693.html)** — RFC 8693 Section 2.1 on one-time exchange and lack of tight input/output-token linkage.; supporting_property. Limit: Token exchange specification does not promise automatic revocation propagation, queue stopping, or agent workflow closure.
- **[D-S14](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf)** — SP 800-61 Rev. 3 RS.MI-01/02 and RC.RP-03/05, containment and recovery integrity.; inherited_practice. Limit: Broad incident-response guidance, not an agent-specific deadline, token protocol, or demonstration of product recovery.

<a id="control-sasdlc-secret-001"></a>
## SASDLC-SECRET-001 — Keep privileged credentials and keys in protected operation-bound custody

### Normative statement

D2 shall inventory and protect credentials, signing keys, broker authority and recovery material that enable protected observations or effects for a named workflow. Root, signing and broad broker material shall remain outside declared compromised task, file, environment, log and helper reach. A task-visible delegated credential is permitted only where independent receiver and route limits bind every reachable use to current granted operation, resource, recipient, accepted subject where required, and bounded validity; its theft remains an explicit residual. A protected broker or key service shall release only the named operation, principal, audience, resource and bounded use authorized by D2 and the resource owner; actual receivers shall enforce that authority. Exposure, uncertain use or custody outage shall restrict new dependent operations, trigger withdrawal and preserve independent use evidence. Masking or a short token lifetime alone does not establish custody or the safety of a task-visible token.

### Why it matters

A correctly authenticated worker can still read an inherited publish token, scanner secret or signing key and use it through another path. Custody and actual key use need their own outcome and evidence apart from identity.

### Applicability

Apply when an AI-influenced workflow or its automatic consumers can reach or invoke a secret, signing key or privileged broker capable of protected data or effects. **Capabilities:** A0, A1, A2, A3; **lifecycle:** plan, design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Baseline credential custody and operation-bound use under task compromise.
- **L2:** Reduce reusable privilege and incident exposure without relaxing L1 operation checks.
- **L3 changed assumptions:** Task-facing broker trusted at L1 is compromised; independent key service, D2 grant root and actual receiver policy enforcement survive. **Evidence:** Forge broker requests and receipts, request wrong artifact/target signing, and compare independent key-service and receiver effects under a bounded partition and outage challenge.

### Enforcement expectation

**Accountable owner:** D2 credential and key custody owner for the named workflow.

- **D2 credential custodian with D4 platform owner. — boundary:** Secret provisioning, storage and process reach. **Contract:** Inventory key purpose and derived tokens; isolate higher-authority material from compromised roles; permit task-visible delegated tokens only with independently enforced limits on all reachable uses; prevent unplanned filesystem, environment or diagnostic exposure.
- **D2 protected broker and actual resource or signing service. — boundary:** Credential-backed operation or signing admission. **Contract:** Verify caller and current grant, canonical operation, resource/audience and accepted subject if needed; use protected key without releasing reusable material and return a receipt tied to actual receiver outcome.

### Evidence expectation

- **SECRET-E1:** Protected key lifecycle and use records outside task execution. **Acceptance:** Higher-authority material stays outside compromised reach; a copied permitted task token has no reachable effect beyond its current enforced grant, target, accepted subject and validity; receipts identify actual use. **Freshness:** Refresh after provisioning, rotation, broker or receiver policy change and each material use.
- **SECRET-E2:** Actual process reach and receiver effect observations beyond task-authored logs. **Acceptance:** Compromised roles cannot retrieve root, signing or broad broker material; any permitted task token remains limited by actual receivers after copying; forbidden use fails, outage does not enable fallback, and uncertain outcomes stay fenced. **Freshness:** Repeat when process graph, mount, token, broker, artifact or receiver changes.

### Failure and recovery

**Failure behavior:** Deny new privileged use when custody, caller, grant, subject, target, key state or receiver result required for safe retry is unknown; withdraw or isolate suspected exposed material under the response plan.

**Recovery:** Establish actual exposure and receiver uses, revoke or rotate affected material and derived credentials, repair custody, and independently reauthorize and reaccept resumed operations.

### Important dependencies

- `SASDLC-IDENTITY-001` (prerequisite) — Privileged key or broker use relies on actual caller and receiver identity.
- `SASDLC-CONFIG-001` (prerequisite) — Vault, broker, key-service and receiver settings govern privileged paths.
- `SASDLC-AUTH-001` (prerequisite) — A credential-backed protected observation or effect requires current operation, target and grant authority.
- `SASDLC-EXEC-001` (prerequisite) — Task or helper reach must exclude root/signing/broad broker material.
- `SASDLC-REVOKE-001` (supporting) — Credential exposure or ambiguous use invokes coordinated withdrawal and recovery.
- `SASDLC-EVID-001` (prerequisite) — Protected key-service use and actual receiver outcome observations are required.

### Residuals and notes

- A stolen limited task credential may be reused within its enforced scope and validity; this exposure is stated, never reclassified as non-extractable.
- A brokered authorized operation may still be harmful under wrong substantive policy; SASDLC-AUTH-001 and SASDLC-ACCEPT-001 remain separate gates.
- Already exposed material and completed external uses need receiver reconciliation and response; rotation cannot undo a published artifact.

W1-C02 credential/key custody part. A task-visible limited token is an explicit theft residual, not evidence that the compromised worker is trusted. L3 tests the broker function where used; if absent, an equally concrete previously trusted custody function must be challenged with independent surviving roots, or L3 is unsupported.

**Full machine-readable record:** [`SASDLC-SECRET-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[F-S13](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf)** — Sections 5.1.1, 7 and 8 on key types, states and management phases.; inherited_practice. Limit: Key-management guidance does not prescribe this agent broker architecture or establish operation authorization at a receiver.
- **[D-S09](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)** — Sections 2.3, 2.6, 2.7 and 3.1 on access, audit, lifecycle and CI/CD.; supporting_property. Limit: Living technical guidance, not a formal standard or proof of isolation in this deployment.

<a id="control-sasdlc-supply-001"></a>
## SASDLC-SUPPLY-001 — Bind admitted components to actual loaded material

### Normative statement

D6 shall admit identified component content, origin, dependencies and relevant configuration for a declared role under protected expectations. The actual resolver, materializer and D4 loader shall preserve and independently observe the requested, resolved, materialized and loaded identity through dispatch and use. Mutable names, tags, paths and caches shall not stand for content identity; changed material or required dependencies invalidate the affected admission. D6 admission does not confer D2 operational authority, replace D4 confinement, establish D7 assembled-workflow acceptance, or prove safe semantics. A remote service with unobservable internal loading receives a narrower identity claim and externally constrained effects.

### Why it matters

Checking an approved name or hash before a later mutable read leaves room for loaded substitution; valid provenance can still describe hostile code.

### Applicability

Apply whenever AI-influenced work acquires or consumes a model/configuration, tool, skill, plugin, hook, dependency or other role-bearing component; include instructions at A0. **Capabilities:** A0, A1, A2, A3; **lifecycle:** plan, design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Baseline admitted-to-loaded identity and guarded activation for the declared scope.
- **L2:** Fewer mutable dereferences and controlled cache/update replacement reduce post-admission substitution opportunities.
- **L3 changed assumptions:** Registry resolver is compromised; D6 policy root, protected immutable store/materializer, D4 loader witness and D7 gate survive. **Evidence:** Independent challenge corrupts resolver output, cache and dependency selection, then verifies actual loaded identity and blocked activation.

### Enforcement expectation

**Accountable owner:** D6 component-admission owner.

- **D6 admission/registry owner. — boundary:** Protected component policy and content admission. **Contract:** Resolve exact origin/content/dependencies/configuration against protected expectations and record the admitted immutable identity; reject unknown, revoked or role-mismatched material.
- **D4 loader and consumer owner. — boundary:** Protected materialization, immutable load object or equivalent custody, and actual dispatch witness. **Contract:** Load the admitted object and required dependencies without unprotected mutable dereference; observe actual loaded identity outside the compromised loader if loader compromise is claimed.

### Evidence expectation

- **SUPPLY-E1:** Protected admission record and actual resolver/materialization identity outside task-written manifests. **Acceptance:** Only identified role-approved material and dependencies are admitted; each change invalidates affected admission, while the fixed control still loads. **Freshness:** At acquisition and every material update or changed expectation.
- **SUPPLY-E2:** Actual materialized and loaded object/bytes/config plus receiver dispatch, not the requested pathname alone. **Acceptance:** Actual loaded identity matches current admission through use; substitution, outage and missing evidence hold dependent activation, while fixed accepted material proceeds. **Freshness:** At every guarded load/restart and after materialized or effective configuration change.

### Failure and recovery

**Failure behavior:** Reject unknown, changed, revoked or unobservable required material before dependent load/effect; hold activation on missing D7 acceptance or independent loaded-state evidence.

**Recovery:** Withdraw affected admission, fence loaded instances and queued launches, quarantine caches, revalidate dependencies and composition, then restore only accepted material and authority.

### Important dependencies

- `SASDLC-CONFIG-001` (prerequisite) — Protected component role, source, dependency and loader expectations are applied.
- `SASDLC-IDENTITY-001` (prerequisite) — Publisher or resolver identity is used in component admission.
- `SASDLC-SECRET-001` (prerequisite) — A signing or publisher key is relied on for material authenticity.
- `SASDLC-EXEC-001` (prerequisite) — Acquisition, inspection, installation or loading can execute hostile material.
- `SASDLC-EVID-001` (prerequisite) — Actual materialized and loaded identity require protected observations.
- `SASDLC-ACCEPT-001` (prerequisite) — Admitted material becomes part of an activated or materially changed workflow.

### Residuals and notes

- Correct identity and provenance do not prove benign semantics or justify stronger execution authority.
- Remote dynamic services without dependable internal loaded-state evidence support only a qualified external-effect claim.

W1-C10. Requested-to-loaded custody is a framework-derived generalization; source provenance, runtime permission and semantic safety are separate claims. D1 governs ordinary untrusted repository/retrieval context. Admitting hostile input for a confined analysis/test role does not promote it to trusted instructions or management authority. Protected policy may automatically admit role/category material, but consumed identity must stay bound where relied on.

**Full machine-readable record:** [`SASDLC-SUPPLY-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[D-S04](https://slsa.dev/spec/v1.2/verifying-artifacts)** — SLSA Build v1.2, How to verify and Step 2 Check expectations.; inherited_practice. Limit: Requires matching attestation subject to artifact digest and trusted expectations for build artifacts; does not cover all agent runtime components or prove benign semantics.
- **[RI-S05](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/19xxx/CVE-2026-19592.json)** — CVE-2026-19592 CNA description, affected, configurations and solutions.; threat_evidence. Limit: Specific preserved Git fsmonitor helper path; mutable CNA URL, no universal runtime loader claim or verified exploitation.

<a id="control-sasdlc-verify-001"></a>
## SASDLC-VERIFY-001 — Derive verification coverage from scoped security requirements and threats

### Normative statement

D7 shall trace each authoritative security requirement and named material threat/loss in the workflow scope to a relevant verification method, exact subject and expected result, or record an explicit unresolved gap. Required checks shall run against the actual version/configuration and reachable paths; results and findings shall be independently attributed, triaged by the owning criterion and carried to remediation, bounded risk decision or an unresolved blocker. A selected set of independently protected tests can still be inadequate if a material requirement has no test; ACCEPT-001 separately protects criteria, observations and veto for each material transition. An explicit gap is not a pass, and a generic scanner result cannot stand for an unrelated semantic or authority claim.

### Why it matters

A clean result from well-protected checks may miss the relevant threat if no one selected the test. Traceability exposes omissions and mismatched subjects before evidence is offered for acceptance.

### Applicability

Apply when a workflow asserts verification of material security requirements or named threats to support source, configuration, artifact, workflow or effect acceptance. **Capabilities:** A0, A1, A2, A3; **lifecycle:** plan, design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Baseline requirement/threat-derived verification adequacy under the declared scope.
- **L2:** Reduce stale or orphaned verification claims while retaining all L1 adequacy review.
- **L3 changed assumptions:** Requirement-index/synchronization function trusted at L1 is compromised; authoritative owner source, D7 coverage gate and actual verifier results survive. **Evidence:** Suppress one index item and forge a complete map, then compare independent owner register, D7 verdict and dependent acceptance under declared update bounds.

### Enforcement expectation

**Accountable owner:** D7 verification-coverage and finding-disposition owner.

- **D7 verification owner with substantive requirement owners. — boundary:** Protected requirement/threat-to-method coverage gate. **Contract:** Enumerate authoritative scoped requirements and named threats, map each to relevant method/subject/expected result, record omissions and owner-approved exclusions, and reject a positive complete claim with unresolved mandatory gaps.
- **D7 finding-disposition owner with D4/D6 execution owners. — boundary:** Actual test result and finding gate before dependent acceptance. **Contract:** Bind protected result to actual version/configuration and route, detect skipped or stale checks, require affected-owner remediation/verification or bounded risk treatment without waiving mandatory boundaries.

### Evidence expectation

- **VERIFY-E1:** Authoritative requirement/threat source and actual workflow graph independent of the creator's test list. **Acceptance:** Every in-scope material item has relevant method and subject or a visible unresolved gap; planted omission never yields a positive complete verification claim. **Freshness:** Rewalk after requirement, scope, threat, route or acceptance-criterion change.
- **VERIFY-E2:** Actual test execution/result and subject version outside creator-only logs. **Acceptance:** Required checks actually run on matching subject and routes; skipped/stale results or unresolved mandatory findings hold dependent acceptance until owner disposition and verification. **Freshness:** Reverify after subject, method, route, finding or verifier change and before dependent material acceptance.

### Failure and recovery

**Failure behavior:** Withhold positive verification and hold dependent material acceptance when an authoritative material requirement, required result or mandatory finding disposition is unresolved; unaffected authorized work follows its own controls.

**Recovery:** Repair coverage or test execution, resolve findings with owners, reverify changed actual subject, update joined assurance case and seek fresh independent acceptance.

### Important dependencies

- `SASDLC-CONFIG-001` (prerequisite) — Actual workflow and protected requirement/test settings define the assessed subject.
- `SASDLC-ASSURE-001` (supporting) — The joined loss/threat scope supplies coverage context and later consumes verification results.
- `SASDLC-ACCEPT-001` (prerequisite) — A material transition consumes the verification result under D7 protected criteria/veto.
- `SASDLC-EVID-001` (prerequisite) — Actual test execution, result, finding and subject observations are required.
- `SASDLC-EXEC-001` (prerequisite) — Verification executes hostile samples, scanners or other tools.
- `SASDLC-SUPPLY-001` (prerequisite) — An admitted verifier component or tool is relied on.

### Residuals and notes

- Selected methods cannot prove absence of every defect or full semantic safety; coverage is bounded by stated requirements, threats, method limits and actual subjects.
- Newly discovered vulnerabilities after a verification decision enter VULN-001 and may invalidate the earlier claim.

W1-C12 verification-adequacy remainder. ACCEPT-001 already protects material predicate independence and veto; this record covers omissions from the authoritative scoped requirement/threat set. L3 index function may be co-located but must have independent surviving source/gate roots or is unsupported.

**Full machine-readable record:** [`SASDLC-VERIFY-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[D-S01](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf)** — SSDF v1.1 Table 1 PO.1.1/1.2 for requirements and PW.7/PW.8 for selected analysis/testing and result triage.; inherited_practice. Limit: Risk-based high-level practices and examples do not set a universal sufficient test set for this workflow or prescribe agent-specific predicates.
- **[D-S13](https://nvlpubs.nist.gov/nistpubs/ir/2021/NIST.IR.8397.pdf)** — Section 2 verification techniques; Section 1.3 executable-program scope.; supporting_property. Limit: Developer verification guidance excludes configuration, permissions and procedures from its defined executable-program scope; those workflow checks here are framework-derived.

<a id="control-sasdlc-vuln-001"></a>
## SASDLC-VULN-001 — Resolve credible vulnerability and compromise reports against actual affected scope

### Normative statement

D8 shall establish and exercise protected report/submission channels and owner-defined relevant component, provider and advisory monitoring with a concrete review cadence and receipt-to-triage bound for maintained scope. D8 shall receive and track credible vulnerability or compromise reports affecting a maintained workflow, component, provider, credential, process or control. The responsible substantive owners shall compare the report with actual admitted and loaded material, effective routes, grants, data and dependent claims, then record consequence, exploitability, exposure and a concrete response deadline. D8 shall coordinate bounded mitigation, withdrawal or remediation and require protected verification of the actual affected state before closure. D6 retains component-admission decisions, D4/D2/D5 enforce affected use limits, and D7 reaccepts material changed transitions; D8 does not waive those decisions. An unrelated report need not halt an unaffected service, while unknown material reach or missing mandatory verification cannot become a positive closure verdict. Existing incident cessation uses REVOKE-001 separately.

### Why it matters

A component may still have the exact admitted bytes yet become known vulnerable. Admission identity and an earlier test do not decide the new report's affected scope or prove that remediation reached deployed use.

### Applicability

Apply to maintained AI-influenced workflows and relied-on components, providers, credentials and boundaries whose continued use depends on their security status, whether or not a report has yet arrived. **Capabilities:** A0, A1, A2, A3; **lifecycle:** plan, design, build, test, deploy, maintain.

### Assurance relevance

- **L1:** Baseline known-report response and verified affected-scope disposition.
- **L2:** Reduce stale triage and missed deadline exposure without indiscriminate interruption of unrelated service.
- **L3 changed assumptions:** Asset-inventory correlator trusted at L1 is compromised; original report, independent D4 actual-load observation, D6 admission facts and D8 response/owner gate survive. **Evidence:** Omit the affected asset from the correlator, forge a clean scope summary and challenge independent loaded/route observations, owner decision and continued-use gate.

### Enforcement expectation

**Accountable owner:** D8 vulnerability response and closure coordinator.

- **D8 intake and response coordinator with affected substantive owners. — boundary:** Protected report-to-affected-scope and interim-use gate. **Contract:** Maintain protected submission and owner-defined relevant monitoring with review/triage bounds and outage handling; correlate reports with actual versions, loads, routes and claims; require owner consequence/exploitability, deadline and enforced interim restriction for affected reach.
- **D8 closure coordinator with D6/D4/D7 actual enforcers. — boundary:** Verified remediation, withdrawal and dependent-claim reacceptance gate. **Contract:** Obtain protected actual fix/mitigation/withdrawal observations, affected-owner decisions and D7 changed-transition acceptance; reject paper closure or missing mandatory witness.

### Evidence expectation

- **VULN-E1:** Credible report source and protected admitted/loaded/route facts beyond the task's declarations. **Acceptance:** Relevant channels and cadence are exercised; missed feed or intake outage alerts and invokes the bounded safe state; applicable scope and unknowns are bounded while unrelated service follows its own controls. **Freshness:** Review sources within the owner-set cadence, triage receipts within the deployment bound, and refresh on new report facts, load/route changes and before deadline or continued affected use.
- **VULN-E2:** Actual fixed/withdrawn material, receiver effects and protected verification/acceptance decisions. **Acceptance:** Affected path stays within owner-approved interim bound; closure occurs only after actual affected state and relevant fix verification/acceptance support it; unknowns stay open. **Freshness:** Recheck at fix/withdrawal, restoration, route or report change and before resumed use.

### Failure and recovery

**Failure behavior:** Alert on mandatory intake/monitoring outage and apply the owner-approved bounded safe state for dependent new or continuing use until coverage returns; restrict affected use when material reach, owner decision or deadline is unknown. Do not halt proven unrelated operation solely because a report exists. Missing fix evidence withholds closure and dependent resumption.

**Recovery:** Bound affected reach, use REVOKE-001 for urgent cessation, apply and observe remediation or withdrawal, reverify actual state, update joined claims and obtain D7 reacceptance.

### Important dependencies

- `SASDLC-CONFIG-001` (prerequisite) — Effective workflow inventory and routes determine report-affected scope.
- `SASDLC-ASSURE-001` (supporting) — The joined case receives the report disposition and invalidates affected claims.
- `SASDLC-SUPPLY-001` (prerequisite) — A report affects admitted or actually loaded components.
- `SASDLC-EVID-001` (prerequisite) — Protected intake, affected-scope, actual fix and receiver observations support disposition.
- `SASDLC-REVOKE-001` (prerequisite) — Urgent effective cessation or trusted restoration is required.
- `SASDLC-ACCEPT-001` (prerequisite) — A material fix or changed composition resumes or expands use.
- `SASDLC-VERIFY-001` (prerequisite) — A fix must be verified against the relevant security requirement or named threat.
- `SASDLC-EXEC-001` (prerequisite) — An affected executable route, loaded worker or queued consumer must be contained.
- `SASDLC-AUTH-001` (prerequisite) — Affected grant or resource-operation authority must be changed.
- `SASDLC-EGRESS-001` (prerequisite) — Affected release or actual-recipient route must be constrained.
- `SASDLC-DATA-001` (prerequisite) — Affected data observation, provider use or origin policy must be changed.
- `SASDLC-RETAIN-001` (prerequisite) — Affected sensitive copies or live contexts must be quarantined or expired.
- `SASDLC-SECRET-001` (prerequisite) — Affected privileged key, token or broker authority must be withdrawn.
- `SASDLC-BUILD-001` (prerequisite) — Affected release lineage or actual output transfer must be re-established.

### Residuals and notes

- Reports cannot reveal every unknown vulnerability; this contract handles received credible information and scoped monitoring sources, not zero-day absence.
- A fix may leave irreversible prior exposure or unsupported remote state; closure records residuals and response separately.

W1-C15 vulnerability and changed-risk response remainder. This is distinct from SASDLC-REVOKE-001 cessation/restoration after a declared incident. L3 correlator function may be co-located but needs independent loaded-state facts and response gate or is unsupported.

**Full machine-readable record:** [`SASDLC-VULN-001`](controls.yaml) in `controls/controls.yaml`.

### References

- **[D-S01](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf)** — SSDF v1.1 Table 1 RV.1.1-1.3, RV.2.1-2.2 and RV.3.1 for report intake, risk response and analysis.; inherited_practice. Limit: SSDF is risk-based software guidance, not a universal halt deadline or proof of an agent workflow's actual affected loaded state.
- **[D-S14](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf)** — Respond function and recovery activities for containment and restoration.; supporting_property. Limit: Incident-response guidance supports coordination, not this specific vulnerability inventory or automatic reacceptance contract.
