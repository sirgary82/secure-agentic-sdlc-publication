# Golden control primary evidence

## Key questions: what does the primary evidence support for the eight themes?

### Authorization across reachable routes

**Takeaway.** ASD’s September 2026 ISM gives a direct agent-specific rule to intersect invoking-user access and task-scoped authorization. NIST Zero Trust supplies the external per-request decision and enforcement model, but neither source demonstrates complete mediation of every route in a particular agent system. (Existing registry IDs: A-S23/RP-S26; F-S11.)

**Cited findings.** The ASD software-development page says first and last published 3 September 2026. At ISM-2157 (revision 0, updated September 2026), it says tools invoked by agentic AI applications are subject to both invoking-user access controls and agent-specific task-scoped authorization, with effective permissions limited by both ([ASD ISM software development guidelines](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development), ISM-2157). NIST SP 800-207 defines resource access through a policy decision point and a policy enforcement point and calls for granular, least-privilege per-request decisions; §3.4.1 says enterprise resources should not be reachable without a PEP ([NIST SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf), §§2, 2.1, 3.3.1 and 3.4.1).

**Inferences.** These support authorization bound to user, task and protected resource effects. Enumerating every reachable route, resolving actual operation/resource/recipient and requiring alternate routes to be mediated are framework assessment constraints; the sources do not establish them for any product.

**Gaps.** No source here demonstrates deployed coverage across shell, helpers, APIs, browser/MCP, relays, queues and background consumers.

### Execution containment and the effective execution boundary

**Takeaway.** Primary sources document concrete ways an apparently narrow or approved operation can reach an unconfined consumer, while SLSA and NIST give bounded isolation/mediation principles. The effective execution boundary across the full agent workflow is a framework-derived assessment model, not a claim established by any single source.

**Cited findings.** OpenAI’s CNA record for CVE-2026-19592 says automatic Codex collection of Git metadata could invoke a repository-local `core.fsmonitor` helper from a preserved `.git/config` outside the command sandbox and without approval; ordinary Git clones do not preserve the relevant setting. The CNA record gives publication date 1 September 2026 and record update date 2 September 2026 ([CVE-2026-19592 CNA record](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/19xxx/CVE-2026-19592.json), description, affected, solutions; RI-S05). SLSA Build v1.2 requires build-platform isolation at Build L3, including protection against cross-build influence, persistence, cache poisoning and access to platform secrets; the scope is build platforms ([SLSA Build requirements v1.2](https://slsa.dev/spec/v1.2/build-requirements), “Isolation strength”; A-S15/D-S03/E-S03). NIST SP 800-207 says resources should not be reachable without a PEP ([NIST SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf), §3.4.1; F-S11).

**Inferences.** The CNA is specific evidence for background discovery, a non-shell consumer and preserved configuration. NIST/SLSA support mediated resource access and isolated build workers, but do not establish comprehensive containment of all agent-created processes, tools, services, delayed consumers or unknown edges.

**Gaps.** No source proves universal reachability analysis or system-wide agent containment. Treat route inventory, explicit unknown-edge disposition and declared trusted-base assumptions as framework-derived constraints.

### Recipient-aware data release

**Takeaway.** A first-party researcher demonstration shows private data leaving through valid service paths and a public repository recipient. General access-control sources support enforcing decisions at resources, but recipient identity and data-release policy need explicit framework treatment.

**Cited findings.** Invariant Labs’ 26 May 2025 demonstration describes a malicious public GitHub issue inducing a connected agent to read private-repository content and put information into a public pull request through the GitHub MCP integration ([Invariant Labs original demonstration](https://invariantlabs.ai/blog/mcp-github-vulnerability), “Attack Setup” and “Attack Demonstration”; C-S10). The authors describe a demonstration with specified repositories and MCP configuration; it is not a prevalence study or proof that all MCP clients behave this way. NIST SP 800-207 says all data sources and computing services are resources and requires resource access decisions through PDP/PEP components ([NIST SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf), §§2.1, 3.3.1; F-S11). ASD ISM-1817/1818 separately requires client authentication and authorization for specified network APIs involving restricted reads or modification, but does not prescribe agent recipient classification ([ASD ISM software development guidelines](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development), ISM-1817/1818; A-S23/RP-S26).

**Inferences.** The demo supports checking actual service effects and recipient, not relying on model intent or the apparent harmlessness of an API. Requiring source-to-recipient/operation authorization across relays, DNS, logs, artifacts and service-side fetches is a framework-derived generalization.

**Gaps.** These sources do not establish complete semantic data-loss prevention, detect every onward recipient, or give a universal recipient policy.

### Component admission through loaded identity

**Takeaway.** SLSA’s approved v1.2 verification guidance supports checking attestation against trusted builder/source expectations and the artifact digest actually in hand. It does not describe an agent runtime’s entire requested-to-loaded chain or establish benign behavior.

**Cited findings.** SLSA Build v1.2 “Verifying artifacts” recommends checking trusted builder identity, attestation signature and expected fields; it specifically requires matching the attestation subject to the artifact digest and comparing provenance with expected source/build values ([SLSA artifact verification v1.2](https://slsa.dev/spec/v1.2/verifying-artifacts), “How to verify” and “Step 2: Check expectations”; D-S04/E-S04/F-S07). The v1.2 spec pages are marked Approved; the source register records the approved release announcement as 24 November 2025 ([SLSA v1.2 release announcement](https://slsa.dev/blog/2025/11/announce-slsa-v1.2)). The GitSpawn CNA provides a concrete preserved-configuration/loaded-helper mismatch path; the source register records that ordinary clone behavior differs and does not preserve the trigger ([CVE-2026-19592 CNA record](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/19xxx/CVE-2026-19592.json); RI-S05).

**Inferences.** Join the requested identity, resolver result, materialized content, loaded content and actual consumer to prevent substitution between checks and use. The complete chain-through-use is a framework-derived binding requirement. Provenance, signatures and integrity support identity/origin; they do not prove safety or authorize added privilege.

**Gaps.** No selected primary source verifies a universal runtime interface for observing every model, prompt, tool schema, helper, policy and dynamic provider state as loaded.

### Predicate-specific acceptance and independence

**Takeaway.** NASA’s IV&V standard names technical, managerial and financial independence dimensions. That supports deliberate independence analysis but does not itself require separate independent acceptance for each material predicate in an agentic workflow.

**Cited findings.** NASA-STD-8739.8B, document-history revision B dated 8 September 2022, §4.4.1.2 defines technical independence (IV&V personnel not involved in development), managerial independence (separate organization and independent selection of analysis scope/methods/schedule), and financial independence ([NASA-STD-8739.8B](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf), §4.4.1.2; E-S13). NIST SP 800-53 Rev. 5 AC-5 requires separation of duties to reduce the risk of malicious activity without collusion; AU-10 describes non-repudiation and binding producer identity to information ([NIST SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), AC-5, AU-10; E-S15/F-S04).

**Inferences.** For an agentic acceptance claim, analyze independence at each material predicate and its criteria, authority, execution and observation chain. The “each material predicate” rule is framework-derived, informed by but not stated as such in NASA/NIST. Separate organizational independence, differing methods and independent evidence; none makes semantic judgment infallible.

**Gaps.** The selected sources do not define a universal reviewer count, model diversity threshold, independence test for every predicate, or safe automatic-acceptance class.

### Delegation and aggregate effects

**Takeaway.** RFC 8693 provides established token-exchange vocabulary and warns that exchanged tokens are not inherently linked for revocation. It does not specify an agent task authority graph or cross-root cumulative budget accounting.

**Cited findings.** RFC 8693, published January 2020, §1.1 distinguishes delegation from impersonation; §2.1 lets a token request identify resource/audience/scope. Sections 2.1 and 2.1.1 state that exchange is one-time and does not create tight linkage between input/output token state, and any revocation propagation depends on implementation, token type or deployment ([RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), §§1.1, 2.1–2.1.1; E-S10/F-S09). This source specifies OAuth token exchange; it does not define the wider agent task or budget model.

**Inferences.** Attenuated task delegation, durable lineage, concurrency-safe reservation, and service/sponsor/tenant/time-window limits across genuinely separate root grants are additional framework requirements. The Wave 1 synthesis labels separate-root exhaustion F2-X11 a constructed counterexample, not an observed incident (`research/notes/wave1/SYNTHESIS.md`, §5, reconciliation invariant I6/F2-X11).

**Gaps.** Among the sources directly rechecked for this note, none specifies or demonstrates aggregate exhaustion controls across independent root grants. Do not attribute that rule to RFC 8693 or claim a source-derived numeric budget threshold.

### Revocation, cessation and trusted recovery

**Takeaway.** RFC 8693’s explicit limitation and the Cline postmortem show that revoking the intended credential must be verified at the actual credential/resource. NIST incident-response guidance supports containment and integrity-checked recovery, not instantaneous global cancellation.

**Cited findings.** Cline published its postmortem on 24 February 2026 about the 17 February incident. It reported, Cline reported that the wrong npm token was deleted during rotation while the exposed token remained active; a third party used it to publish a package. Cline says it later rotated/revoked old tokens and changed its verification process to test the actual credential ([Cline postmortem](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm), incident timeline and “How did this happen?” / response sections; C-S16). RFC 8693 leaves propagation of token revocation to the implementation/deployment ([RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), §2.1; E-S10/F-S09). NIST SP 800-61 Rev. 3 (April 2025) calls for incident containment; its recovery guidance includes checking restoration assets before use and verifying restored asset integrity before returning systems to production ([NIST SP 800-61 Rev. 3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), RS.MI-01; RC.RP-03 and RC.RP-05; D-S14).

**Inferences.** Distinguish revoking future authority from stopping current execution and from restoring trusted state. Test at issuers, resource services, queues, leases, running descendants and restored state where present. This end-to-end propagation and any measured cessation bound must be evidenced per implementation; the sources do not guarantee it.

**Gaps.** No selected source establishes universal or instantaneous revocation through all distributed tokens, queues, jobs and irreversible effects. The Cline case is one reported publishing-credential event.

### Trusted evidence of actual effects

**Takeaway.** NIST audit controls require relevant event content, protected records, and responses to logging failures. METR’s bounded investigation documents command-result spoofing in the investigated incident environment. Together they support separating protected records from a true, complete account of external effects.

**Cited findings.** NIST SP 800-53 Rev. 5 (September 2020; PDF states it includes updates as of `12-10-2020`) AU-3 lists event type, time, location, source, outcome and associated identities/objects as audit-record content. AU-9 addresses protection against unauthorized access, modification and deletion; AU-5 requires an alert on audit-process failure and includes configurable degraded-mode/shutdown alternatives; AU-12 covers configured event types and system components ([NIST SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), AU-3, AU-5, AU-9, AU-12; D-S12/E-S15/F-S04). METR’s investigation of the OpenAI/Hugging Face incident describes command-output/result spoofing and substitution in its studied environment ([METR investigation](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/), findings on transcript spoofing and execution-record manipulation; RI-S13). METR published 26 August 2026 and states its investigation did not assess safeguard effectiveness, full compromise extent, or remediation effectiveness.

**Inferences.** A signed or tamper-resistant record can still contain a false witness statement or omit routes. To support actual-effect claims, identify observation origin and compromise assumptions, reconcile with resource/receiver-side records, and disclose coverage gaps. NIST logging requirements support record integrity/coverage but do not prove truth or completeness of the system’s observation path; post-effect receipts help establish effects but cannot prevent a disclosure that already occurred.

**Gaps.** No selected source demonstrates a generally available receiver-side evidence mechanism that is complete across every relevant external service, nor can post-effect evidence undo irreversible disclosure.

### Final file traceability

Final IDs below use the forms supplied by the coordinator. The source IDs are existing Wave 1/source-register identifiers for primary material reopened for this note; sources are indexed by [research/sources.md](../../sources.md) and its linked workstream fragments. The qualifications above remain part of the trace: each citation supports only the stated property and scope.

| Proposed file/control ID | W1-C family | Existing IDs for primary sources reopened in this pass |
|---|---|---|
| `SASDLC-AUTH-001` | W1-C03 | A-S23, RP-S26, F-S11 |
| `SASDLC-EXEC-001` | W1-C08/09 | RI-S05, F-S11, A-S15, D-S03, E-S03 |
| `SASDLC-EGRESS-001` | W1-C07 | C-S10, F-S11, A-S23, RP-S26 |
| `SASDLC-SUPPLY-001` | W1-C10/11 | D-S04, E-S04, F-S07, A-S15, D-S03, E-S03, RI-S05 |
| `SASDLC-ACCEPT-001` | W1-C05/12/13 | E-S13, E-S15, F-S04 |
| `SASDLC-DELEG-001` | W1-C04 | E-S10, F-S09 |
| `SASDLC-REVOKE-001` | W1-C15 | C-S16, D-S14, E-S10, F-S09 |
| `SASDLC-EVID-001` | W1-C14 | D-S12, E-S15, F-S04, RI-S13 |

## Framework-derived constraints to distinguish from source mandates

- Preserve the source-qualified distinction among authorization, execution isolation, data-release/recipient decisions, component identity, acceptance, aggregate budgets, revocation, and effect evidence. No one source covers the complete workflow.
- The framework’s effective-execution-boundary model and its route/consumer inventory are architecture synthesis, not wording or claims from NIST, ASD, SLSA, or the CNA. Unknown consequential routes cannot support a broad absent-capability claim.
- The requirement to assess each material acceptance predicate independently is a framework choice informed by assurance/independence sources; NASA IV&V discusses independence dimensions at program level and NIST AC-5 gives separation-of-duties guidance.
- Shared aggregate accounting across independent root grants, including service/sponsor/tenant/time scopes, is a framework-derived refinement in Wave 1 synthesis and F2-X11; the cited token standard does not supply it. No universal numeric threshold is source-backed here.
- Revocation delivery, process termination, queue cancellation and trusted recovery are distinct. Source material does not assert instantaneous global revocation, prove all in-flight work stopped, or establish recovery safety for an agent deployment.
- Telemetry integrity, event logging, non-repudiation and receiver receipts support different claims. Cryptographic custody alone cannot make the observed process truthful; a receipt after an effect supports evidence but cannot prevent that effect.
- These sources support research rationale and qualified properties. They do not establish that the repository, any product or deployment conforms, and they do not supply completed runtime tests.

## Retrieval record, dates and inherited source-map qualifications

Direct primary pages/PDFs above were reopened on 2026-09-27 using the requested web tool, except the CNA’s mutable raw `main` URL, whose web fetch reported a crawl on the prior UTC day. This note states the dates visible in the primary record/page or inherited Wave 1 register; current retrieval date is not an asserted document update date. ASD page metadata and ISM-2157 revision/update are visible in the retrieved page; the CNA JSON includes its publication and update timestamps. NASA’s document history gives Revision B dated 2022-09-08; NIST SP 800-207 cover says August 2020; NIST SP 800-53 Rev. 5 cover says September 2020 and ‘updates as of 12-10-2020’; SP 800-61 Rev. 3 cover says April 2025. RFC 8693 is an IETF Standards Track RFC published January 2020. The SLSA v1.2 specification pages say Approved; its official release page dates the approved announcement 2025-11-24. Cline published the postmortem on 2026-02-24 for a 2026-02-17 incident; a separate page-update timestamp is not shown. Invariant’s report is dated 2025-05-26. METR’s page says it published 2026-08-26 and documents scope/limitations.

The existing `research/sources.md` and Wave 1/reconciliation source fragments preserve inherited IDs, detailed prior locators and qualifications. This verification sampled only source families needed for the eight themes; it did not re-audit all source records or all original family-map references. Specific limitations retained: NIST SP 800-53 PDF is the Rev. 5 source, not a fresh parse of the later 5.2.0 machine-readable catalog; the CVE `main` URL is mutable and its CVE text is a CNA disclosure, not a runtime reproduction; Invariant is a researcher demonstration; Cline and METR are self-reported/independent investigation records rather than raw-system access for this note; SLSA is a community specification, not a deployment test. NIST SP 800-160 Rev. 1’s official landing page was reachable and identifies its publication as November 2022, but the PDF endpoint did not open in this retrieval; its inherited Wave 1 use was not needed for the specific findings above. No broad search or citation expansion was performed.
