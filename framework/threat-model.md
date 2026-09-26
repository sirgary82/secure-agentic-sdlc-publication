# Threat Model — v0.1 Skeleton

Assume prompt/context injection; malicious repository content; malicious dependencies/plugins/skills/MCP/tools/updates; unsafe model behavior; compromised sessions; token theft/confused deputy; sandbox/toolchain bypass; transitive network access; poisoned cache/state; excessive delegation; unsafe chaining of permitted actions; compromised security tooling; and telemetry gaps.

The framework must not depend on reliably distinguishing malicious intent from model error.

## Assets
Source code, proprietary context, secrets/signing material, developer identities, build/release integrity, CI/CD authority, internal/customer data, security architecture and production environments.

## Trust boundaries
Model/provider, agent harness, tool invocation, execution environment, filesystem, network, identity/credential broker, repository, CI/CD, registry/package, artifact/signing, production and human approval.
