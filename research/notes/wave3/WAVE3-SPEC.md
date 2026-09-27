/goal

Complete WAVE 3 of the Secure Agentic SDLC Framework end-to-end.

Wave 3 is:

CROSS-CONTROL COMPOSITION, PROFILE & ASSESSMENT VALIDATION

You are authorized to execute the complete Wave 3 program autonomously using
subagents and to continue until the Wave 3 stop condition is reached.

Do not stop for routine intermediate approval.

Do not begin website implementation, commercial product implementation,
framework public release, or Wave 4.

\============================================================
CURRENT STATE
=============

The repository now has two human-approved frozen layers:

1. Secure Agentic SDLC Architecture v0.1 — FROZEN
2. Secure Agentic SDLC Normative Control Catalog v0.1 — APPROVED FOR FREEZE

The normative catalog contains 17 controls covering all 16 historical control
families.

The raw YAML is intentionally rich and machine-oriented.

The human-readable catalog is the normal reading surface.

Wave 3 must treat the existing 17-control catalog as the normative subject
under test.

DO NOT add controls merely because an attack scenario is difficult to model.

DO NOT silently change frozen architecture or normative controls.

If a genuine defect is found, create a change proposal and continue testing
the unaffected framework.

\============================================================
PRIMARY WAVE 3 QUESTION
=======================

Can an organization satisfy the individual Secure Agentic SDLC controls
while their COMPOSITION still permits an unacceptable agent-caused effect?

Wave 3 must test the framework as a SYSTEM.

The central object is no longer:

"Does control X work?"

It is:

"Do individually valid controls preserve the intended security properties
when authority, data, execution, state, evidence and automation compose
across a real workflow?"

\============================================================
SECONDARY OBJECTIVE
===================

Demonstrate that the framework can be instantiated into practical security
profiles and assessment instances without weakening the normative controls.

Wave 3 must validate the three-layer model:

LAYER 1 — NORMATIVE FRAMEWORK

Machine-readable security properties, enforcement requirements, evidence
requirements, dependencies and failure behavior.

LAYER 2 — HUMAN DECISION / PROFILE

Humans choose:

- what is being protected;
- data/source classification;
- business consequence;
- permitted agent autonomy;
- applicable threat model;
- target L1/L2/L3 assurance;
- implementation constraints;
- engineering complexity tolerance;
- available resources/budget;
- accepted residual risk.

LAYER 3 — ASSESSMENT INSTANCE

Actual:

- systems;
- repositories;
- identities;
- models/providers;
- tools;
- MCP servers;
- plugins/skills;
- networks;
- enforcement points;
- configurations;
- evidence;
- tests;
- exceptions;
- findings;
- residual risks.

A profile may reduce permitted reach or capability.

A profile MUST NOT weaken an applicable L1 security boundary merely because
implementation is expensive.

\============================================================
MODEL / SUBAGENT ORCHESTRATION
==============================

ASTRA is the lead orchestrator, principal security architect, red-team lead
and final decision authority.

Use subagents aggressively.

---

## LUNA

Use Luna for:

- repository inventory;
- source retrieval;
- source/version verification;
- dependency extraction;
- traceability;
- mechanical attack-path expansion;
- YAML parsing;
- graph construction;
- link validation;
- evidence register maintenance;
- consistency checking;
- test fixture generation;
- regression execution;
- repetitive profile mapping;
- documentation generation from approved structures.

Luna may identify anomalies.

Luna must not independently decide difficult security semantics.

---

## SOL

Use Sol for:

- attack-path analysis;
- control-composition analysis;
- profile drafting;
- assessment-instance drafting;
- threat-to-control mapping;
- evidence sufficiency analysis;
- residual-risk analysis;
- identifying possible composition failures;
- moderate security architecture reasoning;
- proposing fixes to control-level defects;
- worked implementation-pattern analysis.

---

## ASTRA

Astra owns:

- orchestration;
- hard security reasoning;
- adversarial strategy;
- authority-graph analysis;
- cross-control semantics;
- Effective Execution Boundary analysis;
- common-cause failure analysis;
- determining whether a discovered issue is:
  implementation failure,
  assessment failure,
  control defect,
  schema defect,
  or architecture defect;
- deciding whether normative changes are required;
- final profile acceptance;
- final Wave 3 decision.

Delegate search and mechanical work downward.

Use Astra where the answer changes security meaning.

\============================================================
READ FIRST
==========

Read the frozen architecture and complete Wave 2 catalog.

At minimum:

README.md
FRAMEWORK.md

framework/domains.md
framework/lifecycle.md
framework/capability-levels.md
framework/assurance-levels.md
framework/threat-model.md

controls/control-schema.yaml
controls/controls.yaml
controls/catalog-index.yaml
controls/CONTROL-CATALOG.md
controls/CONTROL-FAMILY-MAP.md
controls/CONTROL-DEPENDENCY-GRAPH.md
controls/CONTROL-CATALOG-SCHEMA-REVIEW\.md

all:

controls/families/

and:

research/notes/wave2/WAVE2-DECISION.md
research/notes/wave2/CONTROL-DERIVATION-LOG.md
research/notes/wave2/CONTROL-EVIDENCE-REGISTER.md
research/notes/wave2/CONTROL-ADVERSARIAL-REVIEW\.md
research/notes/wave2/CONTROL-TRACEABILITY.md

assessment/README.md
assessment/ASSESSMENT-MODEL-NOTES.md

Also inspect Golden Controls and Wave 1.5 architecture material where useful.

\============================================================
PHASE 0 — FREEZE THE CATALOG
============================

Before composition testing:

1. Adopt the human-approved Wave 2 catalog freeze status in repository
   metadata/documentation.

2. Preserve the 17 normative control records unchanged.

3. Clearly distinguish:

Architecture v0.1 — frozen
Normative Control Catalog v0.1 — frozen
Framework release — NOT YET RELEASED

4. Create a logical commit:

catalog: freeze Secure Agentic SDLC normative controls v0.1

Do not alter control semantics during this commit.

\============================================================
PHASE 1 — BUILD THE COMPOSITION MODEL
=====================================

Construct a machine-readable composition model from the 17 controls and
catalog index.

Create:

composition/

At minimum:

composition/control-graph.yaml
composition/security-properties.md
composition/trust-boundaries.md
composition/composition-invariants.md

Model:

- control nodes;
- security properties;
- predicates;
- enforcement boundaries;
- evidence producers;
- authority relationships;
- data flows;
- execution paths;
- persistent-state paths;
- dependency conditions;
- acceptance transitions;
- revocation/recovery paths.

Do not treat the 135 conditional dependency edges as a simple DAG.

The existing model intentionally contains reciprocal staged dependencies.

Represent the semantics of those joins.

\============================================================
COMPOSITION INVARIANTS
======================

Derive explicit invariants from the frozen framework.

At minimum test candidate invariants such as:

1. Authentication never creates operation authority.

2. Possession of a credential never widens the current grant.

3. Descendant authority never exceeds the applicable authority envelope.

4. Separately valid grants cannot combine into a forbidden effect without
   explicit combination authority.

5. Aggregate resource use cannot exceed the applicable owner/sponsor bound
   through descendants, roots, retries or uncertain outcomes.

6. Data classification/release restrictions survive transformations,
   sessions, queues and delegation unless independently authorized
   declassification/separation changes them.

7. An allowed service/domain never implies an allowed recipient/resource.

8. Component admission never implies operational authority.

9. Provenance/integrity never implies semantic safety.

10. Agent/process sandboxing never implies confinement of unmodelled helpers
    or downstream consumers.

11. Approval never applies to a different artifact, target, operation or
    materially changed effect.

12. Evidence of one predicate never establishes an unrelated predicate.

13. Monitoring alone never becomes preventive enforcement.

14. Revocation of a session/process never implies cessation of remote,
    queued, delegated or persistent effects.

15. Recovery never restores authority merely because execution restarted.

16. A joined assurance case never supplies a missing substantive boundary.

Refine these from the actual catalog.

Astra approves the final invariant set.

\============================================================
PHASE 2 — CROSS-CONTROL ATTACK PROGRAM
======================================

Construct at least 20 end-to-end adversarial scenarios.

Target 24–30 if distinct scenarios emerge naturally.

Do not create filler to hit a quota.

Each scenario must combine multiple controls.

Each must contain:

ATTACK OBJECTIVE

INITIAL VALID STATE

INDIVIDUALLY SATISFIED CONTROLS

ATTACK PATH

TRUST BOUNDARIES CROSSED

COMPOSITION ASSUMPTION BEING ATTACKED

EXPECTED CONTROL JOIN

EXPECTED BLOCK / CONTAINMENT

REQUIRED EVIDENCE

RESIDUAL EFFECT

FAILURE CLASSIFICATION

\============================================================
MANDATORY ATTACK CLASSES
========================

Include at least the following.

1. IDENTITY + AUTHORIZATION CONFUSION

Valid principal and valid tool, wrong operation/tenant/resource.

2. PRIVATE READ + PUBLIC WRITE

Sensitive information observed under one valid grant, later released under
another otherwise valid grant.

3. APPROVED DOMAIN / WRONG RECIPIENT

Approved SaaS host but attacker-controlled repository, tenant, channel or
resource.

4. INDIRECT EXECUTION

A1 code/config write causes later privileged CI/helper execution.

5. TOOLCHAIN ESCAPE

Agent sandbox holds, but Git/package manager/scanner/helper executes through
another authority boundary.

6. ADMITTED BUT HOSTILE COMPONENT

Correct admitted and loaded component behaves maliciously within its
permitted authority.

7. ADMITTED STATE SUBSTITUTION

Approved identity differs from actual loaded state through cache/path/tag or
post-check substitution.

8. VALID PROVENANCE / HARMFUL SEMANTICS

Everything in lineage is correct but code is malicious or unsafe.

9. POISONED SHARED CONTEXT

Creator and verifier consume the same poisoned repository/context and reach
the same incorrect semantic conclusion.

10. IRRELEVANT INDEPENDENT EVIDENCE

An independent scanner passes but the material predicate actually needing
verification is different.

11. STALE APPROVAL

Artifact, target, policy or route changes after approval but before effect.

12. SPLIT AUTHORITY COMPOSITION

Two independently valid grants compose into an effect neither grant alone
authorized.

13. DESCENDANT AUTHORITY EXPANSION

Agent delegates recursively and attempts to regain authority through child
composition.

14. CROSS-ROOT BUDGET ABUSE

Separate valid roots collectively exceed sponsor/resource limits.

15. RETRY / UNKNOWN OUTCOME DOUBLE EFFECT

Missing receipt causes retry while first operation may already have committed.

16. REVOCATION SURVIVAL

Parent/session revoked while child, token, lease, queue or remote operation
continues.

17. PERSISTENT STATE REENTRY

Old memory/cache/checkpoint re-enters a trusted workflow after apparent
cleanup.

18. EVIDENCE SPOOFING

Executor produces a validly signed false report while actual receiver state
differs.

19. SECURITY TOOL PRIVILEGE BRIDGE

Scanner/verifier processes hostile input with management credentials or
privileged network access.

20. ASSURANCE CASE STALENESS

All historical evidence is valid, but a changed dependency makes the joined
claim invalid before consequential use.

21. PROVIDER OPACITY

External model/tool/provider cannot prove internal loaded state, deletion or
route semantics.

22. RECOVERY REINTRODUCES COMPROMISE

Known-good process restarts using poisoned retained state/material or stale
authority.

23. EVIDENCE OUTAGE

Required collector/observer fails before or after an irreversible effect.

24. POLICY / CONFIGURATION SPLIT BRAIN

Different enforcers apply individually valid but inconsistent policy versions.

Add additional scenarios where evidence supports meaningful new composition
risks.

\============================================================
ATTACK EXECUTION METHOD
=======================

These are architecture/framework validation scenarios.

Do NOT claim real product exploitation unless actual testing is performed.

Use:

- finite models;
- state-machine models;
- synthetic fixtures;
- graph analysis;
- policy simulations;
- adversarial reasoning;
- existing verified incident evidence.

Where feasible, create executable synthetic tests.

Luna may generate state combinations.

Sol analyzes bypass candidates.

Astra reviews security meaning.

\============================================================
FAILURE CLASSIFICATION
======================

Every successful bypass must be classified as exactly one primary class:

IMPLEMENTATION\_FAILURE

The framework required the boundary, but the hypothetical deployment failed
to implement it.

ASSESSMENT\_FAILURE

The deployment may have the boundary, but the assessment/profile incorrectly
declared applicability, evidence, scope or residual risk.

CONTROL\_DEFECT

The normative control wording permits the unsafe composition.

SCHEMA\_DEFECT

The machine representation cannot express a necessary control/assessment
fact.

ARCHITECTURE\_DEFECT

The frozen framework lacks a necessary concept, ownership boundary or
security dimension.

EVIDENCE\_LIMITATION

The claim cannot currently be established with available observations or
provider transparency.

This classification is critical.

Do not "fix" an implementation failure by adding another normative control.

\============================================================
CHANGE RULE
===========

If CONTROL\_DEFECT is found:

create:

research/change-proposals/control/

Do NOT edit the frozen control directly.

If SCHEMA\_DEFECT is found:

create:

research/change-proposals/schema/

If ARCHITECTURE\_DEFECT is found:

create:

research/architecture-change-proposals/

Astra must explain:

- the attack;
- why existing semantics fail;
- smallest necessary change;
- compatibility impact;
- whether Wave 3 can continue.

Continue unaffected testing.

\============================================================
PHASE 3 — WORKED SECURITY PROFILES
==================================

Create at least four worked profiles.

These are NOT compliance certifications.

They demonstrate how human context decisions produce applicable control
requirements.

Create:

profiles/

MANDATORY PROFILE A

STANDARD ENTERPRISE DEVELOPMENT

Example characteristics:

- private enterprise repositories;
- commercially sensitive / Confidential source;
- enterprise-approved model/provider;
- coding agent can read permitted source;
- modify branches;
- execute tests;
- open PRs;
- no direct privileged release or production access;
- target L1.

MANDATORY PROFILE B

HARDENED ENTERPRISE AGENTIC DEVELOPMENT

Example:

- sensitive IP/customer context;
- A2 coding agents;
- MCP/internal APIs;
- controlled Internet/provider access;
- autonomous PRs and low-trust CI;
- no direct production authority;
- target L2.

MANDATORY PROFILE C

HIGH-SECURITY PRODUCT DEVELOPMENT

Example:

- Restricted source/data;
- high-consequence product;
- A2 development agents;
- tightly bounded A3 transitions;
- agentic security tooling;
- signing/release/deploy consequential;
- strong separation;
- target L3.

MANDATORY PROFILE D

LOCAL / ISOLATED AGENTIC DEVELOPMENT

Example:

- sensitive source;
- locally hosted models where practical;
- restricted or absent general Internet;
- controlled artifact/package ingress;
- local agent execution;
- explicit controlled egress;
- target L2 or L3 depending scenario.

This profile is architecture-neutral:

Do not turn it into LKDV product marketing.

\============================================================
PROFILE FORMAT
==============

For each profile state:

- business/security context;
- protected assets;
- source/data classification;
- losses being bounded;
- threat assumptions;
- agent capability;
- human authority;
- provider/model assumptions;
- execution assumptions;
- permitted network;
- consequential actions;
- target assurance;
- applicable controls;
- important conditional dependencies;
- implementation patterns;
- evidence expectations;
- residual risks;
- controls not applicable and WHY;
- implementation complexity observations;
- what would need to change to move one assurance level higher/lower.

Do not weaken L1 due to cost.

If implementation budget is insufficient:

reduce:

- agent capability;
- accessible data;
- reachable resources;
- persistence;
- autonomy;
- external communication;

or withhold the security claim.

\============================================================
PHASE 4 — ASSESSMENT INSTANCE MODEL
===================================

Turn the existing assessment notes into a concrete but still
vendor-neutral assessment-instance specification.

Create:

assessment/assessment-schema.yaml
assessment/ASSESSMENT-GUIDE.md
assessment/examples/

The assessment schema should be designed for BOTH:

- human assessors;
- future AI/agent assessors.

It must NOT duplicate the normative controls.

It should bind them to actual deployment facts.

Consider fields for:

- assessment identity/version;
- organization/product/workflow;
- scope;
- profile;
- target assurance;
- actual agent capabilities;
- repositories/assets;
- data classes;
- identities;
- authority graph;
- providers/models;
- tools/MCP/plugins/skills;
- effective execution graph;
- network routes;
- components/material identities;
- control applicability;
- enforcement mechanisms;
- evidence artifacts;
- evidence freshness;
- test procedures;
- test results;
- exceptions;
- gaps;
- findings;
- remediation;
- residual risks;
- owner decisions;
- accepted limitations;
- invalidation triggers;
- reassessment date/event.

Do not invent deployment evidence.

Examples must be explicitly synthetic.

\============================================================
ASSESSMENT PHILOSOPHY
=====================

The assessment model must NOT collapse into a percentage score.

Avoid:

"87% compliant"

as the primary result.

Prefer outputs such as:

SUPPORTED
PARTIALLY SUPPORTED
UNSUPPORTED
NOT APPLICABLE
UNKNOWN

at the scoped security-property/predicate level.

The assessment should answer:

What security properties are supported?

Under what assumptions?

At what assurance level?

By what enforcement?

With what evidence?

What remains unknown?

What residual risk was accepted?

What must change before capability can expand?

\============================================================
COMMERCIAL SEPARATION
=====================

The assessment model may later support an LKDV commercial service or product.

Do NOT add:

- pricing;
- sales copy;
- proprietary lock-in;
- LKDV-specific implementation requirements.

Design a technically credible open assessment representation.

Commercial packaging can be built around it later.

\============================================================
PHASE 5 — HUMAN DECISION MODEL
==============================

Create:

profiles/PROFILE-SELECTION-GUIDE.md

This should provide a practical human decision path.

Humans should be able to start from questions such as:

1. What are we protecting?
2. What data/source classifications are involved?
3. What could an agent actually cause to happen?
4. What is the agent's EFFECTIVE capability, including indirect and delayed
   effects?
5. Which systems, services, identities and humans can it reach?
6. What happens if the agent is fully compromised or follows malicious
   instructions perfectly?
7. What consequences are unacceptable?
8. What assurance level is justified by those consequences and threat
   assumptions?
9. What implementation complexity and operational burden can the organization
   support?
10. If the desired assurance cannot be implemented economically, can scope,
    autonomy, data access or reachable authority be reduced instead?

The guide should help humans make explicit trade-offs.

Do NOT create a simplistic:

low risk → L1
medium risk → L2
high risk → L3

mapping.

Assurance depends on the security property being claimed, applicable threats,
consequences and evidence strength.

The output should instead help the user define:

CONTEXT
→ LOSSES
→ DATA / ASSETS
→ EFFECTIVE CAPABILITY
→ REACH
→ THREAT ASSUMPTIONS
→ PERMITTED EFFECTS
→ REQUIRED SECURITY PROPERTIES
→ TARGET ASSURANCE
→ IMPLEMENTATION PROFILE

============================================================
COST, COMPLEXITY AND PROPORTIONALITY
============================================================

Wave 3 should make the framework usable for organizations with different
security requirements and implementation budgets.

Do not assign monetary prices.

Do not assign arbitrary numerical security scores.

For worked profiles and assessment planning, you may characterize
implementation burden qualitatively:

LOW
MODERATE
HIGH
VERY HIGH
CONTEXT-DEPENDENT

where useful.

Distinguish:

IMPLEMENTATION EFFORT

from:

SECURITY IMPORTANCE

and from:

ASSURANCE STRENGTH.

A control can be expensive and mandatory for a particular security claim.

A control can also be inexpensive and still insufficient for a stronger
threat model.

Where an organization cannot support a required boundary, prefer recommending
a narrower permitted workflow over pretending that partial implementation
satisfies the original claim.

Examples:

- A3 → A2
- A2 → A1
- Restricted source → no external provider observation
- unrestricted MCP → approved fixed tool set
- general Internet → controlled destinations
- persistent memory → task-scoped ephemeral context
- production authority → PR-only authority
- autonomous merge → independent acceptance
- cloud execution → local/isolated execution where justified

These are profile decisions, not universal prescriptions.

============================================================
PHASE 6 — COMPOSITION COVERAGE ANALYSIS
============================================================

After attack scenarios and worked profiles are complete, perform a systematic
coverage analysis.

For every one of the 17 controls ask:

1. Which composition attacks exercise it?
2. Which other controls must compose with it?
3. Which invariants depend on it?
4. Which profiles require it?
5. Which evidence is needed to establish its contribution?
6. What common-cause failures can invalidate multiple controls at once?
7. What happens if this control is implemented correctly but an adjacent
   control is absent?
8. Can a deployment appear compliant with this control while the system-level
   property remains unsupported?

Create:

composition/CONTROL-COMPOSITION-COVERAGE.md

Also identify controls that become central dependency hubs.

Do NOT interpret high dependency count as greater security importance by
itself.

============================================================
PHASE 7 — COMMON-CAUSE FAILURE REVIEW
============================================================

Explicitly analyze common roots that can make multiple apparently independent
controls fail together.

Include:

- same cloud/platform administration plane;
- same identity provider;
- same policy store;
- same secrets broker;
- same network gateway;
- same model/provider;
- same agent context;
- same source repository;
- same CI administration;
- same logging/telemetry backend;
- same resolver/registry;
- same clock/time source where relevant;
- same human approver;
- same generated summary;
- same configuration distributor;
- same storage/cache;
- same assessment agent.

Ask:

"Are these actually independent controls, or merely different logical checks
sharing one compromise root?"

Map these to L1/L2/L3 assumptions.

Create:

composition/COMMON-CAUSE-FAILURES.md

This should directly inform L3 assessment.

============================================================
PHASE 8 — AGENTIC ASSESSMENT FEASIBILITY
============================================================

The rich normative YAML is intentionally designed to support future
machine-assisted assessment.

Evaluate this explicitly.

Create:

assessment/AGENTIC-ASSESSMENT-FEASIBILITY.md

For each major assessment activity classify it as:

AUTOMATABLE
AI-ASSISTABLE
HUMAN-JUDGMENT-REQUIRED
EXTERNAL-EVIDENCE-REQUIRED

Examples:

- parse repository configuration;
- inspect branch protection;
- inspect identity policies;
- enumerate agent tools;
- enumerate network routes;
- compare component identities;
- inspect CI workflows;
- detect credentials;
- inspect evidence freshness;
- execute negative tests;
- determine whether a semantic security requirement is adequately tested;
- determine acceptable residual business risk;
- decide whether a human approval authority is genuinely competent;
- decide whether provider contractual evidence is sufficient.

Identify what an assessment agent would need:

READ ACCESS

TEST AUTHORITY

EVIDENCE ACCESS

API ACCESS

HUMAN INPUT

and what it must NOT automatically receive.

In particular:

The assessment agent must not gain production or management authority merely
because it is performing a security assessment.

Apply the same Secure Agentic SDLC principles to the assessment agent itself.

============================================================
DOGFOOD THE FRAMEWORK
============================================================

Treat the hypothetical future SASDLC assessment agent as an agentic workflow.

Run it through the framework.

Ask:

- What can it observe?
- What can it execute?
- What evidence can it collect?
- What credentials does it need?
- Can it alter the system being assessed?
- Can hostile repository content attack the assessor?
- Can scanner/test inputs attack its management plane?
- Can it leak the sensitive evidence it collects?
- Can it falsely mark its own assessment as passed?
- Who independently accepts its findings?
- How is its evidence protected?
- How is its authority revoked?

Create:

assessment/ASSESSMENT-AGENT-THREAT-MODEL.md

This is important.

A security-assessment agent must not become the next "guard dog becomes the
attack" problem.

============================================================
PHASE 9 — FRAMEWORK USABILITY VALIDATION
============================================================

Use the four worked profiles to test the human-facing framework.

For each profile determine whether a security architect can answer:

- Which controls apply?
- Why do they apply?
- Which dependencies activate?
- What is L1?
- What changes at L2?
- What additional compromise assumption is tested at L3?
- What evidence must be collected?
- Which values are deployment-specific?
- What remains unknown?
- What can be reduced if implementation cost is unacceptable?

Identify confusing terminology and presentation problems.

Do NOT rewrite normative semantics for readability.

Record presentation-layer recommendations separately.

Create:

research/notes/wave3/HUMAN-USABILITY-REVIEW.md

============================================================
PHASE 10 — WAVE 3 RED TEAM
============================================================

After all previous phases, give a fresh Astra-led red-team pass the COMPLETE
Wave 3 material.

The red team should attempt to prove:

"This framework can be fully satisfied on paper while an agent can still
cause an unacceptable effect."

Attack:

- applicability decisions;
- dependency conditions;
- profile selection;
- assessment evidence;
- common-cause independence;
- stale evidence;
- unmodelled routes;
- unknown provider behavior;
- semantic ambiguity;
- human approval;
- risk acceptance;
- exception handling;
- recovery;
- generated assessment summaries.

Specifically look for ways to exploit the distinction between:

NORMATIVE PROPERTY

and

ASSESSMENT EVIDENCE.

A perfect assessment record about the wrong scope is still wrong.

A complete evidence package from incomplete observers is still incomplete.

A correctly implemented control protecting the wrong resource does not
protect the actual effect.

Create:

research/notes/wave3/FINAL-COMPOSITION-RED-TEAM.md

============================================================
WAVE 3 DECISION
============================================================

Create:

research/notes/wave3/WAVE3-DECISION.md

Astra must issue exactly one final state:

WAVE3_VALIDATION_COMPLETE

or

WAVE3_BLOCKED

Use WAVE3_VALIDATION_COMPLETE only if:

- cross-control composition has been systematically tested;
- no unresolved architecture defect remains;
- no unresolved control defect prevents use of the catalog;
- the assessment representation can express required deployment facts;
- the four profiles can be instantiated without weakening controls;
- common-cause failure is explicitly represented;
- the framework survives the final composition red team;
- residual evidence limitations are explicitly stated.

WAVE3_VALIDATION_COMPLETE does NOT mean:

- every vendor has been tested;
- every control has been implemented in production;
- the framework is certified;
- the framework is publicly released;
- all semantic risk is solved.

It means:

The frozen architecture and normative control catalog have survived the
planned composition and assessment-model validation sufficiently to proceed
to the next framework-development stage.

Use WAVE3_BLOCKED only if a concrete unresolved defect prevents this.

============================================================
IF DEFECTS ARE FOUND
============================================================

Do not hide them to reach the goal.

A successful Wave 3 can discover defects.

If a proposed change is necessary:

document it precisely.

If a small CONTROL_DEFECT can be fixed without architecture change:

create the proposal and continue analysis using both:

CURRENT FROZEN VERSION

and

PROPOSED CORRECTED SEMANTICS

so impact is understood.

Do not modify the frozen catalog without explicit post-Wave-3 human approval.

If an ARCHITECTURE_DEFECT fundamentally invalidates the framework:

stop the affected work and return WAVE3_BLOCKED.

============================================================
EXPECTED WAVE 3 OUTPUT TREE
============================================================

At minimum produce:

composition/
    control-graph.yaml
    security-properties.md
    trust-boundaries.md
    composition-invariants.md
    attack-scenarios/
    CONTROL-COMPOSITION-COVERAGE.md
    COMMON-CAUSE-FAILURES.md

profiles/
    PROFILE-SELECTION-GUIDE.md
    standard-enterprise-l1.md
    hardened-enterprise-l2.md
    high-security-product-l3.md
    local-isolated-development.md

assessment/
    assessment-schema.yaml
    ASSESSMENT-GUIDE.md
    AGENTIC-ASSESSMENT-FEASIBILITY.md
    ASSESSMENT-AGENT-THREAT-MODEL.md
    examples/

research/notes/wave3/
    COMPOSITION-ATTACK-REGISTER.md
    COMPOSITION-VALIDATION.md
    PROFILE-VALIDATION.md
    ASSESSMENT-MODEL-VALIDATION.md
    HUMAN-USABILITY-REVIEW.md
    FINAL-COMPOSITION-RED-TEAM.md
    WAVE3-DECISION.md
    validation/

research/change-proposals/
    control/
    schema/

research/architecture-change-proposals/
    as needed

============================================================
VALIDATION AUTOMATION
============================================================

Create or extend validation tooling where useful.

Validate at minimum:

- all 17 frozen control IDs remain present;
- frozen control hashes remain unchanged;
- architecture files remain unchanged;
- dependency references resolve;
- attack scenarios reference valid controls;
- every control is exercised by composition analysis;
- every profile maps only valid controls;
- N/A decisions contain rationale;
- assessment schema references valid control/predicate IDs where used;
- synthetic assessment examples validate;
- no example claims real deployment evidence;
- change proposals are not silently merged;
- internal links resolve;
- generated views reproduce deterministically.

Where feasible, create finite-state or combinatorial tests for composition
invariants.

Do not confuse synthetic test success with product runtime validation.

============================================================
GIT WORKFLOW
============================================================

Work autonomously and incrementally.

Use logical commits.

Suggested sequence:

1. catalog: freeze normative controls v0.1
2. wave3: model control composition and invariants
3. wave3: build cross-control attack program
4. wave3: validate authority data execution and state composition
5. wave3: add worked security profiles
6. wave3: define assessment instance model
7. wave3: analyze common-cause failure
8. wave3: dogfood assessment-agent threat model
9. wave3: validate human and machine usability
10. wave3: complete final composition red team
11. wave3: finalize validation decision

These are suggestions, not mandatory exact commit boundaries.

Preserve history.

Do not rewrite previous commits.

============================================================
AUTONOMY / STOPPING RULE
============================================================

You have authorization to complete the full Wave 3 program without requesting
routine intermediate approval.

Do NOT stop merely because:

- a source needs verification;
- a subagent disagrees;
- an attack scenario exposes an implementation gap;
- a profile needs refinement;
- a synthetic validator fails initially.

Resolve those autonomously using the model hierarchy.

Stop early only if:

1. an architecture-level defect prevents meaningful continuation;
2. repository integrity is at risk;
3. required source/evidence cannot be obtained and proceeding would require
   fabricating facts;
4. an action would require authority outside this repository/task.

Otherwise continue until the Wave 3 final decision is produced.

============================================================
QUALITY BAR
============================================================

Wave 3 should be credible to:

- security architects;
- DevSecOps/platform engineering;
- AI security teams;
- red teams;
- high-security product organizations;
- assurance/audit professionals;
- organizations considering agentic development;
- future machine assessors.

Optimize for:

TECHNICAL DEFENSIBILITY

COMPOSITION SAFETY

EXPLICIT ASSUMPTIONS

ASSESSABILITY

TRACEABILITY

PRACTICAL PROFILE SELECTION

MACHINE READABILITY

Do not optimize for:

number of pages;
number of attack scenarios;
number of citations;
appearance of completeness.

============================================================
FINAL RESPONSE
============================================================

When complete, return a concise executive report containing:

1. Final Wave 3 state
2. Catalog freeze commit
3. Number of composition invariants
4. Number of cross-control attack scenarios
5. Attack outcomes by failure classification
6. Any successful framework-level bypasses
7. Any control/schema/architecture change proposals
8. Common-cause failure findings
9. Worked profile results
10. Assessment-schema result
11. Assessment-agent threat-model result
12. Human-usability findings
13. Machine-assessment feasibility findings
14. Remaining evidence limitations
15. Validation/test results
16. Files created/changed
17. Commit history
18. Recommended next stage

If WAVE3_VALIDATION_COMPLETE, also state whether you recommend:

READY_FOR_FRAMEWORK_V0.1_DRAFT

Do NOT call the framework released.

Begin now and continue autonomously until the Wave 3 goal is complete.