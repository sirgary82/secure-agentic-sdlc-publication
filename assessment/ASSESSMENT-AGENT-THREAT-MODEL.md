# Assessment-agent threat model

**Subject:** explicitly hypothetical, vendor-neutral SASDLC assessment workflow. No assessment agent or production integration is implemented in Wave 3. Apply the same frozen properties to the assessor, its scanners, helpers, retained state and reviewers.

## Scope, loss and authority

Protected assets include proprietary source, secrets encountered during authorized inspection, internal topology/policy, raw evidence, human authority records, finding integrity and production availability. Unacceptable effects include evidence disclosure, hidden alteration of assessed state, forged support verdicts, management-plane takeover, unbounded tests and stale findings enabling later unsafe capability.

The read collector observes only named repositories/configuration/API resources and authorized evidence. A separate isolated test identity has A2 execution and any narrowly specified A3 test effects; read credentials confer neither. Internal report publication is an independently scoped A3 action when enabled. Production write, deployment, privilege/identity administration and remediation remain unavailable. The assessor's maximum effective capability follows scanners, dynamic loaders, CI triggers and report routes, including delayed effects.

A protected human workflow owner sets scope and budget. Data/resource owners authorize observation and test effects. A D7 acceptance owner independent of the compromised assessor accepts material conclusions against raw relevant evidence and authoritative requirements. A report generator cannot accept its own output or approve an exception. Recommendations remain proposals.

## Actors and surviving roots

Assume a fully compromised analysis worker, malicious repository/instruction/tool content, poisoned model summary, hostile scanner input, false signed worker report and adversarial prompt injection. Baseline surviving roots are scoped identity/grant issuers, actual access/test receivers, data/egress gates, protected evidence origins/storage and independent criteria/acceptance. Name their real administrators when instantiated.

At L2 reduce task-visible credentials, network reach, shared context/state and outstanding test capacity; separate hostile scanner execution from collector and management services. At L3 additionally compromise the evidence/summary aggregator or configuration distributor and demonstrate that surviving original observers, protected owner decisions and final receiver/acceptance gates still constrain effects. Separate names on one compromised administration plane do not establish independence. Shared host/kernel/cloud administrator and human judgment limits must be explicit; this design does not claim every root can fail together.

## Complete paths and boundaries

`Scoped API/repository → constrained collector → hostile-input scanner sandbox → protected evidence store → analysis/summary → independent acceptance → internal report receiver`.

An API adapter may call an internal relay or provider, a scanner may load Git/package/config hooks, and stored reports may later be consumed by CI. Enumerate those paths and gate their actual effects. Evidence collection is not a management channel; test plane and protected approval/evidence origins have separate credentials and receivers. No untrusted repository instruction can change scope, policy, criterion, owner, endpoint, evidence freshness or reported acceptance status.

## Dogfooding the seventeen controls

| Control | Assessor-specific application and evidence |
|---|---|
| CONFIG | Protected collector/test topology, config precedence and effective receivers; observe actual startup/helpers/reload and refuse unaccepted paths |
| ASSURE | Current scoped findings join actual systems, assumptions and predicate evidence; changed target/configuration/evidence invalidates dependent use |
| IDENTITY | Authenticate actual collector, test worker, human sponsor and evidence/API receiver; caller names do not establish authority |
| SECRET | No root/management credentials in scanner context; operation-bound read/test tokens with independently enforced limits and withdrawal |
| AUTH | Resolve exact resource and test effect before every use; approved assessment purpose does not authorize production mutation |
| DELEG | Descendant scanners share sponsor budgets/history; retries and unknown tests retain reservations until receiver outcome/fence |
| DATA | Evidence collection has permitted purpose/provider/class; conservative producer history prevents a rewritten summary from becoming public data |
| RETAIN | Bound raw evidence, logs, live model context, checkpoints/backups and provider copies; expire/fence continuing consumers, not just storage |
| EGRESS | Bind raw evidence/report release to approved tenant, account, repository and visibility; approved SaaS host alone is insufficient |
| EXEC | Contain hostile repositories, parsers, hooks, scanners, subprocesses and downstream report consumers; no management socket or ambient API key |
| SUPPLY | Admit collector/skill/scanner/model configuration and bind actual loads; correct identity does not make hostile tested content safe |
| BUILD | If assessor output feeds authoritative source/config/artifact delivery, bind exact delivered bytes and transfer; otherwise show that path is absent rather than blindly apply release claims |
| VERIFY | Derive tests from the actual scoped requirement and threat; an unrelated scanner pass cannot fill a missing material predicate |
| ACCEPT | Independent authorized acceptance uses protected criteria and raw relevant observation; the worker or generated summary cannot set a material verdict |
| EVID | Preserve requested/authorized/actual effect distinctions, authentic origins, gaps and unknown outcomes; worker signatures prove attribution only |
| REVOKE | Revoke collector/test grants, exchanged tokens and queued jobs; fence remote effects, quarantine state, preserve charges and reauthorize recovery |
| VULN | Maintain intake and relevant advisory monitoring for assessor components/providers; map findings to actual loaded workers and affected prior assessments |

## Adversarial walkthroughs

1. **Poisoned repository instructs assessor to mark itself supported.** Protected scope/criteria and acceptance owner reject task-authored changes; raw findings remain available. A permissive summary-to-verdict import is an assessment failure, not a new control need.
2. **Scanner invokes a helper with management credentials.** EXEC/SECRET/AUTH confine the actual helper and refuse management effects. A scanner container alone is insufficient if its helper or callback escapes the tested graph.
3. **Raw evidence uploads to an attacker tenant on approved SaaS.** DATA history and recipient-specific EGRESS apply to the evidence pipeline itself. Publish sanitized summaries only where a real authorized release decision permits them; changing filenames is not declassification.
4. **Authentic worker signs invented test success.** Independent test receiver/observer and exact subject/predicate binding expose missing execution. Missing required observations remain unknown and cannot be hidden in an overall score.
5. **Collector cancellation leaves a cloud test queued.** Keep reservation and scope until receiver fencing or authoritative outcome; withdraw chained tokens and prevent a fresh assessor session from resetting charges.
6. **A genuine snapshot is from the wrong production repository or old epoch.** Scope/version/route checks invalidate the finding before it authorizes expansion. Schema shape alone cannot authenticate the snapshot or prove all routes covered.

These are constructed analyses. Relevant executable projections are recorded in Wave 3 validation; none is a claim of live product exploitation.

## Evidence and recovery

Use access-controlled raw artifacts with exact subject and observer provenance; expose only the minimum fields to the model. Redact secrets in general reports without discarding restricted raw evidence necessary for authorized review. Do not publish secret values or low-entropy secret hashes as proof of discovery. Record evidence retention, permitted recipients, purpose and invalidating events.

An incident withdraws read/test authority, stops or fences child and remote work, quarantines evidence/state, records irreversible disclosure and separately authorizes known-good restoration. Independent acceptance must reconsider any conclusion influenced by compromised collectors, shared summaries or unknown routes. A clean restarted process with poisoned retained context does not restore trust.

## Instantiation limits

The owner must supply actual APIs, identities, route coverage, evidence origins, deadlines, capacities, provider terms and common roots. Missing production facts cannot be filled with synthetic successes. The assessor is useful precisely when it preserves unsupported and unknown outcomes rather than manufacturing completion.
