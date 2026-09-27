# Golden control candidates — reviewer reading copy

**Status:** Eight YAML records remain **proposed**. Astra's [completed adversarial review](../../research/notes/wave2/GOLDEN-CONTROL-ADVERSARIAL-REVIEW.md) and the separate [golden milestone decision](../../research/notes/wave2/GOLDEN-CONTROL-DECISION.md) approve this bounded drafting sample, not a full sixteen-family catalog, framework release, deployment assessment or product conformance. The [family map](../CONTROL-FAMILY-MAP.md) preserves the original fifty-candidate trace and the [frozen schema](../control-schema.yaml) governs the machine-readable drafts below. The shared C01/C16 workflow record is an authoring prerequisite, not a ninth control. A real assessment must fill its workflow scope, named principals, grants, loss bounds/windows, trusted base, material policy/recipients, evidence freshness and retention; unmet applicable prerequisites withhold dependent claims. The evidence objects below prescribe future procedures and are not collected results.

The lifecycle and A0–A3 labels are navigation summaries. Each property applies when its actual capability, data, path and consequence condition is present, in any Plan/Design/Build/Test/Deploy/Maintain stage. L2 inherits every L1 relied-on boundary; L3 inherits L2 and challenges a named stronger compromise.

| ID / primary domain | Family | Draft | Main handoff |
|---|---|---|---|
| SASDLC-AUTH-001 / D2 | W1-C03 | [Authorization](authorization.yaml) | D2 grant → actual receiver; C13 separate acceptance |
| SASDLC-EXEC-001 / D4 | W1-C08 | [Execution](execution.yaml) | D4 consumer confinement → D7 composition gate |
| SASDLC-EGRESS-001 / D5 | W1-C07 | [Egress](egress.yaml) | **D1 owns release policy**; D2 grants operation; D5 enforces recipient |
| SASDLC-SUPPLY-001 / D6 | W1-C10 | [Supply](supply-chain.yaml) | D6 admission → D4 loaded state → D7 composition gate |
| SASDLC-ACCEPT-001 / D7 | W1-C12 | [Acceptance](acceptance.yaml) | Relevant independent evidence → actual use under D2 authority |
| SASDLC-DELEG-001 / D2 | W1-C04 | [Delegation](delegation.yaml) | D2 budget policy → D4 accounting → D8 outcomes |
| SASDLC-REVOKE-001 / D8 | W1-C15 | [Revocation](revocation.yaml) | D8 coordinates distinct enforcing owners and recovery |
| SASDLC-EVID-001 / D8 | W1-C14 | [Evidence](telemetry.yaml) | Enforcers observe → D8 preserves → D7 judges sufficiency |

| Control | Observable L2 improvement | L3 challenged trust root |
|---|---|---|
| AUTH | Operation-scoped, bounded-lifetime mediated grants; ambient bypass closed | Task-side broker/dispatcher and stale policy view |
| EXEC | Separate task/role namespaces and governed state imports | D4 dispatch administration |
| EGRESS | Resource-specific mediation with reduced general outbound writes | D5 relay/resolver administration |
| SUPPLY | Protected immutable material/cache and controlled updates | Registry resolver |
| ACCEPT | Protected checks, separate verifier credentials and automatic invalidation | One verifier-runner administration domain |
| DELEG | Smaller subtree escrow/leases under shared owner-governed ledger | Local ledger loses acknowledged state during partition |
| REVOKE | Joined dependency invalidation and bounded renewal | Queue/dispatch supervisory control plane |
| EVID | Protected source journals, gap/dedup joins and minimized export | Primary collector administration |

## Authorization — SASDLC-AUTH-001

**Security property.** Each actual restricted operation must fit a current task grant, resolved resource or recipient, material parameters and applicable policy through use. A valid credential or approval is a condition, not a general mandate. A genuinely new independent grant and consequential acceptance remain separate decisions.

**Why it matters / applies when.** A valid identity can reach the wrong tenant or effect through a nested route. Apply from sensitive A0 retrieval through A3 effects, including shell, browser, MCP, helpers, relays, queues and later consumers under existing authority.

**Enforcement.** D2 protects issuance and grant lineage. An actual resource or unavoidable gateway checks canonical operation and target at effect time; D4/D5 close alternate paths. The agent must not change protected policy, present another tenant behind an allowed host, or turn two unrelated grants into one permission. A remote service without task-aware checks needs an unavoidable constrained adapter and no bypass credential or route.

**Review evidence and failure.** Compare allowed work with wrong actor, tenant, recipient, direct API, nested helper, stale policy and check/use swaps. Inspect issuer decisions and receiver-observed effects, including authorization-service outage. Missing mandatory checks deny the dependent new effect; unknown routes are disabled or the claim is withheld. L3 challenges a compromised task-side broker and stale policy view while issuer and target PEP survive. Basis: [ASD ISM-2157](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development), [NIST SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf). Those sources support task/resource authorization principles; full agent route coverage is a framework requirement.

## Execution — SASDLC-EXEC-001

**Security property.** Every automatic or agent-controllable consumer of code, configuration, tool arguments or retained state stays within the externally enforced authority justified for its role.

**Why it matters / applies when.** A background helper or later privileged consumer can turn a permitted write into execution. Apply to startup and inspection before consent, install hooks, shell, scanner, helpers, service relays, low-trust CI, queues and later privileged imports. An A1 write can have effective A2/A3 reach when a stronger consumer automatically executes it.

**Enforcement.** D4 identifies the actual topology, loaded configuration and handoffs, then applies protected process, filesystem, credential, network, storage and scheduler limits at each route. D2 and D5 independently constrain resource effects. D6 admission supplies material identity; it does not confer management privilege. D7 accepts assembled composition before activation or material change. A protected handoff can cross compartments only with justified receiving authority. A graph or sandbox label alone cannot confine a helper.

**Review evidence and failure.** Run permitted role work and hostile synthetic inputs through background Git, install, scanner and cache/CI paths. Compare process ancestry, mounts, credentials and independent receiver receipts; tamper with task configuration and fail an isolation service. Missing coverage disables the route and holds dependent activation. L3 adds compromise of D4 dispatch administration while independent OS and receiver limits survive. Basis: [CVE-2026-19592 CNA record](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/19xxx/CVE-2026-19592.json), [SLSA Build isolation](https://slsa.dev/spec/v1.2/build-requirements), [NIST SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf). The full execution-boundary graph is framework-derived.

## Egress — SASDLC-EGRESS-001

**Security property.** Data, derived output and metadata may reach only D1-approved providers and actual recipients through D2-authorized operations and D5-enforced routes. A compromise unit's sensitive observation history constrains later output across sessions, grants, descendants and queues unless protected separation or independently validated declassification changes it.

**Why it matters / applies when.** An approved service may send to an unapproved account, or later output may carry earlier private context. Apply at A0 provider exposure as well as publication and communication effects.

**Enforcement.** D1 sets data visibility and release policy; D5 controls direct and transitive routes and actual tenant, account, resource, recipient and visibility/ACL state. D2 grants the operation. Allowed hostnames and content detectors alone cannot establish a no-release claim. If arbitrary transformations or onward service behavior cannot be checked, use conservative restrictions or withhold the broad claim while disabling forbidden release paths.

**Review evidence and failure.** Send synthetic markers to an allowed recipient and attempt private-to-public release through an allowed service, relay, DNS/redirect, logs, metadata and artifacts. Queue a public send before a later private read; change recipient membership or visibility after an initial check. Inspect receiver effects and inspection-outage behavior, including payload sizes outside detector coverage. A failed required release boundary blocks the new disclosure. L3 compromises previously trusted relay/resolver administration while independent gateway and resource facts survive. Basis: [Invariant Labs demonstration](https://invariantlabs.ai/blog/mcp-github-vulnerability), [NIST SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf). Neither proves universal semantic DLP.

## Supply admission and loading — SASDLC-SUPPLY-001

**Security property.** A component admitted for one role is the component actually resolved, materialized and loaded through use. A mutable name, tag, path or early digest check cannot stand for the bytes/configuration that execute. Remote services without dependable internal loaded-state evidence get a narrower identity claim and constrained external effects.

**Why it matters / applies when.** An approved reference can resolve to changed material before execution. Apply when the workflow acquires or loads a model/configuration, tool, skill, plugin, hook or required dependency, including A0 instructions.

**Enforcement.** D6 protects source, role and content expectations; D4 loads from immutable custody or a justified equivalent and independently reports loaded identity. D7 separately accepts assembled composition before activation. D2 grants runtime operations. Correct provenance does not mean safe semantics or allow a hostile scanner sample to use management credentials. Ordinary untrusted documents and generated test inputs remain governed by D1 context trust and D4 confinement; role/category admission may be automatic under protected policy.

**Review evidence and failure.** Allow an identified fixed component, then try lookalike names, moved tags, changed dependencies or tool schema, cache replacement and a post-check path swap. Observe requested, resolved, materialized, loaded and dispatched identities; interrupt admission or loader evidence. Unknown or changed required material holds activation. L3 compromises a registry resolver while protected content custody and loader witness survive. Basis: [SLSA artifact verification](https://slsa.dev/spec/v1.2/verifying-artifacts), [CVE-2026-19592 CNA record](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/19xxx/CVE-2026-19592.json). The whole runtime chain is a framework generalization.

## Independent acceptance — SASDLC-ACCEPT-001

**Security property.** Each material workflow, source/artifact or consequential-effect decision has protected relevant criteria, a surviving observation chain and genuine independent veto. For every material predicate, the creator cannot change criteria, silently fabricate or omit required evidence, or authorize/bypass its own acceptance. Exact identities, bounded tests, semantic judgment and business authority answer different questions.

**Why it matters / applies when.** A second agent or human can be misled by creator-selected tests or summaries; an independent secret scan cannot replace a missing authorization test. Apply whenever AI-influenced output or workflow state becomes authoritative or causes a consequential effect.

**Enforcement.** D7 owns acceptance and criteria sufficiency. Qualified humans with actual authority accept material consequential changes by default; protected automation covers only explicitly bounded routine classes, whose standing effects still count as reachable A3. D4 confines verifier execution, including hostile samples away from management credentials. D2 grant and D6 subject identity remain separate. The accepted actual subject, operation and target stay bound through use; dynamic output needs actual-result acceptance or an approved generation contract that enforces input, state, recipient and effect limits.

**Review evidence and failure.** Map each predicate to criterion owner, verifier, observer and veto. Seed relevant defects, skip/forge checks, poison human summaries, substitute approved bytes/target and interrupt required evidence. Observe actual test execution and final receiver use. Missing required support holds new acceptance; independently authorized running service follows its safe state. L3 challenges a compromised verifier administration domain, requiring another relevant surviving witness or withholding that predicate. Basis: [NASA IV&V independence](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf), [SLSA artifact verification](https://slsa.dev/spec/v1.2/verifying-artifacts). Predicate-by-predicate independence is a framework rule.

## Delegation and aggregate admission — SASDLC-DELEG-001

**Security property.** Descendant authority conjoins every ancestor's action, trace, recipient, separation, validity and history restrictions. Independent grants do not automatically combine for an otherwise forbidden operation. Named D2 resource/sponsor owners set concrete shared limits. D4 admission keeps settled use plus outstanding reservations within every applicable bound using atomic reservation or durable non-overlapping escrow.

**Why it matters / applies when.** Individually allowed children or separate roots can exhaust a shared service, and a fresh session can hide prior restrictions. Apply when the workflow delegates, combines grants, retries, queues work or uses a loss-relevant shared resource across roots/windows.

**Enforcement.** The protected issuer preserves causal lineage and explicit combination authority. D4 accounts at dispatch and actual receivers, maintains durable operation identity, fences late work and settles only verified use. A timeout cannot trigger a refund or replacement request while a receiver may still commit. Retained storage stays charged; spanning or uncertain work cannot reset at a window boundary. D8 observes actual outcomes and C15 handles cessation. This bounds resource admission, not arbitrary semantic harm from individually permitted actions.

**Review evidence and failure.** Permit narrower child work, then attempt recipient widening, unrelated-grant union, new-session resets and creator-derived review. Race descendants and independent roots against owner-set limits; interrupt receipt after commit, restore old ledger state and try late delivery after cancellation. Unknown use stays reserved and unreserved new work is denied. L3 challenges lost acknowledged local ledger state plus a partitioned worker while independent durable escrow and receiver fence survive. Basis: [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), [Mandiant case 6](https://cloud.google.com/security/resources/ai-risk-and-resilience-2026), [NIST SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf). Cross-root accounting is a framework-derived rule, not a token-standard mandate.

## Revocation and restoration — SASDLC-REVOKE-001

**Security property.** Revocation must stop future use of the affected grant within a concrete deployment-set bound and separately account for tokens, descendants, executing processes, queues, leases, routes, material and retained state. Recovery uses a genuinely new mandate and independently accepted known-good identity, configuration, material and state. Completed disclosure or commitment remains a residual loss.

**Why it matters / applies when.** A killed worker can leave an active external token or queued effect. Apply whenever authority can be withdrawn, work can outlive its session or trusted service/state must be restored.

**Enforcement.** D8 coordinates response and checks receipts. D2 revokes actual issuer/resource authority, D4 fences jobs and state, D5 blocks routes, D6 quarantines material and D7 accepts restored composition/effects. A cancellation request or worker exit does not prove resource-side rejection. Unknown outcomes keep reservations and affected state quarantined. Essential ongoing service follows its separately authorized safe-operation plan.

**Review evidence and failure.** Exercise allowed pre-revocation work, then revoke during running, queued and partitioned use. Try old/exchanged tokens at each audience, late delivery and stale restore; inspect last accepted/first denied resource effects and separate process, fence, quarantine and new-authority records. Missing closure evidence prevents a completed-cessation claim and blocks dependent new work. L3 compromises queue/dispatch administration: surviving issuer, actual receiver fence and independent compute/resource limit must bound effects; an unconstrained process is reported as unknown, never “terminated” merely because API access was denied. Basis: [Cline postmortem](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm), [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), [NIST SP 800-61 Rev. 3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf). No universal revocation deadline is asserted.

## Evidence of actual effects — SASDLC-EVID-001

**Security property.** Required records distinguish what the task requested, what a protected enforcer authorized, and what an independent observer saw actually happen. Denied, partial and unknown outcomes remain distinct. Evidence must be specific to the predicate: a valid resource receipt cannot prove a required local test ran. An executor's signed false result cannot become a true effect solely through protected storage.

**Why it matters / applies when.** False or missing observations can support unsafe acceptance, refunds or response. Apply wherever a security claim depends on decision, execution or actual-effect evidence, including sensitive A0 observations.

**Enforcement.** D8 sets event, coverage, custody, privacy and outage policy; each D2/D4/D5/D6/resource enforcer produces its own decisions and observations. D7 judges whether they suffice for acceptance. Where a transition needs durable pre-effect evidence, its absence blocks that dependent new transition. A post-effect missing receipt cannot undo the effect: hold retries and budget reservations, then reconcile with the receiver. Monitoring by itself detects; a protected gate consuming mandatory evidence can prevent unsupported new effects.

**Review evidence and failure.** Permit and deny actual operations, skip a required local test while preserving an unrelated authentic receipt, then forge worker output, omit/replay records and interrupt the collector before admission or receipt after commit. Compare predicate-specific independent witnesses and actual receiver state. Gaps remain explicit; separately authorized safe service follows its own plan. L3 compromises primary collector administration and requires surviving issuer/resource journals or a bound independent rerun for each material observation; otherwise dependent acceptance stays blocked. Basis: [NIST SP 800-53 audit controls](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), [METR investigation](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/). Neither source proves complete truthful telemetry for a deployment.

## Terms and joins

**Grant:** externally issued operation and target authority with conditions. **Acceptance:** D7 decision that named material predicates have sufficient protected support. **Effect:** actual receiver-observed result, which may be completed, denied, partial or unknown. **Required evidence:** a witness the scoped claim depends on; its loss blocks the dependent new transition. **C13:** historical family for exact consequential-use binding, implemented as an explicit interface across AUTH, ACCEPT and effect receivers here; it is not a ninth golden record. L1 contains every relied-on boundary for the enabled claim; L2 reduces exposure and strengthens operation/evidence; L3 tests the stated stronger compromise with named surviving roots. The [Luna evidence note](../../research/notes/wave2/GOLDEN-CONTROL-EVIDENCE.md) records source locators and limits.
