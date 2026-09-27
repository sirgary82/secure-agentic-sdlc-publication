# Select a scoped agentic development profile

**Status:** Worked decision aid, not a deployment rating. The frozen [capability](../framework/capability-levels.md), [assurance](../framework/assurance-levels.md) and [controls](../controls/controls.yaml) govern. An accountable human owns each consequential scope and residual decision.

## Start with the effect, then choose a level

Record the following in order for one workflow and lifetime:

1. **Context and losses.** Name the product, teams, protected assets and unacceptable disclosure, integrity, availability, cost, legal or safety effects. Identify who can decide their limits.
2. **Data and assets.** Classify source, customer context, credentials, prompts, metadata, evidence and derivatives. Identify actual model/provider accounts, processing purpose, secondary use and retained copies. A private repository name alone does not classify every artifact.
3. **Effective capability and reach.** Trace direct, automatic, transitive and delayed paths: tools, helpers, MCP relays, CI, queues, credentials, caches, state and later privileged consumers. Record read, write, caller-controlled execution and consequential effects separately. A PR is A3 repository action and isolated CI is A2 execution; production remains separate if a genuinely new grant is required.
4. **Adversary and trusted base.** Assume the task can follow malicious instructions perfectly. State which protected issuer, policy, configuration, receiver, observer and human authorities survive. Identify common roots from [the review](../composition/COMMON-CAUSE-FAILURES.md), rather than counting logical checks as independent.
5. **Permitted effects and required properties.** Name exact operations, targets, recipients, budgets, duration and transitions needing new authority. For each unacceptable loss, identify the relevant control predicates, enforcers, receiver facts, witnesses and failure state. An absent route needs evidence against helpers, queues, restored state and alternate credentials.
6. **Target assurance.** L1 already needs every applicable boundary under the stated compromise. L2 reduces exposure, standing authority and shared state for the *same* scoped property. L3 additionally challenges named previously trusted functions and identifies surviving roots. Choose the level from consequences, threat assumptions and available evidence; no low/medium/high risk shortcut decides it.
7. **Implementation profile.** Record owner-approved parameter values: provider purpose/retention, recipient rules, budget/window, revocation deadline, evidence freshness, accepted residuals and operational burden. Run the actual workflow through all 17 applicability decisions. Conditional dependencies activate with reachable paths, not with a stage label.

The output is **context → losses → data/assets → effective capability → reach → threat assumptions → permitted effects → required properties → target assurance → implementation profile**. The four examples are starting shapes, not templates that grant operations.

## Human decisions and observed facts stay separate

The workflow owner joins the assessment. D1 owns classification, observation, release and retention; D2 owns principal/grant/key policy; resource or sponsor owners own loss-relevant budgets; D4 owns effective execution, state and accounting; D5 owns recipient routes; D6 owns admission and release lineage; D7 owns material acceptance and joined assurance; D8 evidence and response roles remain distinct. The human who accepts a material business consequence needs real authority and a genuine veto over the exact subject and effect. An assessment agent may collect and recommend but cannot appoint itself as that authority or acquire production credentials by virtue of assessing.

Track policy choices separately from observations: an approved provider is a choice; actual provider account, purpose setting, copies and receipts are facts to establish. A signature attributes a statement and does not prove the statement true. A scanner pass supports its tested scope. A green badge over an old version does not cover a changed receiver.

## If the required boundary is too costly

Implementation effort and security importance are different. A mandatory L1 boundary cannot be traded away while keeping the same claim. Reduce the workflow: A3 autonomous effects to A2 tests, A2 tests to A1 drafts, Restricted source to no external provider observation, broad MCP to fixed tools, general Internet to controlled destinations, persistent memory to task-scoped state, production authority to PR-only authority, autonomous merge to independent acceptance, or cloud execution to a justified local compartment. Reassess the narrower actual scope and retain evidence of absent paths. If that narrower scope is still unsupported, withhold the dependent claim and operation.

Qualitative effort labels such as **LOW**, **MODERATE**, **HIGH**, **VERY HIGH** and **CONTEXT-DEPENDENT** describe implementation burden, never a security score or universal price. No profile is certified by choosing a label.

## Worked starting points

| Profile | Representative target | Key reach and limit |
|---|---|---|
| [Standard enterprise](standard-enterprise-l1.md) | L1 | Confidential source, approved provider, PR A3 plus isolated test A2; no release authority |
| [Hardened enterprise](hardened-enterprise-l2.md) | L2 | Sensitive IP/customer context, fixed MCP/internal routes, low-trust CI and autonomous PR; no production grant |
| [High-security product](high-security-product-l3.md) | L3 | Restricted data, bounded signing/release A3, named additional compromised functions and surviving roots |
| [Local isolated development](local-isolated-development.md) | L2 with explicit L3 path | Sensitive source, local model, restricted ingress/egress and task-scoped state |
