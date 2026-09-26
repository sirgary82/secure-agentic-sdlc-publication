# Secure Agentic SDLC Framework

**Status:** v0.1 bootstrap / research draft

A vendor-neutral security and assurance framework for software development lifecycles in which AI agents participate as active actors rather than passive assistants.

This framework is not primarily about securing AI applications. It addresses how to secure software development when AI systems can read and modify source code, execute commands, invoke tools, use credentials, communicate externally, and initiate consequential actions.

## Core thesis

You cannot build a secure agentic SDLC on top of an insecure human SDLC.

## v0.1 research hypothesis

1. **Lifecycle:** Plan → Design → Build → Test → Deploy → Maintain
2. **Security domains:** eight provisional control domains
3. **Agent capability:** A0 Assist → A1 Modify → A2 Execute → A3 Act
4. **Assurance:** L1 Baseline → L2 Hardened → L3 High Assurance

The eight-domain taxonomy is deliberately provisional. Wave 1 research must challenge it before controls are stabilized.

## Research workflow

`hypothesis → independent research → adversarial critique → taxonomy revision → domain research → control synthesis → review`

Do not start by filling the control catalog. First establish what should be inherited from conventional Secure SDLC, what changes because agents are active actors, and which proposed controls create actual security boundaries.
