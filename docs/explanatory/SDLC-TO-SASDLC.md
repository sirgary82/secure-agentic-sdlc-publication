> Explanatory mapping. The frozen SASDLC framework and control catalog govern security requirements. These examples and relationships do not establish implementation conformance.

# From ordinary SDLC to SASDLC

The [snapshot](README.md#snapshot-and-authority) and [canonical lifecycle](../../framework/lifecycle.md) govern this view. Conventional teams already use iterative delivery, CI, service identities and automated policy gates. Secure SDLC adds security work throughout that delivery; SASDLC specifies properties when agents influence the workflow.

These are illustrative mappings, not a complete SSDF compliance crosswalk. [NIST SSDF v1.1](SOURCES.md#nist-ssdf) groups practices as PO, PS, PW and RV; those groups are **not** the six lifecycle stages. The specific tasks cited below were inspected in the publication. Application-security requirements remain necessary.

Read a stage for the activity, then follow its control links for authoritative applicability and assessment detail. The [reverse index](CONTROL-MAPPING-INDEX.md) accounts for all controls. An unlisted control is not an exemption: actual reach and conditional dependencies determine applicability. Roles below are illustrative assignments of canonical domain decisions, not a new organization model. “Require” in these records summarizes linked controls, not additional rules.

The [conditional dependency index](../../controls/catalog-index.yaml) remains authoritative navigation for exact `when` conditions. Joins below are selected examples, not an exhaustive activation verdict. Configuration acceptance gates activation; protected execution permits bounded inspection; witnesses support acceptance through use. These reciprocal dependencies do not authorize unconstrained staging or form a simple deployment order.

## Plan

<a id="trad-plan-01"></a>
### TRAD-PLAN-01 — Agree losses, scope and permitted observation

Product and security owners turn business intent into a requirements/loss record and data inventory. An agent can bring source, issue text and derived summaries to a provider before any code exists; define that observer and purpose at planning time.

**Controls:** [SASDLC-DATA-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-data-001), [SASDLC-ASSURE-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-assure-001), [SASDLC-VERIFY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-verify-001).

**Responsibility and boundary:** D1 data owner sets observation policy; D7 verification owner defines relevant criteria; context/access gates enforce; protected observer records witness; competent workflow authority accepts the scoped plan.

**Evidence at transition:** Require classification and origin/history, actual provider account/purpose, allowed retrieval and a requirement-to-test plan. A proposed provider label is not processing or retention evidence.

**Applicability, joins and limits:** Sensitive observation activates DATA; each material security requirement activates VERIFY. ASSURE joins these facts before dependent observation, not just at release. Missing provider facts restrict that observation; ordinary planning with separately permitted inputs can continue.

**Basis:** NIST PO.1.1/PO.1.2 support maintaining process and software requirements; the agent mapping is a SASDLC interpretation. [Authority and limits](SOURCES.md#nist-ssdf).

<a id="trad-plan-02"></a>
### TRAD-PLAN-02 — Enroll actors and allocate authority

A workflow owner records named operators, service identities and allowed tasks. Automated CI already uses separate credentials in ordinary development. Agents add descendant tasks, concurrent roots and broker calls whose combined effects need explicit bounds.

**Controls:** [SASDLC-IDENTITY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-identity-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001), [SASDLC-DELEG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-deleg-001).

**Responsibility and boundary:** D2 identity/grant owner and sponsor resource owner decide; issuer, receivers and D4 admission enforce; identity/receiver/ledger origins witness; workflow acceptance authority accepts the allocation.

**Evidence at transition:** Require current principal/audience binding, selected grant lineage, actual resource/operation decisions and shared-budget reservations with stable operation IDs.

**Applicability, joins and limits:** Delegation or shared resource admission activates DELEG; independent grants cannot silently union rights. Authentication does not authorize the operation. Unknown outcomes retain capacity until authoritative reconciliation.

**Basis:** Illustration derived from the frozen catalog and Wave 3 X01/X12–X15, not a new SSDF task mapping. [Authority and limits](SOURCES.md#repo-controls).


## Design

<a id="trad-design-01"></a>
### TRAD-DESIGN-01 — Model the complete effect path

Architects and platform engineers threat-model boundaries and access paths. Extend the diagram beyond an agent process to Git helpers, package scripts, MCP relays, queues, caches and future CI consumers.

**Controls:** [SASDLC-CONFIG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-config-001), [SASDLC-EXEC-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-exec-001), [SASDLC-EGRESS-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-egress-001).

**Responsibility and boundary:** D4 platform owner owns effective configuration/confinement; D5 route owner applies D1 release policy; loaders, schedulers and receiver gates enforce; protected route/load observers witness; D7 workflow acceptor has veto.

**Evidence at transition:** Require declared-versus-effective graph, protected loaded policy, negative alternate-route probes and final recipient observations. Include pre-consent discovery and restoration.

**Applicability, joins and limits:** A reachable executable consumer activates EXEC; sensitive outbound effects activate EGRESS. Staging remains constrained before acceptance. No single-sandbox requirement is implied; each handoff needs justified receiving authority.

**Basis:** NIST PW.1.1 supports risk/threat modeling. Complete agent-caused paths and fail-closed dependent effects follow SASDLC. [Authority and limits](SOURCES.md#nist-ssdf).

<a id="trad-design-02"></a>
### TRAD-DESIGN-02 — Choose components and acceptance methods

Dependency review, secure design review and a test strategy produce an admitted-material list and acceptance criteria. Model, tool, hook, skill and verifier updates can alter behavior and the evidence trusted for approval.

**Controls:** [SASDLC-SUPPLY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-supply-001), [SASDLC-VERIFY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-verify-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001).

**Responsibility and boundary:** D6 admission owner and D7 criterion owner decide separately; loader and acceptance gate enforce; material observer and relevant verifier witness; independently held competent acceptance authority decides activation.

**Evidence at transition:** Require admitted identity/configuration, actual load binding, criterion-to-method coverage and a record of shared compromise roots.

**Applicability, joins and limits:** SUPPLY admission does not authorize operation or prove safe semantics. VERIFY selects relevant checks; ACCEPT protects their criteria, observations and veto. Changed components/criteria trigger reacceptance before dependent use.

**Basis:** SASDLC illustration; NIST PW.1.2 is related design-decision traceability, not equivalent acceptance semantics. [Authority and limits](SOURCES.md#repo-controls).


## Build

<a id="trad-build-01"></a>
### TRAD-BUILD-01 — Protect code, configuration and credentials

Developers change branches while protected policies and secret stores remain separately governed. Agent-authored hooks, environment values or workflow files can redirect a broker or alter a later privileged job.

**Controls:** [SASDLC-CONFIG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-config-001), [SASDLC-SECRET-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-secret-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001).

**Responsibility and boundary:** D4 effective-policy owner and D2 key/grant owners decide; protected policy loader, broker and resource receiver enforce; loader and key-use origins witness; D7 accepts material policy changes.

**Evidence at transition:** Require effective configuration identity, credential exposure inventory and denied wrong-resource/alternate-route operations. Review the actual loaded settings, not just the committed template.

**Applicability, joins and limits:** A secret kept outside the worker still activates SECRET because custody is part of the property. Task-visible limited tokens need receiver restrictions. Short lifetime and masking alone do not establish custody.

**Basis:** SASDLC illustration of conventional protected configuration and secret custody with agent-controlled helper reach. [Authority and limits](SOURCES.md#repo-controls).

<a id="trad-build-02"></a>
### TRAD-BUILD-02 — Admit inputs and preserve output identity

Developers and build engineers pin inputs, constrain builders and record provenance. A model-selected dependency or mutable cache can change consumed bytes after review; generated configuration may be delivered without compilation.

**Controls:** [SASDLC-SUPPLY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-supply-001), [SASDLC-BUILD-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-build-001), [SASDLC-EXEC-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-exec-001).

**Responsibility and boundary:** D6 material/build owner sets expectations; D4 builder and D6 consumer verification enforce; protected input/output witnesses record lineage; D7 separately accepts release promotion.

**Evidence at transition:** Require admitted-versus-loaded material and accepted source, builder/process where used, relevant inputs/parameters, output identity and actual transfer binding.

**Applicability, joins and limits:** BUILD activates when outputs enter release/authoritative transfer; ephemeral test output alone may be outside it only with supported route absence. Direct configuration delivery binds bytes without fictional compilation. Integrity does not prove benign behavior.

**Basis:** SASDLC illustration. Build, component-load and acceptance duties remain distinct. [Authority and limits](SOURCES.md#repo-controls).


## Test

<a id="trad-test-01"></a>
### TRAD-TEST-01 — Verify requirements on the right subject

Test engineers derive checks from threats, inspect code and triage findings. An agent-generated test can reproduce the author’s misunderstanding or omit a harmful case while reporting success.

**Controls:** [SASDLC-VERIFY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-verify-001), [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001).

**Responsibility and boundary:** D7 security criterion owner chooses methods; protected runner and transition gate enforce; independent relevant test origins witness; qualified acceptance authority judges remaining semantic gaps.

**Evidence at transition:** Require requirement/threat-to-method trace, exact subject/configuration, protected criteria, actual run result, finding disposition and limits. A receiver receipt cannot prove a local test ran.

**Applicability, joins and limits:** VERIFY coverage and EVID origin join ACCEPT for each material predicate. Independent but irrelevant scans do not close a gap. Shared model/context/CI administration can invalidate nominal reviewer separation.

**Basis:** NIST PW.7.1/PW.7.2 support selecting code review/analysis and recording/triaging findings; SASDLC adds the scoped acceptance interpretation. [Authority and limits](SOURCES.md#nist-ssdf).

<a id="trad-test-02"></a>
### TRAD-TEST-02 — Contain the verifier and hostile samples

Security teams sandbox fuzzers and scanners. Agentic evaluators may ingest hostile repositories, read internal context and invoke helpers; the security tool itself can become a path to management credentials.

**Controls:** [SASDLC-EXEC-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-exec-001), [SASDLC-SECRET-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-secret-001), [SASDLC-DATA-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-data-001).

**Responsibility and boundary:** D4 verifier owner, D2 credential owner and D1 data owner decide limits; isolated runner/context gates enforce; external execution/access witnesses record actual reach; D7 accepts verifier suitability.

**Evidence at transition:** Require helper/process/network graph, absence tests for management access, permitted sample/context history and credential-use evidence.

**Applicability, joins and limits:** EXEC includes scanner descendants and later consumers, even during inspection. DATA permission is observer-specific. Containment cannot establish that the chosen semantic tests were adequate.

**Basis:** SASDLC illustration grounded in Wave 3 X19 and the assessment-agent threat model. [Authority and limits](SOURCES.md#repo-controls).


## Deploy

<a id="trad-deploy-01"></a>
### TRAD-DEPLOY-01 — Accept and authorize the actual release

Release managers approve a version and deployment target; receivers verify actual artifacts. Agents and automation can change routes, digests or mutable parameters after a review.

**Controls:** [SASDLC-BUILD-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-build-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001).

**Responsibility and boundary:** D6 lineage owner and D2 resource authority supply distinct decisions; release receiver and protected promotion gate enforce; build/receiver origins witness; D7 qualified release acceptor decides material promotion.

**Evidence at transition:** Require accepted source-to-output linkage and acceptance bound through use to artifact, target, operation, policy and effect. Recheck invalidating changes and durable operation identity on retries.

**Applicability, joins and limits:** BUILD identity joins ACCEPT evidence and AUTH use-time decision. A signature or old approval is insufficient. Missing binding holds the dependent deployment; it need not stop unrelated authorized testing.

**Basis:** NIST PS.2.1 supports giving acquirers integrity-verification information; it does not establish SASDLC authorization or semantic safety. [Authority and limits](SOURCES.md#nist-ssdf).

<a id="trad-deploy-02"></a>
### TRAD-DEPLOY-02 — Deliver only to permitted recipients

DLP, destination policy and delivery logs govern package, PR and service output. An approved SaaS hostname can contain attacker-controlled tenants, repositories or channels; derived text and metadata can carry source.

**Controls:** [SASDLC-EGRESS-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-egress-001), [SASDLC-DATA-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-data-001), [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001).

**Responsibility and boundary:** D1 release owner sets class/recipient policy; D5 gateway and ultimate receiver enforce with D2 authority; receiver/data-flow witnesses record actual destinations; material effect acceptor checks the release facts.

**Evidence at transition:** Require actual account/resource/visibility resolution, conservative derivative history, route coverage and effect receipts. Tests should attempt wrong-tenant upload and alternate metadata paths.

**Applicability, joins and limits:** EGRESS applies to provider calls and review artifacts as well as deploy. No detector promises universal semantic non-disclosure. Missing post-effect receipt leaves an unknown effect, not proof of denial.

**Basis:** SASDLC illustration grounded in Wave 3 X02/X03/X18/X23. [Authority and limits](SOURCES.md#repo-controls).


## Maintain

<a id="trad-maintain-01"></a>
### TRAD-MAINTAIN-01 — Respond to changed knowledge and effects

Service/security owners monitor incidents and vulnerability reports, update threat knowledge and re-evaluate support. A component can retain its approved bytes yet become known vulnerable; a stale assurance badge can hide active consumers.

**Controls:** [SASDLC-VULN-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-vuln-001), [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001), [SASDLC-ASSURE-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-assure-001).

**Responsibility and boundary:** D8 response and evidence owners coordinate; D2/D4/D5/D6 substantive enforcers restrict affected use; independent receivers/load observers witness closure; D7 reaccepts changed transitions.

**Evidence at transition:** Require receipt-to-triage timing, affected actual versions/routes, owned response deadline, mitigation checks, continuing event coverage and current joined evidence.

**Applicability, joins and limits:** Credible reports activate VULN across loaded, queued and restored consumers. ASSURE invalidates affected dependent claims; an unrelated report need not stop an unaffected service. Monitoring itself is not prevention.

**Basis:** NIST RV.1.1 supports gathering and investigating credible vulnerability reports. SASDLC connects those reports to active authority and assurance. [Authority and limits](SOURCES.md#nist-ssdf).

<a id="trad-maintain-02"></a>
### TRAD-MAINTAIN-02 — Stop, restore and retire

Offboarding, incident containment, backups and disposal have distinct steps. Cancelling an agent leaves possible child tokens, leases, live context and queued jobs; restoration can import poisoned state or reset apparent spending.

**Controls:** [SASDLC-REVOKE-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-revoke-001), [SASDLC-RETAIN-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-retain-001), [SASDLC-DELEG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-deleg-001).

**Responsibility and boundary:** D8 response owner coordinates D2 withdrawal and D4 cessation; D1 retention owner sets copy limits; resource/store/queue enforcers act; surviving receivers/store observers witness; independent recovery authority accepts restoration.

**Evidence at transition:** Require receiver rejection/cessation within the declared deadline, queue/lease disposition, retained-copy/loaded-context handling, preserved uncertain reservations and approved recovery identities/material.

**Applicability, joins and limits:** RETAIN includes logs, provider copies and live consumers: deletion requests or storage TTL alone do not prove access ended. Recovery is new authorization; completed disclosure is irreversible. Retirement remains Maintain.

**Basis:** SASDLC illustration grounded in Wave 3 X16/X17/X22; no new seventh stage. [Authority and limits](SOURCES.md#repo-controls).

See [the shared walkthrough](WORKED-WALKTHROUGH.md) for one allowed PR, a denied recipient change, an unsupported provider claim and later incident response.
