# Security reporting

## Confidential vulnerabilities

Do not put exploitable vulnerability details, secrets, customer information or
private assessment data in public issues, PRs or discussion threads.

Report confidential findings through [GitHub private vulnerability reporting](https://github.com/sirgary82/secure-agentic-sdlc-publication/security/advisories/new).
You can also find this under **Security → Advisories → Report a vulnerability**.

Include the affected revision/component, minimal safe reproduction, impact and
any workaround you know. Use synthetic data wherever possible. The maintainer
will assess scope and discuss coordinated disclosure; there is no guaranteed
response time, embargo duration, support contract or bug-bounty program.

## Framework feedback versus a vulnerability

Ordinary wording questions, bounded synthetic counterexamples and missing
examples can use the [framework finding form](https://github.com/sirgary82/secure-agentic-sdlc-publication/issues/new?template=framework-finding.yml).
If the finding exposes a real exploitable weakness or private implementation
details, start with the confidential route instead.

## Supported work

Security review focuses on the current `main` tooling and current framework
interpretation. Tagged snapshots remain historical evidence; there is no promise
of fixes or backports to every old tag. A frozen requirement can still be
challenged, but adopting a change follows the explicit proposal process.

The project is a framework/research release. It does not certify third-party
deployments, operate their security boundaries, or replace their incident process.
