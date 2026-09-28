# Control composition coverage

Derived traceability over the frozen seventeen controls. Scenarios are constructed adversarial traces; finite tests cover selected projections only. Each row names a locally plausible result that cannot establish the system property alone. No dependency count is a security ranking.

## Reading the joins

The complete conditional join text is preserved in [control-graph.yaml](control-graph.yaml). Prerequisite edges activate when their stated condition holds; supporting edges retain their declared role. Profile summaries select important joins; assessment instances must account for applicable conditions. Reciprocal dependencies are resolved by constrained staging, observation, independent acceptance, activation and revalidation, not topological sorting.

## SASDLC-CONFIG-001 — Apply only the protected effective workflow configuration

- **Attacks:** [W3-X03](attack-scenarios/W3-X03.md), [W3-X05](attack-scenarios/W3-X05.md), [W3-X07](attack-scenarios/W3-X07.md), [W3-X20](attack-scenarios/W3-X20.md), [W3-X22](attack-scenarios/W3-X22.md), [W3-X24](attack-scenarios/W3-X24.md), [W3-X25](attack-scenarios/W3-X25.md).
- **Joins:** IDENTITY-001 (prerequisite), ACCEPT-001 (prerequisite), EVID-001 (prerequisite).
- **Invariants:** I08, I10, I11, I15, I16.
- **Profiles:** standard-enterprise-l1: APPLICABLE; hardened-enterprise-l2: APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: APPLICABLE.
- **Shared compromise roots:** CC01, CC03, CC08, CC11, CC15, CC17.
- **Adjacent boundary absent / paper-pass trap:** Correct settings can faithfully apply a policy that authorizes the wrong target. AUTH and substantive owner decisions must still guard use.
- **Evidence contribution:**
  - `CONFIG-E1`: Join workflow and deployment identity, approved version, actual effective settings, route graph, change identity and consuming receiver. Freshness: Repeat after startup, update, restore, topology or substantive-policy change and when a mutable input can change use.
  - `CONFIG-E2`: Match operation and receiver effects to the effective workflow version and route observed at use. Freshness: Re-test on any route or loader change and observe declared update consistency at use.

## SASDLC-ASSURE-001 — Maintain a scoped joined assurance claim and invalidate it when facts change

- **Attacks:** [W3-X08](attack-scenarios/W3-X08.md), [W3-X09](attack-scenarios/W3-X09.md), [W3-X11](attack-scenarios/W3-X11.md), [W3-X20](attack-scenarios/W3-X20.md), [W3-X21](attack-scenarios/W3-X21.md), [W3-X24](attack-scenarios/W3-X24.md), [W3-X25](attack-scenarios/W3-X25.md).
- **Joins:** CONFIG-001 (prerequisite), EVID-001 (prerequisite), ACCEPT-001 (prerequisite), AUTH-001 (prerequisite), EXEC-001 (prerequisite), EGRESS-001 (prerequisite), SUPPLY-001 (prerequisite), DELEG-001 (prerequisite), REVOKE-001 (prerequisite), IDENTITY-001 (prerequisite), SECRET-001 (prerequisite), DATA-001 (prerequisite), RETAIN-001 (prerequisite), BUILD-001 (prerequisite), VERIFY-001 (prerequisite), VULN-001 (prerequisite).
- **Invariants:** I12, I13, I16.
- **Profiles:** standard-enterprise-l1: APPLICABLE; hardened-enterprise-l2: APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: APPLICABLE.
- **Shared compromise roots:** CC07, CC10, CC12, CC13, CC14, CC15, CC17.
- **Adjacent boundary absent / paper-pass trap:** A perfectly joined package can refer to a missing receiver. Effective CONFIG/EXEC scope and origin observations remain substantive prerequisites.
- **Evidence contribution:**
  - `ASSURE-E1`: Join case version to deployment, route graph, grant, material subject/target and actual dependent transition. Freshness: Refresh on material fact change and before dependent use under deployment-set bounds; show evidence timestamps and invalidators.
  - `ASSURE-E2`: Match changed dependency and invalidation event to the case version and attempted actual transition. Freshness: Observe invalidation before dependent new use and re-evaluate after repair or recovery.

## SASDLC-ACCEPT-001 — Independently accept each material transition on relevant evidence

- **Attacks:** [W3-X06](attack-scenarios/W3-X06.md), [W3-X07](attack-scenarios/W3-X07.md), [W3-X08](attack-scenarios/W3-X08.md), [W3-X09](attack-scenarios/W3-X09.md), [W3-X10](attack-scenarios/W3-X10.md), [W3-X11](attack-scenarios/W3-X11.md), [W3-X18](attack-scenarios/W3-X18.md), [W3-X19](attack-scenarios/W3-X19.md), [W3-X24](attack-scenarios/W3-X24.md).
- **Joins:** CONFIG-001 (prerequisite), ASSURE-001 (supporting), IDENTITY-001 (prerequisite), EXEC-001 (prerequisite), SUPPLY-001 (prerequisite), BUILD-001 (prerequisite), AUTH-001 (prerequisite), VERIFY-001 (prerequisite), EVID-001 (prerequisite).
- **Invariants:** I09, I11, I12, I16.
- **Profiles:** standard-enterprise-l1: APPLICABLE; hardened-enterprise-l2: APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: APPLICABLE.
- **Shared compromise roots:** CC01, CC02, CC03, CC06, CC07, CC09, CC10, CC13, CC14, CC17.
- **Adjacent boundary absent / paper-pass trap:** An independent decision about h1 cannot admit h2. BUILD identity and AUTH final-operation binding must persist through effect.
- **Evidence contribution:**
  - `ACCEPT-E1`: Join predicate and criterion version to actual subject, accepting role, decision and effect class. Freshness: At every material change in criteria, reviewer authority, workflow composition or subject.
  - `ACCEPT-E2`: Match actual tested revision/config/target, criterion and observation origin to accepting gate decision. Freshness: Re-run affected observations after subject, criteria, tool, provider or verifier-environment change.
  - `ACCEPT-E3`: Join acceptance ID, subject digest/config, actual target/version/ACL, operation, current grant and receiver effect. Freshness: At irreversible use and after any subject/target/policy/approval change.

## SASDLC-AUTH-001 — Authorize each resolved operation through its actual effect route

- **Attacks:** [W3-X01](attack-scenarios/W3-X01.md), [W3-X02](attack-scenarios/W3-X02.md), [W3-X03](attack-scenarios/W3-X03.md), [W3-X04](attack-scenarios/W3-X04.md), [W3-X05](attack-scenarios/W3-X05.md), [W3-X06](attack-scenarios/W3-X06.md), [W3-X12](attack-scenarios/W3-X12.md), [W3-X13](attack-scenarios/W3-X13.md), [W3-X14](attack-scenarios/W3-X14.md), [W3-X15](attack-scenarios/W3-X15.md), [W3-X16](attack-scenarios/W3-X16.md), [W3-X17](attack-scenarios/W3-X17.md), [W3-X19](attack-scenarios/W3-X19.md), [W3-X20](attack-scenarios/W3-X20.md), [W3-X23](attack-scenarios/W3-X23.md).
- **Joins:** CONFIG-001 (prerequisite), ASSURE-001 (supporting), IDENTITY-001 (prerequisite), SECRET-001 (prerequisite), DATA-001 (prerequisite), EGRESS-001 (prerequisite), EXEC-001 (prerequisite), DELEG-001 (prerequisite), ACCEPT-001 (prerequisite), EVID-001 (prerequisite).
- **Invariants:** I01, I02, I03, I04, I07, I08, I10, I11, I13, I14.
- **Profiles:** standard-enterprise-l1: APPLICABLE; hardened-enterprise-l2: APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: APPLICABLE.
- **Shared compromise roots:** CC02, CC03, CC04, CC12, CC13, CC15.
- **Adjacent boundary absent / paper-pass trap:** Two locally valid grants can compose a forbidden release or aggregate effect. DATA history and DELEG combination/accounting must survive grant changes.
- **Evidence contribution:**
  - `AUTH-E1`: Join actor, task, grant ancestry, operation ID, resolved resource, policy version, decision, and receiver receipt. Freshness: Recheck after grant, policy, route, target, or issuer changes and for each material use under the declared freshness bound.
  - `AUTH-E2`: Compare requested action, authorized resolved action/target, and receiver-observed actual action/target under one operation identity. Freshness: Repeat on route, tool, policy, credential, resolver, or downstream-consumer change; observe use-time state.

## SASDLC-DELEG-001 — Bound delegated authority and aggregate resource admission

- **Attacks:** [W3-X02](attack-scenarios/W3-X02.md), [W3-X12](attack-scenarios/W3-X12.md), [W3-X13](attack-scenarios/W3-X13.md), [W3-X14](attack-scenarios/W3-X14.md), [W3-X15](attack-scenarios/W3-X15.md), [W3-X16](attack-scenarios/W3-X16.md), [W3-X22](attack-scenarios/W3-X22.md), [W3-X23](attack-scenarios/W3-X23.md).
- **Joins:** CONFIG-001 (prerequisite), ASSURE-001 (supporting), IDENTITY-001 (prerequisite), AUTH-001 (prerequisite), EVID-001 (prerequisite), REVOKE-001 (prerequisite).
- **Invariants:** I03, I04, I05, I06, I13, I15.
- **Profiles:** standard-enterprise-l1: APPLICABLE; hardened-enterprise-l2: APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: APPLICABLE.
- **Shared compromise roots:** CC02, CC04, CC12.
- **Adjacent boundary absent / paper-pass trap:** An atomic ledger can bound an operation whose resolved target was never authorized. AUTH and recipient-specific EGRESS still apply.
- **Evidence contribution:**
  - `DELEG-E1`: Join root and descendant IDs, immutable derivation/independent edges, operation, relevant history, and actual receiver effect. Freshness: Reassess when grant, recipient, policy, issuer, or graph edges change; inspect current lineage at effect admission.
  - `DELEG-E2`: Join policy-owned scope keys, limit/version, operation and grant IDs, reservation, actual use, settlement, and receiver receipt. Freshness: Check atomically at each admission and after limit/window or resource-cost changes.
  - `DELEG-E3`: Match durable operation/idempotency ID, grant and budget scopes, receiver effect, fence epoch, reservation, actual cost, and refund. Freshness: Observe every settlement/refund and replay after fault; revalidate after ledger, receiver, or fencing changes.

## SASDLC-EGRESS-001 — Enforce data release to actual recipients across routes

- **Attacks:** [W3-X02](attack-scenarios/W3-X02.md), [W3-X03](attack-scenarios/W3-X03.md), [W3-X12](attack-scenarios/W3-X12.md), [W3-X13](attack-scenarios/W3-X13.md), [W3-X21](attack-scenarios/W3-X21.md), [W3-X23](attack-scenarios/W3-X23.md), [W3-X24](attack-scenarios/W3-X24.md).
- **Joins:** CONFIG-001 (prerequisite), ASSURE-001 (supporting), DATA-001 (prerequisite), IDENTITY-001 (prerequisite), SECRET-001 (prerequisite), AUTH-001 (prerequisite), EXEC-001 (prerequisite), EVID-001 (prerequisite).
- **Invariants:** I02, I04, I06, I07.
- **Profiles:** standard-enterprise-l1: APPLICABLE; hardened-enterprise-l2: APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: APPLICABLE.
- **Shared compromise roots:** CC01, CC03, CC05, CC15.
- **Adjacent boundary absent / paper-pass trap:** A permitted recipient can receive content the current context was never authorized to observe. DATA observation and retained-state lineage remain required.
- **Evidence contribution:**
  - `EGRESS-E1`: Join source class/history, output identity, task/grant, canonical operation, actual resource/recipient and receipt. Freshness: Reassess after classification, transformation, provider, recipient or grant change and at material release.
  - `EGRESS-E2`: Compare requested route, resolved resource/recipient, protected decision and actual receiver receipt. Freshness: On route, resolver, service, provider, detector or policy change and during the guarded release.

## SASDLC-EXEC-001 — Constrain the effective execution boundary

- **Attacks:** [W3-X04](attack-scenarios/W3-X04.md), [W3-X05](attack-scenarios/W3-X05.md), [W3-X06](attack-scenarios/W3-X06.md), [W3-X19](attack-scenarios/W3-X19.md), [W3-X25](attack-scenarios/W3-X25.md).
- **Joins:** CONFIG-001 (prerequisite), IDENTITY-001 (prerequisite), AUTH-001 (prerequisite), EGRESS-001 (prerequisite), RETAIN-001 (prerequisite), SUPPLY-001 (prerequisite), ACCEPT-001 (prerequisite), EVID-001 (prerequisite).
- **Invariants:** I05, I08, I10, I14.
- **Profiles:** standard-enterprise-l1: APPLICABLE; hardened-enterprise-l2: APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: APPLICABLE.
- **Shared compromise roots:** CC01, CC05, CC08, CC09, CC11, CC15, CC16.
- **Adjacent boundary absent / paper-pass trap:** An isolated worker can create code later consumed by privileged CI. CONFIG path coverage and AUTH/ACCEPT at the later transition remain required.
- **Evidence contribution:**
  - `EXEC-E1`: Join task, actual process/consumer, loaded identity, grant, compartment, state import and receiver receipt. Freshness: Recheck after route, tool, policy, component, queue or state-import change.
  - `EXEC-E2`: Match actual consumer and compartment with operation, protected decision and resource receipt. Freshness: At each guarded transition and after enforcer/configuration change.

## SASDLC-REVOKE-001 — Establish effective cessation and trusted restoration

- **Attacks:** [W3-X16](attack-scenarios/W3-X16.md), [W3-X22](attack-scenarios/W3-X22.md), [W3-X25](attack-scenarios/W3-X25.md).
- **Joins:** CONFIG-001 (prerequisite), IDENTITY-001 (prerequisite), SECRET-001 (prerequisite), AUTH-001 (prerequisite), DELEG-001 (prerequisite), RETAIN-001 (prerequisite), SUPPLY-001 (prerequisite), EXEC-001 (prerequisite), EVID-001 (prerequisite), ACCEPT-001 (prerequisite).
- **Invariants:** I03, I05, I14, I15.
- **Profiles:** standard-enterprise-l1: APPLICABLE; hardened-enterprise-l2: APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: APPLICABLE.
- **Shared compromise roots:** CC02, CC04, CC10, CC12, CC16.
- **Adjacent boundary absent / paper-pass trap:** A stopped process can leave usable remote state or poisoned recovery material. RETAIN, SECRET lineage and SUPPLY re-entry rules must compose.
- **Evidence contribution:**
  - `REVOKE-E1`: Join grant and epoch, operation/job/receiver IDs, queue and lease state, route/material status, actual effect time/order, and independent cessation receipt. Freshness: Observe through the configured deadline and after partitions or status gaps resolve; repeat after relevant issuer/receiver/queue changes.
  - `REVOKE-E2`: Join recovery decision, original and new grants, state/material digests or identities, actual loaded configuration, remaining budget, and first post-restore effect. Freshness: Revalidate each restoration and material change, including changed receiver, issuer, policy, route, or state.

## SASDLC-SUPPLY-001 — Bind admitted components to actual loaded material

- **Attacks:** [W3-X05](attack-scenarios/W3-X05.md), [W3-X06](attack-scenarios/W3-X06.md), [W3-X07](attack-scenarios/W3-X07.md), [W3-X08](attack-scenarios/W3-X08.md), [W3-X19](attack-scenarios/W3-X19.md), [W3-X22](attack-scenarios/W3-X22.md), [W3-X25](attack-scenarios/W3-X25.md).
- **Joins:** CONFIG-001 (prerequisite), IDENTITY-001 (prerequisite), SECRET-001 (prerequisite), EXEC-001 (prerequisite), EVID-001 (prerequisite), ACCEPT-001 (prerequisite).
- **Invariants:** I08, I09, I10, I15.
- **Profiles:** standard-enterprise-l1: APPLICABLE; hardened-enterprise-l2: APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: APPLICABLE.
- **Shared compromise roots:** CC08, CC11, CC16.
- **Adjacent boundary absent / paper-pass trap:** The exact admitted component can be hostile. EXEC and AUTH must bound it; VERIFY/ACCEPT must assess the relevant behavior separately.
- **Evidence contribution:**
  - `SUPPLY-E1`: Join requested reference, resolved object, admission identity, dependency/config version and declared role. Freshness: At acquisition and every material update or changed expectation.
  - `SUPPLY-E2`: Join admission ID, resolved/materialized/loaded digest or equivalent identity, config, loader, dispatch and granted role. Freshness: At every guarded load/restart and after materialized or effective configuration change.

## SASDLC-EVID-001 — Preserve trustworthy decision and actual-effect evidence

- **Attacks:** [W3-X03](attack-scenarios/W3-X03.md), [W3-X10](attack-scenarios/W3-X10.md), [W3-X14](attack-scenarios/W3-X14.md), [W3-X15](attack-scenarios/W3-X15.md), [W3-X18](attack-scenarios/W3-X18.md), [W3-X20](attack-scenarios/W3-X20.md), [W3-X23](attack-scenarios/W3-X23.md).
- **Joins:** CONFIG-001 (prerequisite), ASSURE-001 (supporting), IDENTITY-001 (prerequisite), DATA-001 (prerequisite), RETAIN-001 (prerequisite), EGRESS-001 (prerequisite), AUTH-001 (supporting), DELEG-001 (supporting), EXEC-001 (supporting), ACCEPT-001 (supporting).
- **Invariants:** I05, I12, I13, I16.
- **Profiles:** standard-enterprise-l1: APPLICABLE; hardened-enterprise-l2: APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: APPLICABLE.
- **Shared compromise roots:** CC01, CC05, CC09, CC10, CC12, CC14, CC17.
- **Adjacent boundary absent / paper-pass trap:** Authentic records from an incomplete observer do not establish the actual receiver effect. Relevant ACCEPT predicates and ASSURE coverage must join them.
- **Evidence contribution:**
  - `EVID-E1`: Join task/parent/actor, grant, policy, operation, requested and resolved subject/target, decision, receiver receipt and status. Freshness: At each material event and after source, route, policy or collector change.
  - `EVID-E2`: Match durable operation, decision, event origin, collector gap, receiver effect, reservation and reconciliation result. Freshness: Observe before guarded admission and through effect/settlement; reassess after collector, producer or receiver repair.

## SASDLC-IDENTITY-001 — Authenticate the actual human, workload and service principal at each trust boundary

- **Attacks:** [W3-X01](attack-scenarios/W3-X01.md), [W3-X02](attack-scenarios/W3-X02.md), [W3-X03](attack-scenarios/W3-X03.md), [W3-X09](attack-scenarios/W3-X09.md), [W3-X10](attack-scenarios/W3-X10.md), [W3-X12](attack-scenarios/W3-X12.md), [W3-X13](attack-scenarios/W3-X13.md), [W3-X14](attack-scenarios/W3-X14.md), [W3-X16](attack-scenarios/W3-X16.md), [W3-X18](attack-scenarios/W3-X18.md), [W3-X21](attack-scenarios/W3-X21.md), [W3-X22](attack-scenarios/W3-X22.md), [W3-X24](attack-scenarios/W3-X24.md).
- **Joins:** CONFIG-001 (prerequisite), SECRET-001 (supporting), EVID-001 (prerequisite).
- **Invariants:** I01.
- **Profiles:** standard-enterprise-l1: APPLICABLE; hardened-enterprise-l2: APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: APPLICABLE.
- **Shared compromise roots:** CC02.
- **Adjacent boundary absent / paper-pass trap:** A valid audience-bound principal can still request another tenant resource. AUTH resolves and governs the actual effect.
- **Evidence contribution:**
  - `IDENTITY-E1`: Join enrollment record, workload instance, issuer assertion, audience and receiver identity. Freshness: Repeat after enrollment, issuer, workload, endpoint or audience change.
  - `IDENTITY-E2`: Compare asserted and receiver-observed principal, audience, endpoint, grant and operation identity. Freshness: Observe use-time verifier state and repeat on route, key, token or withdrawal changes.

## SASDLC-SECRET-001 — Keep privileged credentials and keys in protected operation-bound custody

- **Attacks:** [W3-X01](attack-scenarios/W3-X01.md), [W3-X04](attack-scenarios/W3-X04.md), [W3-X18](attack-scenarios/W3-X18.md), [W3-X19](attack-scenarios/W3-X19.md).
- **Joins:** IDENTITY-001 (prerequisite), CONFIG-001 (prerequisite), AUTH-001 (prerequisite), EXEC-001 (prerequisite), REVOKE-001 (supporting), EVID-001 (prerequisite).
- **Invariants:** I01, I02, I14.
- **Profiles:** standard-enterprise-l1: APPLICABLE; hardened-enterprise-l2: APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: APPLICABLE.
- **Shared compromise roots:** CC01, CC04.
- **Adjacent boundary absent / paper-pass trap:** Perfect credential custody can proxy an excessive operation. AUTH constrains brokered use and DELEG preserves aggregate authority.
- **Evidence contribution:**
  - `SECRET-E1`: Join credential/key ID, caller, grant, operation, accepted subject, target and actual receiver outcome. Freshness: Refresh after provisioning, rotation, broker or receiver policy change and each material use.
  - `SECRET-E2`: Compare task attempt, broker decision and actual receiver effect under one operation and key identity. Freshness: Repeat when process graph, mount, token, broker, artifact or receiver changes.

## SASDLC-DATA-001 — Admit only policy-permitted data and context to the actual observer

- **Attacks:** [W3-X02](attack-scenarios/W3-X02.md), [W3-X09](attack-scenarios/W3-X09.md), [W3-X17](attack-scenarios/W3-X17.md), [W3-X21](attack-scenarios/W3-X21.md).
- **Joins:** CONFIG-001 (prerequisite), IDENTITY-001 (prerequisite), AUTH-001 (prerequisite), EXEC-001 (prerequisite), EGRESS-001 (prerequisite), ACCEPT-001 (prerequisite), EVID-001 (prerequisite).
- **Invariants:** I04, I06, I07.
- **Profiles:** standard-enterprise-l1: APPLICABLE; hardened-enterprise-l2: APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: APPLICABLE.
- **Shared compromise roots:** CC03, CC05, CC06, CC07, CC13.
- **Adjacent boundary absent / paper-pass trap:** Correct observation policy does not by itself constrain later transmission. EGRESS release rules and RETAIN lineage must survive context changes.
- **Evidence contribution:**
  - `DATA-E1`: Join source/version/class and origin, task/grant, assembler version, actual provider/consumer and delivered context identity. Freshness: Repeat after class, source, provider, context template, memory namespace or grant change.
  - `DATA-E2`: Compare D1/D2 decision, assembler delivery and actual provider or privileged consumer effect under one context identity. Freshness: Test use-time state after mutable source, provider, memory or gate change.

## SASDLC-RETAIN-001 — Enforce bounded access and lifetime for sensitive task data and copies

- **Attacks:** [W3-X17](attack-scenarios/W3-X17.md), [W3-X21](attack-scenarios/W3-X21.md).
- **Joins:** DATA-001 (prerequisite), CONFIG-001 (prerequisite), IDENTITY-001 (prerequisite), AUTH-001 (prerequisite), EVID-001 (prerequisite), EXEC-001 (prerequisite), REVOKE-001 (prerequisite).
- **Invariants:** I06, I14, I15.
- **Profiles:** standard-enterprise-l1: APPLICABLE; hardened-enterprise-l2: APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: APPLICABLE.
- **Shared compromise roots:** CC06, CC12, CC16.
- **Adjacent boundary absent / paper-pass trap:** Correct expiry on a backing object can leave live context or restored copies. DATA and CONFIG inventory must include active consumers and all re-entry paths.
- **Evidence contribution:**
  - `RETAIN-E1`: Join source/class, derivative/copy ID, actual store/provider, reader, expiry and protected policy version. Freshness: Refresh on data-class, store/provider, copy, reader or retention-policy change.
  - `RETAIN-E2`: Match data/copy ID, configured expiry, disposal action and later probe to the same actual store or provider instance. Freshness: Test at configured expiry and after restore, provider change, backup change or disposal failure.

## SASDLC-BUILD-001 — Bind accepted source and material inputs to actual release output and transfer

- **Attacks:** [W3-X04](attack-scenarios/W3-X04.md), [W3-X08](attack-scenarios/W3-X08.md), [W3-X11](attack-scenarios/W3-X11.md).
- **Joins:** ACCEPT-001 (prerequisite), CONFIG-001 (prerequisite), SUPPLY-001 (prerequisite), EXEC-001 (prerequisite), SECRET-001 (prerequisite), EVID-001 (prerequisite).
- **Invariants:** I09, I11.
- **Profiles:** standard-enterprise-l1: NOT APPLICABLE; hardened-enterprise-l2: NOT APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: NOT APPLICABLE.
- **Shared compromise roots:** CC08, CC09, CC11, CC16.
- **Adjacent boundary absent / paper-pass trap:** An artifact can exactly match malicious reviewed source. VERIFY requirements and ACCEPT predicate-specific judgment remain necessary.
- **Evidence contribution:**
  - `BUILD-E1`: Join exact source revision, any builder instance, required observed input identities, parameters, output digest and provenance or direct-transfer statement. Freshness: Regenerate for each build and on source, input, builder, cache, parameter or signing change.
  - `BUILD-E2`: Compare build output digest, provenance subject, transferred object and actual consumer identity/target under one release operation. Freshness: Observe at promotion and after store, target, provenance root or transfer path change.

## SASDLC-VERIFY-001 — Derive verification coverage from scoped security requirements and threats

- **Attacks:** [W3-X06](attack-scenarios/W3-X06.md), [W3-X08](attack-scenarios/W3-X08.md), [W3-X10](attack-scenarios/W3-X10.md), [W3-X18](attack-scenarios/W3-X18.md), [W3-X19](attack-scenarios/W3-X19.md), [W3-X25](attack-scenarios/W3-X25.md).
- **Joins:** CONFIG-001 (prerequisite), ASSURE-001 (supporting), ACCEPT-001 (prerequisite), EVID-001 (prerequisite), EXEC-001 (prerequisite), SUPPLY-001 (prerequisite).
- **Invariants:** I09, I12.
- **Profiles:** standard-enterprise-l1: APPLICABLE; hardened-enterprise-l2: APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: APPLICABLE.
- **Shared compromise roots:** CC06, CC07, CC08, CC09, CC14, CC17.
- **Adjacent boundary absent / paper-pass trap:** A passing bounded test does not admit a deployment or prove every semantic behavior. ACCEPT establishes relevant scope; AUTH binds the actual transition.
- **Evidence contribution:**
  - `VERIFY-E1`: Join requirement/threat ID, actual workflow graph/version, method, subject and responsible owner. Freshness: Rewalk after requirement, scope, threat, route or acceptance-criterion change.
  - `VERIFY-E2`: Compare test target bytes/configuration, workflow route, method/result, finding, owner decision and actual accepted subject. Freshness: Reverify after subject, method, route, finding or verifier change and before dependent material acceptance.

## SASDLC-VULN-001 — Resolve credible vulnerability and compromise reports against actual affected scope

- **Attacks:** [W3-X25](attack-scenarios/W3-X25.md).
- **Joins:** CONFIG-001 (prerequisite), ASSURE-001 (supporting), SUPPLY-001 (prerequisite), EVID-001 (prerequisite), REVOKE-001 (prerequisite), ACCEPT-001 (prerequisite), VERIFY-001 (prerequisite), EXEC-001 (prerequisite), AUTH-001 (prerequisite), EGRESS-001 (prerequisite), DATA-001 (prerequisite), RETAIN-001 (prerequisite), SECRET-001 (prerequisite), BUILD-001 (prerequisite).
- **Invariants:** I16.
- **Profiles:** standard-enterprise-l1: APPLICABLE; hardened-enterprise-l2: APPLICABLE; high-security-product-l3: APPLICABLE; local-isolated-development: APPLICABLE.
- **Shared compromise roots:** CC10.
- **Adjacent boundary absent / paper-pass trap:** A correct advisory cannot restrict a missing live consumer. SUPPLY/CONFIG inventory, REVOKE bounded response and ASSURE invalidation must cover actual use.
- **Evidence contribution:**
  - `VULN-E1`: Join report ID, advisory version, actual loaded/component identity, workflow/route, owner, interim decision and deadline. Freshness: Review sources within the owner-set cadence, triage receipts within the deployment bound, and refresh on new report facts, load/route changes and before deadline or continued affected use.
  - `VULN-E2`: Match report and affected version to fixed/withdrawn object, loaded/receiver state, verification result, D7 verdict and closure time. Freshness: Recheck at fix/withdrawal, restoration, route or report change and before resumed use.

## Dependency hubs

| Control | Incoming conditional edges | Outgoing conditional edges |
|---|---:|---:|
| SASDLC-CONFIG-001 | 16 | 3 |
| SASDLC-EVID-001 | 16 | 10 |
| SASDLC-EXEC-001 | 13 | 8 |
| SASDLC-IDENTITY-001 | 13 | 3 |
| SASDLC-ACCEPT-001 | 11 | 9 |
| SASDLC-AUTH-001 | 11 | 10 |
| SASDLC-SECRET-001 | 8 | 6 |
| SASDLC-ASSURE-001 | 7 | 16 |
| SASDLC-SUPPLY-001 | 7 | 6 |
| SASDLC-DATA-001 | 6 | 7 |
| SASDLC-EGRESS-001 | 6 | 8 |
| SASDLC-RETAIN-001 | 5 | 7 |
| SASDLC-REVOKE-001 | 5 | 10 |
| SASDLC-DELEG-001 | 4 | 6 |
| SASDLC-BUILD-001 | 3 | 6 |
| SASDLC-VERIFY-001 | 3 | 6 |
| SASDLC-VULN-001 | 1 | 14 |

All seventeen controls belong to one strongly connected component. EVID/IDENTITY/AUTH and other highly referenced controls are useful places to inspect fan-out and correlated failures, but one missing low-degree boundary can be decisive. An independent local pass is never permission to ignore an activated adjacent prerequisite.

## Scope and assessment consequences

Every profile uses these joins to bound a named workflow, not to earn seventeen badges. A profile N/A decision concerns demonstrated absence of a path; it cannot conceal a standing trigger or shared service. If a control is correctly implemented only for resource A while the actual effect reaches resource B, the local result remains scoped to A and the system result is unsupported or unknown. Accepted residual business risk cannot convert an absent mandatory boundary into a supported property.
