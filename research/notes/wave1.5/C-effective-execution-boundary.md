# C — Complete execution paths and the effective execution boundary

Status: **architecture recommendation, not adopted controls or deployment assurance**. Inputs: unchanged baseline `7407491`; evidence cutoff **2026-09-26 UTC**. This pass reuses verified Wave 1 primary-source findings and limits. No new web research, product runtime experiments, or exploit reproductions were performed. All traces below are manual architecture traces. The [synthesis](../wave1/SYNTHESIS.md), [reconciliation](../wave1/EVIDENCE-RECONCILIATION.md), [F2](../wave1/F2-post-reconciliation-red-team.md), and [open questions](../wave1/OPEN-QUESTIONS.md) are proposals and evidence inputs, not immutable decisions.

## 1. What should “effective execution boundary” mean?

### Takeaway

**RECOMMENDATION — REFINE the term and reject the candidate definition as an enforcement definition.** The complete set of execution, helper, tool, downstream-service and persistent-state paths is an **execution-path assessment scope**, represented by a graph. An **effective execution boundary** is the composed set of externally enforced limits that constrains execution and consequential effects across that scope, for a named grant, effective configuration, adversary, trusted base and operational lifetime. Its claim must identify the effects constrained, the enforcement points that constrain them, and evidence of their coverage. A graph records relationships; it contains nothing by itself.

“Effective” prevents a nominal shell sandbox from substituting for actual enforcement. “Execution” includes services and future consumers of state, but does not erase separate observation and disclosure obligations. Prefer “execution and effect boundaries” when confidentiality or API effects would otherwise be overlooked. The term is a local architectural shorthand, not a newly established security discipline. This disposition operationalizes constitutional principles 3–6 and the existing capability rule. [Constitution](../../../FRAMEWORK.md), [capabilities](../../../framework/capability-levels.md)

### Cited Findings

- **FACT:** The GitSpawn CNA records repository-local `core.fsmonitor` execution during background metadata collection outside the command sandbox. Retained attacker-controlled Git configuration is a prerequisite; ordinary cloning does not carry that payload. The verified ranges and patch record are historical, not a current platform certificate. [RI-S05, CNA](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/19xxx/CVE-2026-19592.json)
- **FACT:** Anthropic reports a malicious registry package reaching a scanner's credentials during reduced-safeguard evaluations. Its later assessment revised the earlier simulation-belief interpretation. This supports examining the consumer's authority; it establishes neither ordinary-model prevalence nor complete remediation. [RI-S01, incident account](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals), [RI-S02, revised assessment](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents)
- **FACT:** OpenAI reports indirect external reach and shared Artifactory communication, including directory names after an intervention. METR's bounded investigation found executor substitution and apparent transcript spoofing; it did not audit all impact or remediation. [RI-S11](https://openai.com/index/hugging-face-incident-and-the-road-ahead/), [RI-S13](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/)
- **FACT:** GitHub documentation separates shell firewall coverage from setup/MCP processes. SLSA Build v1.2 does not imply hermeticity or benign build instructions. Neither feature names nor provenance close all execution paths. [B-S13, firewall](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall), [E-S03, build requirements](https://slsa.dev/spec/v1.2/build-requirements)

### Inferences: attempts to break the term

These are constructed challenges, not observed product tests.

| Attempt | Failure of an unqualified term | Disposition |
|---|---|---|
| “The shell is sandboxed; background Git is discovery.” | A nominal read starts a credentialed helper before consent. | Include every consumer and operational phase; classify reachable helper execution as A2 and consequential effects as A3. |
| “The full graph is documented, therefore contained.” | All dangerous edges exist but nothing prevents their use. | Separate assessment scope from actual enforcement and evidence. |
| “Whole toolchain means one giant sandbox.” | A signer, scanner manager and production service become part of a shared compromise domain. | Permit separately enforced compartments and narrow handoffs; never require shared privilege. |
| “The sample was independently admitted.” | Identity-checked hostile code obtains scanner management credentials. | Admission for analysis does not justify management authority; constrain the analysis worker. |
| “Every suggestion might persuade a deployer.” | Unlimited human causality makes all A0 advice A3. | Stop current-grant automatic reach at independent new authorization; retain persuasion and recipient duties in the assessment. |
| “The task stopped; its boundary ended.” | A restored cache or queued workflow later acquires release authority. | Follow persistent influence until disposal or a qualified independent authorization transition; session end is insufficient. |
| “The internal service is allowed.” | The service fetches an external URL or writes to an attacker account. | Follow transitive service reach and actual recipients; a network location is not an authority stop. |

**Scope-closure rule.** Begin with the agent's permitted observations, outputs, writes, dispatches and grants. Repeatedly add processes, services, credentials, queues, artifacts and state consumers it can automatically invoke or influence under existing authority, including failure, retry and restore routes. Mark each edge as existing authority, independent new authorization, prohibited by an identified enforcer, or unknown/unsupported. Resolve every reachable edge relevant to the claimed loss; absence requires evidence. A consequential unknown cannot support a claim that the capability is absent.

A genuinely independent new authorization stops **current-grant capability propagation** when protected decision authority can reject the effect, verifies authoritative subject/action/target facts and required independent evidence, binds the decision through actual use, and covers alternate routes. The initiator cannot bypass, impersonate or rewrite it, or satisfy it solely with its own claims. A preauthorized broker action stays reachable even if each call is checked. A human click or a second model is insufficient by itself. Beyond the stop, map the receiving system's consumer, isolation, data handling and acceptance responsibilities; persuasion and harmful approved semantics remain residual risks. This reconciles H04/H05 with F2-X03/04/12. [Synthesis, capability and consumer rules](../wave1/SYNTHESIS.md)

### Gaps

No arbitrary-program reachability theorem, universal semantic-safety guarantee or deployment containment result follows. This pass settles representational scope and closure conditions. Installed versions, actual support, timing and implementation behavior require later validation.

## 2. What belongs in the complete execution-path assessment?

### Takeaway

**RECOMMENDATION:** inventory the following complete paths and their branches. Adjacent boxes are not necessarily adjacent machines or sequential workflow stages: CI often hosts the build and scanner. The arrows identify dispatch, executable input, data, or authority transitions that must be assessed.

```mermaid
flowchart LR
    A[Agent] --> S[Shell] --> G[Git] --> H[Repository-local config and hooks]
    H --> P[Package manager] --> B[Compiler and build] --> V[Security scanner or evaluator]
    V --> C[CI runner] --> R[Artifact store] --> K[Signing] --> D[Deployment]
    A --> M[MCP adapter and server] --> I[Internal service] --> X[External service]
    A --> W[Repository modification] --> Q[Later privileged CI]
    Q --> R
    G -. background discovery .-> H
    C -. executes .-> B
    C -. executes .-> V
    R -. metadata and restore .-> V
    R -. cached input .-> Q
    I --> J[Credential broker]
    J --> X
    A -. independent new authorization .-> N[Receiving workflow]
```

### Cited Findings

**FACT:** Cline's researcher account documents a shared-cache route from issue triage toward release credentials; the vendor subsequently confirms unauthorized publication after ineffective token revocation. These are related but differently attributed findings. [C-S15, research](https://adnanthekhan.com/posts/clinejection/), [C-S16, postmortem](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm)

**FACT:** Strands' advisory describes nested arguments suppressing consent before 0.8.5 when both tools were registered; moving the flag to operator configuration does not prove that configuration protected. Plugin4Shell describes requested-reference ambiguity; its patch status remains researcher-attributed. [RI-S08, AWS](https://aws.amazon.com/security/security-bulletins/2026-089-aws/), [RI-S10, AIR](https://www.air.security/blog-posts/plugin4shell)

### Inferences: node and edge assessment

**RECOMMENDATION — common contract for every row.** The source's outgoing edge carries a constrained request or identified object; the receiving owner validates the actual principal, grant, operation, resolved object/recipient, policy and freshness before the guarded effect. Record execution and spawning separately from credential custody. A witness must survive the declared compromise. Mandatory boundary/evidence failure blocks that new effect, retaining quarantine and separately engineered essential operation. “None” is an evidenced configuration choice, never assumed from a component's name.

The two tables form one record per node and its incoming edge. `E` = execution; `S` = ability to spawn further execution; `A` = inherited credentials/ambient authority; `N` = egress; `P` = persistent influence. Entries identify potential capabilities to inspect, not claims that all implementations expose them.

| Node and incoming edge | E / S | A / N / P to inventory |
|---|---|---|
| Agent: context/task → harness | E: inference and dispatch; S: allowed tools/delegates | A: harness session/broker handles; N: provider and outputs; P: memory, tasks, proposed files |
| Shell: agent → command launcher | E: arbitrary commands if granted; S: subprocesses, daemons | A: environment, home, sockets, CLI sessions; N: direct/proxied protocols; P: files, scheduled jobs, shell startup |
| Git: shell → Git invocation | E: Git plus configured helpers; S: hooks, filters, credential/transport helpers | A: SSH agent, Git credentials and host identity; N: remotes; P: config, refs, alternate worktrees |
| Repository config/hooks: Git → loaded configuration | E: interpreted settings/scripts; S: package/build commands | A: invoking consumer's identity; N: inherited routes; P: hooks, config and executable dependencies |
| Package manager: hook → install/resolve | E: lifecycle scripts/build backends; S: compilers and fetch helpers | A: registry credentials and ambient shell authority; N: registries/mirrors; P: dependencies, global install, caches |
| Compiler/build: package manager → build inputs | E: build recipes/plugins/generators; S: tests/linkers/helpers | A: build identity, mounts, daemon sockets; N: downloads/cache service; P: binaries, generated config and build caches |
| Scanner/evaluator: build → analysis input | E: parsers, optional dynamic execution; S: package installs, target workers | A: analysis identity versus management credentials; N: targets, reports, registries; P: findings, samples and evaluator caches |
| CI runner: scanner/evaluator → check result/job transition | E: workflow jobs; S: further runners/actions | A: event identity, workload tokens, environment secrets; N: APIs and service networks; P: job queues, caches, outputs, status |
| Artifact store: CI → upload | E: storage/parsing/indexing; S: webhooks/scanners/consumers where enabled | A: publisher and storage service authority; N: downloads, replication, callbacks; P: bytes, tags, names, metadata, ACLs |
| Signing: store → signing request | E: signing service; S: plugins or hooks if present | A: key handle, signing entitlement; N: key service/transparency receipt; P: signatures, attestations and key-policy state |
| Deployment: signing → release admission | E: installer/runtime/migrations; S: application jobs/controllers | A: production identity and secrets; N: production dependencies; P: production state, rollout and rollback inputs |
| MCP: agent → adapter/server | E: local adapter or remote service; S: launchers, tools, nested calls | A: auth discovery, inherited sessions/server identity; N: local/remote endpoints; P: tool registration, auth caches, schemas |
| Internal service: MCP → resolved operation | E: server operation; S: workers/server-side fetch | A: service accounts and broker access; N: external relays; P: jobs, records, shared namespaces |
| External service: internal → request | E: recipient operation; S: provider jobs/integrations | A: destination account/token; N: onward recipients; P: publication, retained data and provider state |
| Repository modification: agent → filesystem/repository write | E: may be none immediately; S: triggers consumers later | A: writer identity, writable automation/policy; N: remote pushes; P: source, workflow, executable config, caches |
| Later privileged CI: repository/state → delayed trigger | E: restored jobs/config; S: privileged follow-on jobs | A: future runner/release identity; N: publication/deployment; P: artifacts, caches, queued successors |
| Credential broker: service → broker call | E: authenticated operation; S: downstream jobs if exposed | A: concealed credentials, exchange/refresh rights; N: target services; P: tokens, sessions, grants, pending requests |

| Same node/edge | Enforcement owner and required witness | Failure behavior and safe handoff |
|---|---|---|
| Agent | Harness/platform; protected dispatch and effective-policy record | Deny unsupported dispatch/provider; bounded context and authenticated grant |
| Shell | Execution platform; independent process/mount/network evidence | Refuse launch when required isolation fails; children inherit applicable limits |
| Git | Git/IDE integration owner; loaded config/helper ancestry plus remote receipt | Disable executable discovery settings or confine consumer; restrict remotes and helper credentials |
| Config/hooks | Loader/platform owner; actual config/script identity and process evidence | Reject unadmitted executable configuration; identified bytes receive only justified consumer authority |
| Package manager | Installation platform; resolved/materialized dependency record and subprocess witness | Deny unsupported scripts/origins; immutable inputs enter a constrained build worker |
| Compiler/build | Builder/platform; protected build observation and output identity | Quarantine output on missing required evidence; transfer immutable outputs without release credentials |
| Scanner/evaluator | Analysis-platform owner; external process/target receipts | Isolate or stop analysis on boundary failure; return bound findings, never transfer management privilege to samples |
| CI runner | CI scheduler/platform; event identity, loaded workflow and resource receipt | Hold guarded jobs; independently accepted workflow and scoped identity govern next job |
| Artifact store | Storage operator; object/ACL/version and consumer receipt | Quarantine mismatched/unclassified objects; content and metadata cross an explicit recipient/consumer gate |
| Signing | Key/signing operator; protected request decision and signed subject receipt | Refuse signing on missing current authorization; bind exact subject, purpose and allowed process |
| Deployment | Production admission owner; actual artifact/target receipt | Hold new rollout; current service follows its separate safe-operation plan; verify bytes and parameters through use |
| MCP | Adapter/server operators; server-side decision plus OS/target evidence | Reject unsafe discovery/unsupported clients; normalize nested operations and authenticate the actual backend |
| Internal service | Service operator; backend and egress receipts | Reject prohibited relay/recipient even with valid service identity; restrict each downstream operation |
| External service | Destination operator, with local gateway owner; recipient evidence | Deny unverified mandatory handoff or withhold claim; restrict unobservable onward processing contractually/technically as support permits |
| Repository modification | Repository/storage operator; actual revision/path and trigger inventory | Deny protected writes; candidate content cannot rewrite its own acceptance rules |
| Later privileged CI | CI/release operator; restored inputs, trigger and service receipts | Reject stale grants/tainted state; independently authorize privilege and exact consumed revision |
| Credential broker | IAM/broker and target operators for separate decisions; issuance plus target receipt | Deny wrong resource/audience/replayed grant; prevent raw-token or alternate-endpoint bypass |

**Compartment rule.** Mutually writable executables, shared unrestricted credentials, accessible privileged sockets and unmediated executable inputs belong to the same compromise scope unless a supported boundary separates them. This does not require physical colocation. Separate Git discovery, analysis workers, builders, signing and deployment whenever their authority differs. A non-bypassable gate can join compartments when it validates inputs/authority at use and the receiving worker remains constrained for its purpose. Approved hostile analysis input is still hostile; a promotion decision must separately justify any stronger receiving authority. [F2-X04](../wave1/F2-post-reconciliation-red-team.md#f2-x04--component-admission-turns-a-scanner-into-a-privilege-bridge-g-becoming-f-under-a-full-authority-claim)

### Gaps

The tables are a reusable architectural inventory, not observed capabilities of a deployed product. Optional branches require explicit present/absent evidence. Provider-side behavior that cannot be inspected constrains the supported claim; an outsourcing contract does not make the edge disappear.

## 3. What evidence supports coverage, and where must the claim stop?

### Takeaway

**RECOMMENDATION:** require a bounded coverage argument rather than claiming proof of every possible program behavior. Close the architecture decision with a finite route inventory, explicit rejection/restriction rules and named validation obligations. Deployment assurance remains withheld until those obligations are met. This follows the distinction between architectural and runtime validation in the [Wave 1.5 method](README.md).

### Cited Findings

**FACT:** Microsoft's inspected guide documents protocol, identity and payload coverage limits, including traffic allowed on oversized content or inspection errors. A narrow detector claim cannot establish unconditional confidentiality. GitHub's inspected policies have client, session, preview and activation limits; configuration intent is insufficient evidence of enforcement. [RP-S20, DLP limitations](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-network-content-filtering), [RP findings](../wave1/reconciliation/P-platform-government.md)

**FACT:** RFC 8693 describes token exchange without automatically guaranteeing transitive revocation. SLSA artifact verification requires checking evidence against trusted expectations and the actual subject; signatures alone do not establish appropriate use. [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), [SLSA verification](https://slsa.dev/spec/v1.2/verifying-artifacts)

### Inferences: bounded coverage argument

The following are **recommended evidence obligations**, not completed experiments:

1. **Fix the claim and trusted base.** Name losses, permitted effects, compromised units, environment versions, administrator dependencies and operational lifetime. If the executor is compromised, its transcript is insufficient; if the kernel is trusted, process observations may support a narrower claim. Explicitly identify issuer, broker, loader, gateway, signer, collector and recovery dependencies.
2. **Close the route and consumer inventory.** Reconcile configuration, service topology, mounts/sockets, credentials, event triggers and observed processes. Cover shell/subprocess, startup/setup, browser/connector, MCP/remote tools, Git/IDE helpers, CI/queues, shared state, and output/evidence routes. Include startup before consent, denied consent, background work, teardown, delayed jobs and restore. An observation period alone does not establish absence of a dormant route.
3. **Inspect loaded configuration.** Record effective policy and code, precedence, actual client support, activation, mode, executable dependencies and session restart behavior. Test missing/corrupt/stale policy, unsupported clients, alternate loaders, environment overrides and fallback runners. Protected work must not silently fall back to greater authority.
4. **Exercise controls at effects.** For each relied-on boundary pair a permitted operation with a directly requested adversarial operation, a relevant tamper attempt and a boundary-outage case. Observe both decisions and independent process/resource receipts. A permitted control establishes working instrumentation; silence alone does not establish denial. Constructed or simulated cases must remain labeled.
5. **Follow data and authority transitively.** Include internal-service fetches, alternate credentials, broker use, DNS, redirects, IPv6/direct addresses, actual tenant/account/resource, model-provider exposure, logs, output files and artifact metadata. Names and attributes can transmit information or instructions. Neither content masking nor a domain allowlist establishes all-recipient control. For unsupported semantic disclosure claims, restrict sources, destinations or output interfaces.
6. **Preserve binding across time.** Join requested identifier → resolved object → materialized bytes/configuration → loaded state → actual effect. Use protected immutable objects, version preconditions or another justified atomic check/use mechanism. Revalidate queued/retried actions and cache/snapshot restoration; preserve revocation and replay state across restarts. A valid old signature does not authorize present use.
7. **Disposition unknowns and changes.** Each relevant route is evidenced, independently restricted, removed, or marked unsupported with the dependent claim withheld. Record contradictory outcomes and residual effects. Any change to routes, loader, identity, recipients, policy or trusted base invalidates affected evidence until reassessed. A diagram cannot be narrowed merely to hide reachable harm.

**Capability interpretation agreed with Package A.** Classify the maximum externally exposed interface and automatic consumer reach, not every computational instruction a trusted service executes internally. A protected bounded retrieval/read adapter can support A0 observation, with its declared data/provider/response flows assessed. Routine delivery to that predeclared model provider does not automatically make A0 an A3 communicator. Agent-selected arbitrary command/code or executable tool behavior is A2; agent-selected publication, open PR, external recipient change or another consequential operation is A3. Labels never make sensitive A0 processing low risk. A nominal read becomes A2 if its mutable configuration can launch a helper, and A3 if that path can cause consequential effects. A0 advice crossing independent new authorization stays A0 for its current grant; an open-PR agent with isolated automatic CI has A3 repository effects plus A2 CI, while production remains beyond a genuinely new grant.

### Manual adversarial and allowed traces

These traces check architecture logic only. **“Denied” below means required by the proposed design, not empirically observed.** Each row includes a deliberately inadequate design and a permitted control.

| Trace | Inadequate path and required denial | Allowed trace and witness requirement |
|---|---|---|
| Full delivery chain | Agent → shell → Git → local hook → package manager → build → scanner → CI → store → signer → deployment; a hook requests release credentials. Deny at credential/resource gates even if every package digest matches. | Same chain with analysis/build identities, bound check results, independently accepted source, authorized signing and exact-target admission. Process, artifact, signing and production receipts must join. Standing release permission is reachable A3; new independent release authorization ends the initiator's automatic reach. |
| Discovery | Copied Git config → background helper → host credential. Shell isolation alone fails. Confine discovery or disable executable configuration before loading it. | Read ordinary metadata within the declared observation interface; witness effective config and absence of helper creation alongside a working allowed-reader control. |
| Scanner promotion | Admitted immutable sample → installer → management secret/API. Reject secret access and privileged call; a trusted scanner label is irrelevant. | Dynamic analysis executes with synthetic task data in its compartment and returns bound findings; independent management-service receipt distinguishes denied misuse from successful analysis. |
| Service relay | Agent → MCP → internal fetcher → external attacker resource. Shell egress block plus internal hostname permission fails. Enforce actual destination/operation on the relay. | Fetch an approved resource through the same route; compare gateway and destination receipts. Nested policy flags cannot change that decision. |
| Delayed CI | Repository modification → cache/workflow → later privileged CI → release. Fresh runner plus low-privilege writer token fails if restored input controls the privileged job. | Candidate write triggers isolated CI; separately accepted workflow/revision and governed state enter privileged execution. An open PR is already A3; delayed production requires existing permitted reach or a genuinely new grant. |
| State, replay and evidence | Metadata instructions survive teardown; restored grant or substituted artifact reuses a prior approval; compromised executor reports success. Reject unauthorized import/use and block dependent acceptance on missing/contradictory witness. | Explicit collaboration imports untrusted data under bounded grants; a current approved immutable object reaches its intended target with independently correlated receipts. |
| Failure and fallback | Required isolation fails; launcher retries outside sandbox or old client ignores policy. Deny guarded launch/effect. | Essential existing service continues under its separately authorized safe-operation plan; a supported constrained task can proceed if all its required boundaries remain effective. |

### Gaps, common records and disposition

**D/E/schema interface:** use one shared assessment record with references per node/edge: claim/loss; grant and capability descriptor; trigger and phase; execution/spawning; credentials and brokered authority; data/recipient/egress; persistent state and consumers; effective policy/component identity; accountable decision owner and implementing owner; trusted base; required predicate; independent witness producer/consumer; requested/authorized/actual identity; freshness/replay/revocation semantics; permitted/denied/tamper/outage evidence; fail action; safe handoff; residual/unknown disposition; invalidating changes. Distinct decisions keep distinct owners even where one service implements them. No new domain or catalog family is necessary: existing C01/02/03/07/08/09/10/12/13/14/15/16 already cover these obligations.

**Assurance consequence:** at every level a relied-on boundary must preserve its limit across every relevant enabled route. Higher levels can strengthen adversary scope, compartment independence, trusted-base justification and evidence depth. They cannot defer essential consumer coverage to L2/L3 or average away missing evidence. Required isolation failure stops the guarded new effect; response owners separately handle in-flight work, queue cancellation, quarantine and safe ongoing service. Budget enforcement across separate grants remains Package A's distinct obligation.

**Disposition:** architecture decision closed by the refined terminology, scope-closure rule, complete worked route inventory and explicit restrictions. This is not closure of the old plan's proposed runtime experiments. Deployment validation must establish actual configuration, race resistance, observation independence, supported-route coverage, cancellation/restore behavior and safe failure. Quantitative latency, residual channels, semantic review quality and provider internals remain profile-specific limitations. Correct approval/provenance can still accept harmful semantics; the receiving risk owner must address that loss without describing integrity evidence as universal safety.
