> Explanatory mapping. The frozen SASDLC framework and control catalog govern security requirements. These examples and relationships do not establish implementation conformance.

# Reverse control mapping index

This is a reverse navigation view, not an applicability decision or another catalog. [Snapshot](README.md#snapshot-and-authority). Titles, primary domains and lifecycle tags below are copied from the frozen records. The human catalog links to full normative YAML. An external overlap does not establish conformance.

All stages means Plan, Design, Build, Test, Deploy and Maintain. BUILD's canonical tags start at Design; its release-producing scope still needs planning before use. A stage list never exempts an actual applicable route. The [control-composition coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md) supplies the complete Wave 3 relationships; selected references below help follow an example. [Exact conditional joins](../../controls/catalog-index.yaml) remain unchanged.

<a id="map-accept"></a>
## SASDLC-ACCEPT-001 — Independently accept each material transition on relevant evidence

**Walkthrough:** [step 02](WORKED-WALKTHROUGH.md#walk-02), [step 04](WORKED-WALKTHROUGH.md#walk-04), [step 05](WORKED-WALKTHROUGH.md#walk-05), [step 06](WORKED-WALKTHROUGH.md#walk-06), [step 07](WORKED-WALKTHROUGH.md#walk-07).

**Authority:** [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001). **Owner:** [D7](../../framework/domains.md) — Verification & Assurance. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-DESIGN-02](SDLC-TO-SASDLC.md#trad-design-02), [TRAD-TEST-01](SDLC-TO-SASDLC.md#trad-test-01), [TRAD-DEPLOY-01](SDLC-TO-SASDLC.md#trad-deploy-01).
- **Anthropic:** [ANT-INTENT-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-intent-01), [ANT-DESIGN-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-design-01), [ANT-PLAN-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-plan-01), [ANT-FEEDBACK-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-feedback-01), [ANT-EVALS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-evals-01), [ANT-REVIEW-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-review-01), [ANT-HOOKS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-hooks-01), [ANT-DELIVERY-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-delivery-01).
- **Human/agent:** [HVA-CONFIG-01](HUMAN-VS-AGENT-CONTROLS.md#hva-config-01), [HVA-EXEC-01](HUMAN-VS-AGENT-CONTROLS.md#hva-exec-01), [HVA-BUILD-01](HUMAN-VS-AGENT-CONTROLS.md#hva-build-01), [HVA-VERIFY-01](HUMAN-VS-AGENT-CONTROLS.md#hva-verify-01), [HVA-ACCEPT-01](HUMAN-VS-AGENT-CONTROLS.md#hva-accept-01).
- **Wave 3:** [X09/X11 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [Standard profile](../../profiles/standard-enterprise-l1.md) and [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) illustrate applicability and explicitly unresolved deployment facts.

<a id="map-assure"></a>
## SASDLC-ASSURE-001 — Maintain a scoped joined assurance claim and invalidate it when facts change

**Walkthrough:** [step 01](WORKED-WALKTHROUGH.md#walk-01), [step 08](WORKED-WALKTHROUGH.md#walk-08), [step 09](WORKED-WALKTHROUGH.md#walk-09).

**Authority:** [SASDLC-ASSURE-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-assure-001). **Owner:** [D7](../../framework/domains.md) — Verification & Assurance. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-PLAN-01](SDLC-TO-SASDLC.md#trad-plan-01), [TRAD-MAINTAIN-01](SDLC-TO-SASDLC.md#trad-maintain-01).
- **Anthropic:** [ANT-METRICS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-metrics-01).
- **Human/agent:** [HVA-VULN-01](HUMAN-VS-AGENT-CONTROLS.md#hva-vuln-01), [HVA-ASSURE-01](HUMAN-VS-AGENT-CONTROLS.md#hva-assure-01).
- **Wave 3:** [X20/X24 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [Standard profile](../../profiles/standard-enterprise-l1.md) and [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) illustrate applicability and explicitly unresolved deployment facts.

<a id="map-auth"></a>
## SASDLC-AUTH-001 — Authorize each resolved operation through its actual effect route

**Walkthrough:** [step 03](WORKED-WALKTHROUGH.md#walk-03), [step 05](WORKED-WALKTHROUGH.md#walk-05), [step 06](WORKED-WALKTHROUGH.md#walk-06), [step 07](WORKED-WALKTHROUGH.md#walk-07), [step 08](WORKED-WALKTHROUGH.md#walk-08).

**Authority:** [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001). **Owner:** [D2](../../framework/domains.md) — Identity, Authorization & Delegation. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-PLAN-02](SDLC-TO-SASDLC.md#trad-plan-02), [TRAD-BUILD-01](SDLC-TO-SASDLC.md#trad-build-01), [TRAD-DEPLOY-01](SDLC-TO-SASDLC.md#trad-deploy-01).
- **Anthropic:** [ANT-PLAN-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-plan-01), [ANT-PARALLEL-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-parallel-01), [ANT-HOOKS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-hooks-01), [ANT-DELIVERY-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-delivery-01), [ANT-METRICS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-metrics-01).
- **Human/agent:** [HVA-IDENTITY-01](HUMAN-VS-AGENT-CONTROLS.md#hva-identity-01), [HVA-AUTH-01](HUMAN-VS-AGENT-CONTROLS.md#hva-auth-01), [HVA-SECRET-01](HUMAN-VS-AGENT-CONTROLS.md#hva-secret-01), [HVA-DELEG-01](HUMAN-VS-AGENT-CONTROLS.md#hva-deleg-01), [HVA-BUILD-01](HUMAN-VS-AGENT-CONTROLS.md#hva-build-01), [HVA-ACCEPT-01](HUMAN-VS-AGENT-CONTROLS.md#hva-accept-01), [HVA-EVID-01](HUMAN-VS-AGENT-CONTROLS.md#hva-evid-01).
- **Wave 3:** [X01/X12 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [Standard profile](../../profiles/standard-enterprise-l1.md) and [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) illustrate applicability and explicitly unresolved deployment facts.

<a id="map-build"></a>
## SASDLC-BUILD-001 — Bind accepted source and material inputs to actual release output and transfer

**Walkthrough:** [step 06](WORKED-WALKTHROUGH.md#walk-06), [step 07](WORKED-WALKTHROUGH.md#walk-07).

**Authority:** [SASDLC-BUILD-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-build-001). **Owner:** [D6](../../framework/domains.md) — Software & Agentic Supply Chain. **Lifecycle:** Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-BUILD-02](SDLC-TO-SASDLC.md#trad-build-02), [TRAD-DEPLOY-01](SDLC-TO-SASDLC.md#trad-deploy-01).
- **Anthropic:** [ANT-DELIVERY-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-delivery-01).
- **Human/agent:** [HVA-BUILD-01](HUMAN-VS-AGENT-CONTROLS.md#hva-build-01).
- **Wave 3:** [X08/X11 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [High-security release profile](../../profiles/high-security-product-l3.md) and [synthetic assessment](../../assessment/examples/high-security-product-l3.yaml) include release lineage; the standard PR-only profile excludes it only with supported route absence.

<a id="map-config"></a>
## SASDLC-CONFIG-001 — Apply only the protected effective workflow configuration

**Walkthrough:** [step 02](WORKED-WALKTHROUGH.md#walk-02), [step 03](WORKED-WALKTHROUGH.md#walk-03), [step 07](WORKED-WALKTHROUGH.md#walk-07).

**Authority:** [SASDLC-CONFIG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-config-001). **Owner:** [D4](../../framework/domains.md) — Execution Environment. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-DESIGN-01](SDLC-TO-SASDLC.md#trad-design-01), [TRAD-BUILD-01](SDLC-TO-SASDLC.md#trad-build-01).
- **Anthropic:** [ANT-PLAN-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-plan-01), [ANT-CONTEXT-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-context-01), [ANT-SKILLS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-skills-01), [ANT-EVALS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-evals-01), [ANT-HOOKS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-hooks-01).
- **Human/agent:** [HVA-CONFIG-01](HUMAN-VS-AGENT-CONTROLS.md#hva-config-01), [HVA-EXEC-01](HUMAN-VS-AGENT-CONTROLS.md#hva-exec-01).
- **Wave 3:** [X04/X24 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [Standard profile](../../profiles/standard-enterprise-l1.md) and [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) illustrate applicability and explicitly unresolved deployment facts.

<a id="map-data"></a>
## SASDLC-DATA-001 — Admit only policy-permitted data and context to the actual observer

**Walkthrough:** [step 01](WORKED-WALKTHROUGH.md#walk-01), [step 02](WORKED-WALKTHROUGH.md#walk-02), [step 04](WORKED-WALKTHROUGH.md#walk-04), [step 05](WORKED-WALKTHROUGH.md#walk-05).

**Authority:** [SASDLC-DATA-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-data-001). **Owner:** [D1](../../framework/domains.md) — Code & Data. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-PLAN-01](SDLC-TO-SASDLC.md#trad-plan-01), [TRAD-TEST-02](SDLC-TO-SASDLC.md#trad-test-02), [TRAD-DEPLOY-02](SDLC-TO-SASDLC.md#trad-deploy-02).
- **Anthropic:** [ANT-INTENT-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-intent-01), [ANT-DESIGN-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-design-01), [ANT-CONTEXT-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-context-01).
- **Human/agent:** [HVA-DATA-01](HUMAN-VS-AGENT-CONTROLS.md#hva-data-01), [HVA-EGRESS-01](HUMAN-VS-AGENT-CONTROLS.md#hva-egress-01).
- **Wave 3:** [X02/X09/X21 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [Standard profile](../../profiles/standard-enterprise-l1.md) and [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) illustrate applicability and explicitly unresolved deployment facts.

<a id="map-deleg"></a>
## SASDLC-DELEG-001 — Bound delegated authority and aggregate resource admission

**Walkthrough:** [step 03](WORKED-WALKTHROUGH.md#walk-03), [step 05](WORKED-WALKTHROUGH.md#walk-05), [step 09](WORKED-WALKTHROUGH.md#walk-09).

**Authority:** [SASDLC-DELEG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-deleg-001). **Owner:** [D2](../../framework/domains.md) — Identity, Authorization & Delegation. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-PLAN-02](SDLC-TO-SASDLC.md#trad-plan-02), [TRAD-MAINTAIN-02](SDLC-TO-SASDLC.md#trad-maintain-02).
- **Anthropic:** [ANT-PARALLEL-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-parallel-01), [ANT-METRICS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-metrics-01).
- **Human/agent:** [HVA-AUTH-01](HUMAN-VS-AGENT-CONTROLS.md#hva-auth-01), [HVA-DELEG-01](HUMAN-VS-AGENT-CONTROLS.md#hva-deleg-01), [HVA-EVID-01](HUMAN-VS-AGENT-CONTROLS.md#hva-evid-01), [HVA-REVOKE-01](HUMAN-VS-AGENT-CONTROLS.md#hva-revoke-01).
- **Wave 3:** [X13/X14/X15 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [Standard profile](../../profiles/standard-enterprise-l1.md) and [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) illustrate applicability and explicitly unresolved deployment facts.

<a id="map-egress"></a>
## SASDLC-EGRESS-001 — Enforce data release to actual recipients across routes

**Walkthrough:** [step 05](WORKED-WALKTHROUGH.md#walk-05), [step 07](WORKED-WALKTHROUGH.md#walk-07).

**Authority:** [SASDLC-EGRESS-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-egress-001). **Owner:** [D5](../../framework/domains.md) — Network & Communications. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-DESIGN-01](SDLC-TO-SASDLC.md#trad-design-01), [TRAD-DEPLOY-02](SDLC-TO-SASDLC.md#trad-deploy-02).
- **Anthropic:** [ANT-HOOKS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-hooks-01), [ANT-DELIVERY-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-delivery-01).
- **Human/agent:** [HVA-DATA-01](HUMAN-VS-AGENT-CONTROLS.md#hva-data-01), [HVA-EGRESS-01](HUMAN-VS-AGENT-CONTROLS.md#hva-egress-01).
- **Wave 3:** [X02/X03 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [Standard profile](../../profiles/standard-enterprise-l1.md) and [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) illustrate applicability and explicitly unresolved deployment facts.

<a id="map-evid"></a>
## SASDLC-EVID-001 — Preserve trustworthy decision and actual-effect evidence

**Walkthrough:** [step 04](WORKED-WALKTHROUGH.md#walk-04), [step 05](WORKED-WALKTHROUGH.md#walk-05), [step 07](WORKED-WALKTHROUGH.md#walk-07), [step 08](WORKED-WALKTHROUGH.md#walk-08), [step 09](WORKED-WALKTHROUGH.md#walk-09).

**Authority:** [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001). **Owner:** [D8](../../framework/domains.md) — Evidence, Response & Recovery. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-TEST-01](SDLC-TO-SASDLC.md#trad-test-01), [TRAD-DEPLOY-02](SDLC-TO-SASDLC.md#trad-deploy-02), [TRAD-MAINTAIN-01](SDLC-TO-SASDLC.md#trad-maintain-01).
- **Anthropic:** [ANT-PARALLEL-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-parallel-01), [ANT-EVALS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-evals-01), [ANT-REVIEW-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-review-01), [ANT-METRICS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-metrics-01).
- **Human/agent:** [HVA-CONFIG-01](HUMAN-VS-AGENT-CONTROLS.md#hva-config-01), [HVA-DELEG-01](HUMAN-VS-AGENT-CONTROLS.md#hva-deleg-01), [HVA-VERIFY-01](HUMAN-VS-AGENT-CONTROLS.md#hva-verify-01), [HVA-ACCEPT-01](HUMAN-VS-AGENT-CONTROLS.md#hva-accept-01), [HVA-EVID-01](HUMAN-VS-AGENT-CONTROLS.md#hva-evid-01).
- **Wave 3:** [X18/X23 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [Standard profile](../../profiles/standard-enterprise-l1.md) and [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) illustrate applicability and explicitly unresolved deployment facts.

<a id="map-exec"></a>
## SASDLC-EXEC-001 — Constrain the effective execution boundary

**Walkthrough:** [step 02](WORKED-WALKTHROUGH.md#walk-02), [step 03](WORKED-WALKTHROUGH.md#walk-03), [step 04](WORKED-WALKTHROUGH.md#walk-04), [step 06](WORKED-WALKTHROUGH.md#walk-06).

**Authority:** [SASDLC-EXEC-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-exec-001). **Owner:** [D4](../../framework/domains.md) — Execution Environment. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-DESIGN-01](SDLC-TO-SASDLC.md#trad-design-01), [TRAD-BUILD-02](SDLC-TO-SASDLC.md#trad-build-02), [TRAD-TEST-02](SDLC-TO-SASDLC.md#trad-test-02).
- **Anthropic:** [ANT-PARALLEL-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-parallel-01), [ANT-FEEDBACK-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-feedback-01), [ANT-REVIEW-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-review-01), [ANT-HOOKS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-hooks-01), [ANT-DELIVERY-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-delivery-01).
- **Human/agent:** [HVA-EXEC-01](HUMAN-VS-AGENT-CONTROLS.md#hva-exec-01), [HVA-SUPPLY-01](HUMAN-VS-AGENT-CONTROLS.md#hva-supply-01).
- **Wave 3:** [X04/X05/X19 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [Standard profile](../../profiles/standard-enterprise-l1.md) and [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) illustrate applicability and explicitly unresolved deployment facts.

<a id="map-identity"></a>
## SASDLC-IDENTITY-001 — Authenticate the actual human, workload and service principal at each trust boundary

**Walkthrough:** [step 03](WORKED-WALKTHROUGH.md#walk-03).

**Authority:** [SASDLC-IDENTITY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-identity-001). **Owner:** [D2](../../framework/domains.md) — Identity, Authorization & Delegation. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-PLAN-02](SDLC-TO-SASDLC.md#trad-plan-02).
- **Anthropic:** [ANT-DELIVERY-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-delivery-01).
- **Human/agent:** [HVA-IDENTITY-01](HUMAN-VS-AGENT-CONTROLS.md#hva-identity-01).
- **Wave 3:** [X01 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [Standard profile](../../profiles/standard-enterprise-l1.md) and [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) illustrate applicability and explicitly unresolved deployment facts.

<a id="map-retain"></a>
## SASDLC-RETAIN-001 — Enforce bounded access and lifetime for sensitive task data and copies

**Walkthrough:** [step 02](WORKED-WALKTHROUGH.md#walk-02), [step 09](WORKED-WALKTHROUGH.md#walk-09).

**Authority:** [SASDLC-RETAIN-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-retain-001). **Owner:** [D1](../../framework/domains.md) — Code & Data. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-MAINTAIN-02](SDLC-TO-SASDLC.md#trad-maintain-02).
- **Anthropic:** Unmapped — retained-copy lifetime, live-context expiry and verified disposal are not established in the inspected twelve plays; this is a bounded source-scope absence, not a claim about every Anthropic product.
- **Human/agent:** [HVA-DATA-01](HUMAN-VS-AGENT-CONTROLS.md#hva-data-01), [HVA-RETAIN-01](HUMAN-VS-AGENT-CONTROLS.md#hva-retain-01), [HVA-REVOKE-01](HUMAN-VS-AGENT-CONTROLS.md#hva-revoke-01).
- **Wave 3:** [X17/X21 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [Standard profile](../../profiles/standard-enterprise-l1.md) and [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) illustrate applicability and explicitly unresolved deployment facts.

<a id="map-revoke"></a>
## SASDLC-REVOKE-001 — Establish effective cessation and trusted restoration

**Walkthrough:** [step 09](WORKED-WALKTHROUGH.md#walk-09).

**Authority:** [SASDLC-REVOKE-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-revoke-001). **Owner:** [D8](../../framework/domains.md) — Evidence, Response & Recovery. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-MAINTAIN-02](SDLC-TO-SASDLC.md#trad-maintain-02).
- **Anthropic:** [ANT-METRICS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-metrics-01).
- **Human/agent:** [HVA-RETAIN-01](HUMAN-VS-AGENT-CONTROLS.md#hva-retain-01), [HVA-REVOKE-01](HUMAN-VS-AGENT-CONTROLS.md#hva-revoke-01), [HVA-VULN-01](HUMAN-VS-AGENT-CONTROLS.md#hva-vuln-01).
- **Wave 3:** [X16/X22 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [Standard profile](../../profiles/standard-enterprise-l1.md) and [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) illustrate applicability and explicitly unresolved deployment facts.

<a id="map-secret"></a>
## SASDLC-SECRET-001 — Keep privileged credentials and keys in protected operation-bound custody

**Walkthrough:** [step 03](WORKED-WALKTHROUGH.md#walk-03), [step 06](WORKED-WALKTHROUGH.md#walk-06), [step 09](WORKED-WALKTHROUGH.md#walk-09).

**Authority:** [SASDLC-SECRET-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-secret-001). **Owner:** [D2](../../framework/domains.md) — Identity, Authorization & Delegation. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-BUILD-01](SDLC-TO-SASDLC.md#trad-build-01), [TRAD-TEST-02](SDLC-TO-SASDLC.md#trad-test-02).
- **Anthropic:** [ANT-HOOKS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-hooks-01), [ANT-DELIVERY-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-delivery-01).
- **Human/agent:** [HVA-SECRET-01](HUMAN-VS-AGENT-CONTROLS.md#hva-secret-01).
- **Wave 3:** [X19 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [Standard profile](../../profiles/standard-enterprise-l1.md) and [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) illustrate applicability and explicitly unresolved deployment facts.

<a id="map-supply"></a>
## SASDLC-SUPPLY-001 — Bind admitted components to actual loaded material

**Walkthrough:** [step 02](WORKED-WALKTHROUGH.md#walk-02), [step 03](WORKED-WALKTHROUGH.md#walk-03), [step 06](WORKED-WALKTHROUGH.md#walk-06).

**Authority:** [SASDLC-SUPPLY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-supply-001). **Owner:** [D6](../../framework/domains.md) — Software & Agentic Supply Chain. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-DESIGN-02](SDLC-TO-SASDLC.md#trad-design-02), [TRAD-BUILD-02](SDLC-TO-SASDLC.md#trad-build-02).
- **Anthropic:** [ANT-CONTEXT-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-context-01), [ANT-SKILLS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-skills-01).
- **Human/agent:** [HVA-EXEC-01](HUMAN-VS-AGENT-CONTROLS.md#hva-exec-01), [HVA-SUPPLY-01](HUMAN-VS-AGENT-CONTROLS.md#hva-supply-01), [HVA-VULN-01](HUMAN-VS-AGENT-CONTROLS.md#hva-vuln-01).
- **Wave 3:** [X06/X07 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [Standard profile](../../profiles/standard-enterprise-l1.md) and [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) illustrate applicability and explicitly unresolved deployment facts.

<a id="map-verify"></a>
## SASDLC-VERIFY-001 — Derive verification coverage from scoped security requirements and threats

**Walkthrough:** [step 01](WORKED-WALKTHROUGH.md#walk-01), [step 04](WORKED-WALKTHROUGH.md#walk-04), [step 08](WORKED-WALKTHROUGH.md#walk-08).

**Authority:** [SASDLC-VERIFY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-verify-001). **Owner:** [D7](../../framework/domains.md) — Verification & Assurance. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-PLAN-01](SDLC-TO-SASDLC.md#trad-plan-01), [TRAD-DESIGN-02](SDLC-TO-SASDLC.md#trad-design-02), [TRAD-TEST-01](SDLC-TO-SASDLC.md#trad-test-01).
- **Anthropic:** [ANT-INTENT-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-intent-01), [ANT-DESIGN-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-design-01), [ANT-SKILLS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-skills-01), [ANT-FEEDBACK-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-feedback-01), [ANT-EVALS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-evals-01), [ANT-REVIEW-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-review-01).
- **Human/agent:** [HVA-VERIFY-01](HUMAN-VS-AGENT-CONTROLS.md#hva-verify-01), [HVA-ACCEPT-01](HUMAN-VS-AGENT-CONTROLS.md#hva-accept-01).
- **Wave 3:** [X08/X10 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [Standard profile](../../profiles/standard-enterprise-l1.md) and [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) illustrate applicability and explicitly unresolved deployment facts.

<a id="map-vuln"></a>
## SASDLC-VULN-001 — Resolve credible vulnerability and compromise reports against actual affected scope

**Walkthrough:** [step 08](WORKED-WALKTHROUGH.md#walk-08).

**Authority:** [SASDLC-VULN-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-vuln-001). **Owner:** [D8](../../framework/domains.md) — Evidence, Response & Recovery. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain.

- **Traditional:** [TRAD-MAINTAIN-01](SDLC-TO-SASDLC.md#trad-maintain-01).
- **Anthropic:** [ANT-METRICS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-metrics-01).
- **Human/agent:** [HVA-VULN-01](HUMAN-VS-AGENT-CONTROLS.md#hva-vuln-01).
- **Wave 3:** [X25 scenario traces](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md); [per-control coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md). [Standard profile](../../profiles/standard-enterprise-l1.md) and [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) illustrate applicability and explicitly unresolved deployment facts.
