# Framework Constitution

## Purpose
The Secure Agentic SDLC Framework defines security and assurance conditions for software development lifecycles in which AI systems operate as active participants. It is vendor-neutral and implementation-oriented.

## Scope
It applies when AI can consume development context; create or modify code/configuration; execute commands; invoke tools/APIs/plugins/skills/MCP; use credentials or delegated authority; communicate externally; influence CI/CD/release/deployment; or take consequential actions.

## What it is not
It is not a general AI safety framework, model evaluation standard, or primarily a framework for building secure AI applications. It does not replace established Secure SDLC practice.

## Foundational principles
1. **Secure foundations first.** You cannot build a secure agentic SDLC on top of an insecure human SDLC.
2. **Intent is not authorization.** Model output may propose an action; it must not constitute authority to perform it.
3. **Assume agent compromise.** Manipulation, prompt injection, poisoned context, compromise or unsafe behavior must not automatically compromise the surrounding environment.
4. **Boundaries outside the model.** Critical controls must be enforced by systems the model cannot redefine through ordinary output/tool arguments.
5. **Least capability, not merely least privilege.** Restrict observation, modification, execution and external effects as well as credentials.
6. **Verify at execution.** Approval metadata and provenance claims are insufficient where the actual executed artifact/environment can differ.
7. **Independent assurance.** A creator should not be the sole verifier/approver of a consequential change.
8. **Evidence over policy statements.** Controls should produce evidence allowing an assessor to determine whether they operate as intended.

## Control design rules
Controls should state security outcomes, identify enforcement boundaries, distinguish model behavior from external enforcement, be testable, avoid unnecessary vendor assumptions, state applicability, cite evidence, and distinguish hard boundaries from defense-in-depth.

## Research rule
Reference good prior work rather than cosmetically reinventing it. Novel material should focus on gaps created when AI becomes an active SDLC actor and on composing controls into a coherent trust model.
