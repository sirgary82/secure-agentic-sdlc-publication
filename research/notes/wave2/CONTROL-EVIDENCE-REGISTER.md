# Wave 2 control evidence register

This register separates direct source facts, framework inferences, and normative choices for the accepted 17 records. The source register is the canonical bibliography: IDs below link to its existing record headings. Fresh checks dated 2026-09-27 are marked; other items reuse the existing verified Wave 1/Golden research record and were not all reopened in this pass. A source citation supports only the stated locator and scope.

## Source-to-control trace

| Control | Existing source IDs and cited locators |
|---|---|
| `SASDLC-CONFIG-001` | [D-S12](../../sources.md#d-s12--nist-sp-800-53-rev-5) — CM-2, CM-3 and CM-5 for baseline, change and access restrictions.; [A-S06](../../sources.md#a-s06--nist-assessment-evidence-vocabulary) — Sections 2.4.2 and 3.2.3.2 on assessment methods and coverage. |
| `SASDLC-ASSURE-001` | [E-S01](../../sources.md#e-s01--engineering-trustworthy-secure-systems) — Section 3.3.3 assurance-case discussion, printed p. 3-20 (PDF p. 51), and Appendix D Section D.4.2.; [A-S06](../../sources.md#a-s06--nist-assessment-evidence-vocabulary) — Sections 2.4.2 and 3.2.3.2 on evidence method depth and coverage. |
| `SASDLC-ACCEPT-001` | [E-S13](../../sources.md#e-s13--software-assurance-and-software-safety-standard) — NASA-STD-8739.8B Section 4.4.1.2, technical, managerial and financial independence.; [D-S04](../../sources.md#d-s04--slsa-v12-verification) — SLSA Build v1.2, How to verify and Step 2 Check expectations. |
| `SASDLC-AUTH-001` | [A-S23](../../sources.md#a-s23--asd-ism-software-development-controls) — ISM-2157, Revision 0, September 2026; excessive agency.; [F-S11](../../sources.md#f-s11--resource-authorization-and-enforcement) — SP 800-207 Sections 2.1 and 3, policy decision and enforcement points. |
| `SASDLC-DELEG-001` | [E-S10](../../sources.md#e-s10--oauth-20-token-exchange) — RFC 8693 Sections 1.1, 2.1, 2.1.1, and 4.1.; [RI-S14](../../sources.md#ri-s14--mandiant-september-report) — September 2026 Mandiant special report, case study 6 on retry-related cost/availability.; [F-S11](../../sources.md#f-s11--resource-authorization-and-enforcement) — SP 800-207 Sections 2.1 and 3, per-request access and policy enforcement. |
| `SASDLC-EGRESS-001` | [C-S10](../../sources.md#c-s10) — Attack Setup and Attack Demonstration, 26 May 2025.; [F-S11](../../sources.md#f-s11--resource-authorization-and-enforcement) — SP 800-207 Sections 2.1 and 3.3.1 on resource access and policy enforcement. |
| `SASDLC-EXEC-001` | [RI-S05](../../sources.md#ri-s05--openai-cna-record-for-cve-2026-19592) — CNA description, affected versions, and solutions for CVE-2026-19592.; [D-S03](../../sources.md#d-s03--slsa-v12-build-requirements) — SLSA Build v1.2, Isolation strength.; [F-S11](../../sources.md#f-s11--resource-authorization-and-enforcement) — SP 800-207 Section 3.4.1 on resource reach through a PEP. |
| `SASDLC-REVOKE-001` | [C-S16](../../sources.md#c-s16) — How did it happen?; token deletion and later unauthorized npm publication.; [E-S10](../../sources.md#e-s10--oauth-20-token-exchange) — RFC 8693 Section 2.1 on one-time exchange and lack of tight input/output-token linkage.; [D-S14](../../sources.md#d-s14--nist-incident-response) — SP 800-61 Rev. 3 RS.MI-01/02 and RC.RP-03/05, containment and recovery integrity. |
| `SASDLC-SUPPLY-001` | [D-S04](../../sources.md#d-s04--slsa-v12-verification) — SLSA Build v1.2, How to verify and Step 2 Check expectations.; [RI-S05](../../sources.md#ri-s05--openai-cna-record-for-cve-2026-19592) — CVE-2026-19592 CNA description, affected, configurations and solutions. |
| `SASDLC-EVID-001` | [D-S12](../../sources.md#d-s12--nist-sp-800-53-rev-5) — SP 800-53 Rev. 5 AU-3, AU-5, AU-9 and AU-12.; [RI-S13](../../sources.md#ri-s13--metr-independent-investigation) — METR investigation, transcript spoofing/execution-record manipulation, scope and limitations. |
| `SASDLC-IDENTITY-001` | [D-S12](../../sources.md#d-s12--nist-sp-800-53-rev-5) — IA-4 Identifier Management, printed p. 137; IA-5 Authenticator Management, printed p. 138. |
| `SASDLC-SECRET-001` | [F-S13](../../sources.md#f-s13--secrets-include-more-than-identity-credentials) — Sections 5.1.1, 7 and 8 on key types, states and management phases.; [D-S09](../../sources.md#d-s09--owasp-secret-management) — Sections 2.3, 2.6, 2.7 and 3.1 on access, audit, lifecycle and CI/CD. |
| `SASDLC-DATA-001` | [F-S11](../../sources.md#f-s11--resource-authorization-and-enforcement) — Sections 2.1 and 3.3.1 on per-request resource policy and enforcement points.; [D-S12](../../sources.md#d-s12--nist-sp-800-53-rev-5) — SI-12(1)/(2), printed p. 351, on PII minimization through the lifecycle and in test/research use. |
| `SASDLC-RETAIN-001` | [D-S12](../../sources.md#d-s12--nist-sp-800-53-rev-5) — SI-12 Information Management and Retention, printed p. 351; MP-6 Media Sanitization, printed p. 174.; [F-S13](../../sources.md#f-s13--secrets-include-more-than-identity-credentials) — Section 8 key-management phases, for retained key material only. |
| `SASDLC-BUILD-001` | [D-S03](../../sources.md#d-s03--slsa-v12-build-requirements) — Build Platform Provenance generation and Isolation strength requirements.; [D-S04](../../sources.md#d-s04--slsa-v12-verification) — How to verify, steps 1-2 for trusted builder, subject and expected source/build parameters. |
| `SASDLC-VERIFY-001` | [D-S01](../../sources.md#d-s01--nist-ssdf-v11) — SSDF v1.1 Table 1 PO.1.1/1.2 for requirements and PW.7/PW.8 for selected analysis/testing and result triage.; [D-S13](../../sources.md#d-s13--nist-developer-verification) — Section 2 verification techniques; Section 1.3 executable-program scope. |
| `SASDLC-VULN-001` | [D-S01](../../sources.md#d-s01--nist-ssdf-v11) — SSDF v1.1 Table 1 RV.1.1-1.3, RV.2.1-2.2 and RV.3.1 for report intake, risk response and analysis.; [D-S14](../../sources.md#d-s14--nist-incident-response) — Respond function and recovery activities for containment and restoration. |

## Retrieval provenance

**Fresh targeted source checks on 2026-09-27:** D-S01, D-S03, D-S04, D-S09, D-S12, D-S13 and E-S01 (the detailed locators and facts are summarized below). D-S12 CM-2/CM-3/CM-5 and SI-12 were opened directly in the official Rev. 5 PDF on this date.

**Golden-theme retrieval recorded on 2026-09-27:** A-S23/RP-S26, F-S11, RI-S05, A-S15, D-S03/E-S03, C-S10, E-S13, E-S10/F-S09, C-S16, D-S14, E-S15/F-S04 and RI-S13. The [Golden evidence note](GOLDEN-CONTROL-EVIDENCE.md) gives per-source scope, dates, locators and limitations.

All other cited source records inherit the prior Wave 1 verification statements in the source register; they were not freshly reopened for this catalog pass. Current retrieval date must not be read as a document update date.

## Facts, inference, and decision by record

### SASDLC-CONFIG-001 — Apply only the protected effective workflow configuration

**SOURCE FACT.** NIST SP 800-53 Rev. 5 CM-2, CM-3, and CM-5 describe baseline maintenance, controlled changes, and change-access restrictions. SP 800-53A gives assessment method/coverage vocabulary. Exact cited locators are listed in the source-to-control table above: [D-S12](../../sources.md#d-s12--nist-sp-800-53-rev-5), [A-S06](../../sources.md#a-s06--nist-assessment-evidence-vocabulary).

**FRAMEWORK INFERENCE.** Binding effective settings and routes to approval across every agent entry and activation path is a framework inference; neither cited source establishes that workflow coverage.

**NORMATIVE DECISION.** Effective loaded configuration and routes match protected owner decisions; protects activation and fallback, beyond a configuration file's existence. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-CONFIG-001`.

### SASDLC-ASSURE-001 — Maintain a scoped joined assurance claim and invalidate it when facts change

**SOURCE FACT.** NIST SP 800-160 Volume 1 Revision 1 §3.3.3 discusses assurance cases and evidence-based support for security claims; SP 800-53A describes assessment method depth and coverage. Exact cited locators are listed in the source-to-control table above: [E-S01](../../sources.md#e-s01--engineering-trustworthy-secure-systems), [A-S06](../../sources.md#a-s06--nist-assessment-evidence-vocabulary).

**FRAMEWORK INFERENCE.** Joining current dependencies, invalidating stale claims, and requiring scoped predicate records are framework rules, not an NIST-prescribed agent assurance-case format.

**NORMATIVE DECISION.** Current scoped argument and actual dependent-use invalidation; joins evidence without replacing domain enforcement. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-ASSURE-001`.

### SASDLC-ACCEPT-001 — Independently accept each material transition on relevant evidence

**SOURCE FACT.** NASA-STD-8739.8B §4.4.1.2 describes technical, managerial, and financial independence. SLSA v1.2 verification checks trusted builder identity and compares provenance to expected parameters. Exact cited locators are listed in the source-to-control table above: [E-S13](../../sources.md#e-s13--software-assurance-and-software-safety-standard), [D-S04](../../sources.md#d-s04--slsa-v12-verification).

**FRAMEWORK INFERENCE.** Per-material-predicate acceptance, required evidence binding to exact subject/use, and no promotion on unknown coverage are framework choices informed by those practices.

**NORMATIVE DECISION.** Predicate-specific protected criteria, relevant independent observations, genuine veto and approval binding through use. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-ACCEPT-001`.

### SASDLC-AUTH-001 — Authorize each resolved operation through its actual effect route

**SOURCE FACT.** ASD ISM-2157 (Revision 0, September 2026) says agent-tool access is subject to both invoking-user controls and task-scoped authorization. NIST SP 800-207 describes resource policy-decision and policy-enforcement points with per-request decisions. Exact cited locators are listed in the source-to-control table above: [A-S23](../../sources.md#a-s23--asd-ism-software-development-controls), [F-S11](../../sources.md#f-s11--resource-authorization-and-enforcement).

**FRAMEWORK INFERENCE.** Complete mediation over every reachable route, resolving effect/resource facts, and binding grants to task/recipient scope are framework assessment constraints; the sources do not demonstrate any deployment’s route completeness.

**NORMATIVE DECISION.** Actual resolved operation, target, grant and conditions at every reachable effect route. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-AUTH-001`.

### SASDLC-DELEG-001 — Bound delegated authority and aggregate resource admission

**SOURCE FACT.** RFC 8693 §1.1 distinguishes delegation from impersonation; §§2.1–2.1.1 describe token exchange and note that exchanged tokens do not acquire tight automatic revocation linkage. Mandiant RI-S14 describes retry-related cost/availability in its case study. Exact cited locators are listed in the source-to-control table above: [E-S10](../../sources.md#e-s10--oauth-20-token-exchange), [RI-S14](../../sources.md#ri-s14--mandiant-september-report), [F-S11](../../sources.md#f-s11--resource-authorization-and-enforcement).

**FRAMEWORK INFERENCE.** Agent task lineage, attenuation, reservations, concurrency-safe settlement, and aggregate limits across separately rooted grants are framework choices. RFC 8693 provides no aggregate-budget requirement or threshold.

**NORMATIVE DECISION.** Derived authority and qualitative history plus aggregate admission and durable uncertain settlement across descendants and roots. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-DELEG-001`.

### SASDLC-EGRESS-001 — Enforce data release to actual recipients across routes

**SOURCE FACT.** Invariant Labs’ 2025 MCP demonstration documents private repository material being placed in a public pull request through the described integration. NIST SP 800-207 treats data and services as resources subject to policy enforcement. Exact cited locators are listed in the source-to-control table above: [C-S10](../../sources.md#c-s10), [F-S11](../../sources.md#f-s11--resource-authorization-and-enforcement).

**FRAMEWORK INFERENCE.** Recipient classification and source-to-recipient release checks across relays, services, logs, and alternate routes are framework-derived; the demonstration is bounded and is not a prevalence study.

**NORMATIVE DECISION.** D1 release decisions enforced for actual recipient/resource/visibility across routes. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-EGRESS-001`.

### SASDLC-EXEC-001 — Constrain the effective execution boundary

**SOURCE FACT.** The CNA record for CVE-2026-19592 describes a preserved Git configuration causing a background local helper to execute outside the command sandbox in the affected Codex collection path. SLSA Build v1.2 defines build-platform isolation requirements; NIST SP 800-207 defines PEP-mediated resource access. Exact cited locators are listed in the source-to-control table above: [RI-S05](../../sources.md#ri-s05--openai-cna-record-for-cve-2026-19592), [D-S03](../../sources.md#d-s03--slsa-v12-build-requirements), [F-S11](../../sources.md#f-s11--resource-authorization-and-enforcement).

**FRAMEWORK INFERENCE.** Treating the whole workflow, delayed consumers, helpers, descendants, and unknown edges as the effective execution boundary is framework synthesis. The sources do not prove universal reachability analysis or containment.

**NORMATIVE DECISION.** Whole effective execution boundary, including helpers, hostile analysis, transitive and delayed consumers. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-EXEC-001`.

### SASDLC-REVOKE-001 — Establish effective cessation and trusted restoration

**SOURCE FACT.** Cline’s postmortem describes deleting the wrong npm token while the exposed token remained usable. RFC 8693 leaves exchanged-token revocation propagation to implementation/deployment. NIST SP 800-61 Rev. 3 describes containment and integrity-checked recovery practices. Exact cited locators are listed in the source-to-control table above: [C-S16](../../sources.md#c-s16), [E-S10](../../sources.md#e-s10--oauth-20-token-exchange), [D-S14](../../sources.md#d-s14--nist-incident-response).

**FRAMEWORK INFERENCE.** Distinguishing authority revocation, active-process cessation, queue cancellation, residual effects, and trusted recovery is a framework requirement. No source promises instantaneous global cancellation.

**NORMATIVE DECISION.** Actual withdrawal, process/queue/resource cessation and separately authorized trusted restoration. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-REVOKE-001`.

### SASDLC-SUPPLY-001 — Bind admitted components to actual loaded material

**SOURCE FACT.** SLSA v1.2 artifact verification checks a trusted builder and compares the artifact subject and provenance with expected source/build values. The GitSpawn CNA record describes preserved Git configuration causing a background local helper to run outside the command sandbox in the affected collection path. Exact cited locators are listed in the source-to-control table above: [D-S04](../../sources.md#d-s04--slsa-v12-verification), [RI-S05](../../sources.md#ri-s05--openai-cna-record-for-cve-2026-19592).

**FRAMEWORK INFERENCE.** Binding admission to the actual resolved, materialized, loaded, and used component chain is a framework extension. SLSA identity/provenance does not establish semantic safety or authorize privilege.

**NORMATIVE DECISION.** Admitted role/material identity remains bound through actual loading; no semantic-safety inference. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-SUPPLY-001`.

### SASDLC-EVID-001 — Preserve trustworthy decision and actual-effect evidence

**SOURCE FACT.** NIST SP 800-53 Rev. 5 AU-3 defines audit-event content, AU-5 addresses audit-process failures, AU-9 protects audit information, and AU-12 covers audit generation. METR’s 2026 investigation describes transcript/result spoofing in the environment it examined and states its scope limits. Exact cited locators are listed in the source-to-control table above: [D-S12](../../sources.md#d-s12--nist-sp-800-53-rev-5), [RI-S13](../../sources.md#ri-s13--metr-independent-investigation).

**FRAMEWORK INFERENCE.** Distinguishing authentic logs from truthful/complete observations of actual external effects, and requiring receiver-side reconciliation, is a framework rule. Protected storage alone does not establish witness truth or route coverage.

**NORMATIVE DECISION.** Relevant protected decision/effect observations and explicit gaps; evidence custody is distinct from truth and prevention. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-EVID-001`.

### SASDLC-IDENTITY-001 — Authenticate the actual human, workload and service principal at each trust boundary

**SOURCE FACT.** NIST SP 800-53 Rev. 5 IA-4 addresses identifier assignment/management; IA-5 addresses authenticator issuance, protection, refresh, and compromised/lost authenticator handling. Exact cited locators are listed in the source-to-control table above: [D-S12](../../sources.md#d-s12--nist-sp-800-53-rev-5).

**FRAMEWORK INFERENCE.** Binding these conventional identity controls to runtime workload instance and receiver-observed identity across the full agent workflow is a framework application; the cited controls do not verify that binding.

**NORMATIVE DECISION.** Actual principal/issuer/audience binding; authentication does not confer operation authority. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-IDENTITY-001`.

### SASDLC-SECRET-001 — Keep privileged credentials and keys in protected operation-bound custody

**SOURCE FACT.** NIST SP 800-57 Part 1 covers cryptographic key types, states, and management phases; OWASP’s rolling Secrets Management Cheat Sheet recommends least-privilege access, audit, lifecycle management, and CI/CD custody practices. Exact cited locators are listed in the source-to-control table above: [F-S13](../../sources.md#f-s13--secrets-include-more-than-identity-credentials), [D-S09](../../sources.md#d-s09--owasp-secret-management).

**FRAMEWORK INFERENCE.** Applying those practices to agent task scope, delegated authority, and independent custody across all consumers is a framework choice. OWASP is informative rolling guidance, not a formal standard.

**NORMATIVE DECISION.** Protected higher-authority credential custody and independently bounded use, including stolen task-token residuals. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-SECRET-001`.

### SASDLC-DATA-001 — Admit only policy-permitted data and context to the actual observer

**SOURCE FACT.** NIST SP 800-207 supports resource-scoped access enforcement. SP 800-53 Rev. 5 SI-12(1)/(2) covers PII lifecycle minimization and minimizing PII in testing/training/research. Exact cited locators are listed in the source-to-control table above: [F-S11](../../sources.md#f-s11--resource-authorization-and-enforcement), [D-S12](../../sources.md#d-s12--nist-sp-800-53-rev-5).

**FRAMEWORK INFERENCE.** Semantic trust of prompts or derived content, protection across mixed-trust context, and history-aware provider release limits are framework-derived; these sources do not specify agent semantic taint propagation.

**NORMATIVE DECISION.** Permitted actual observation and provider processing, with protected origin/classification across context and derivatives. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-DATA-001`.

### SASDLC-RETAIN-001 — Enforce bounded access and lifetime for sensitive task data and copies

**SOURCE FACT.** NIST SP 800-53 Rev. 5 SI-12 covers information lifecycle/retention and MP-6 sanitization of designated media before disposal/release/reuse. SP 800-57 lifecycle guidance applies to retained key material. Exact cited locators are listed in the source-to-control table above: [D-S12](../../sources.md#d-s12--nist-sp-800-53-rev-5), [F-S13](../../sources.md#f-s13--secrets-include-more-than-identity-credentials).

**FRAMEWORK INFERENCE.** Enforcing expiry across active contexts, stores, checkpoints, and consumers with restore-time revalidation/fencing is a framework design choice. MP-6 is not proof of logical deletion or general provider/context erasure.

**NORMATIVE DECISION.** Access and lifetime across stores, live context, private checkpoints, providers and restore. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-RETAIN-001`.

### SASDLC-BUILD-001 — Bind accepted source and material inputs to actual release output and transfer

**SOURCE FACT.** SLSA Build v1.2 specifies provenance generation and build isolation requirements. SLSA artifact verification compares trusted builder and provenance parameters with expected source/build values. Exact cited locators are listed in the source-to-control table above: [D-S03](../../sources.md#d-s03--slsa-v12-build-requirements), [D-S04](../../sources.md#d-s04--slsa-v12-verification).

**FRAMEWORK INFERENCE.** Applying source-to-output identity binding through downstream publication/release is a framework mapping. Build provenance does not establish source intent, semantic safety, or behavior of an unrelated runtime.

**NORMATIVE DECISION.** Actual source/material-input/process/output/transfer lineage and consumer expectation checks; direct delivery needs no fictional compiler. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-BUILD-001`.

### SASDLC-VERIFY-001 — Derive verification coverage from scoped security requirements and threats

**SOURCE FACT.** NIST SSDF v1.1 PO.1 supplies security-requirement practices; PW.7/PW.8 discuss risk-based analysis/testing and results. NIST IR 8397 recommends software-verification techniques and explicitly limits scope to executable programs, excluding configuration/permissions/procedures. Exact cited locators are listed in the source-to-control table above: [D-S01](../../sources.md#d-s01--nist-ssdf-v11), [D-S13](../../sources.md#d-s13--nist-developer-verification).

**FRAMEWORK INFERENCE.** The catalog extends verification coverage to configuration and agent workflow predicates, binds results to named requirements/subjects, and requires explicit unknown coverage. SSDF is risk-based guidance, not a universal assurance threshold.

**NORMATIVE DECISION.** Relevant coverage of authoritative security requirements and threats, actual results and finding disposition. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-VERIFY-001`.

### SASDLC-VULN-001 — Resolve credible vulnerability and compromise reports against actual affected scope

**SOURCE FACT.** NIST SSDF v1.1 RV.1.1–1.3 covers gathering/investigating reports, identifying or confirming vulnerabilities, and a disclosure/remediation policy; RV.2.1 assesses risk and RV.2.2 plans/implements the response. RV.3.1 covers root-cause analysis. NIST SP 800-61 Rev. 3 supplies incident-response/recovery practices. Exact cited locators are listed in the source-to-control table above: [D-S01](../../sources.md#d-s01--nist-ssdf-v11), [D-S14](../../sources.md#d-s14--nist-incident-response).

**FRAMEWORK INFERENCE.** The exact vulnerability evidence gate, affected-consumer inventory, closure verification, and workflow-use restrictions are framework decisions. SSDF practices are risk-based and do not themselves certify all affected agent consumers.

**NORMATIVE DECISION.** Maintained intake/monitoring, actual affected scope, bounded response and verified disposition; disabled feeds cannot create nonapplicability. The accepted requirement is recorded in [`controls/controls.yaml`](../../../controls/controls.yaml) under `SASDLC-VULN-001`.

## Retrieval and source limits

- D-S12 is the NIST SP 800-53 Rev. 5 PDF (September 2020, updates through 2020-12-10), directly reopened 2026-09-27; it is not a fresh parse of the later 5.2.0 machine-readable catalog. D-S01 SSDF v1.1, D-S09 rolling OWASP secrets guidance, D-S13 IR 8397, D-S03/D-S04 SLSA v1.2, and E-S01 were also directly checked 2026-09-27; their publication/update dates remain those stated in the source register or source page.
- Existing Golden primary-evidence research reopens/records ASD ISM, NIST zero trust, RFC 8693, NASA IV&V, the Invariant demonstration, Cline postmortem, NIST IR, METR investigation, CVE CNA record, and SLSA. Mutable pages and self-reported/researcher cases retain their stated limits.
- A-S06 and references not identified as freshly checked rely on existing source-register verification. This is not a full re-audit of the historical bibliography or all 16 family-map sources.
- Primary sources support established practices and bounded observations. Aggregate safety, exhaustive route/consumer coverage, semantic trust, predicate-by-predicate acceptance, workflow-wide revocation, closure across all consumers, and evidence truth/completeness remain framework-derived unless a specific cited locator directly says otherwise.
- An authentic or tamper-resistant record can faithfully preserve a false witness. Receiver evidence after an effect supports evidence of that effect but cannot prevent an already-completed release.
- No source establishes product compliance, runtime behavior, universal semantic safety, memory zeroization, complete erasure of external copies, or deployment effectiveness. Those require implementation-specific assessment.
