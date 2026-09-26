# Platform Control Patterns

These are implementation evidence, not universal controls. Verify current docs.

## GitHub
Prior monitoring covered:
- model availability/default governance → approve model sets by classification, not merely the product;
- enterprise-managed agent permissions → central policy should dominate user convenience settings;
- content exclusion limitations → client exclusions are not necessarily hard data boundaries;
- local sandboxing → filesystem/network/credential capabilities can be independently restricted and should fail closed;
- secret merge gates → sensitive-data detection belongs at authoritative gates;
- workflow execution protections → repo write authority != privileged workflow authority;
- agent/OpenTelemetry traces → audit identity→session→model→tool→target→result;
- future-feature governance → new capability = new trust boundary until reviewed;
- proof of presence → valid credential/session != fresh authorization for high-impact action.

GitHub changelog/docs entry point:
https://github.blog/changelog/

## Microsoft
Prior patterns: model output may propose actions but deterministic external mediation authorizes them; classification/DLP enforcement can apply independently of the client, including OBO agent traffic.
Security blog:
https://www.microsoft.com/en-us/security/blog/

## AWS
Prior pattern: treat MCP tool invocation as an authorization event; evaluate user/workload identity + tool + operation + target/context externally.
https://aws.amazon.com/blogs/machine-learning/

## Tenable / CyberAgents Exchange
Prior pattern: AI-component admission should inspect source, instructions, permissions, hidden content, egress, secrets, install hooks, dependencies and behavior; bind approval to version/artifact and re-review updates.

## Google
Prior research discussed independent security/triage agents plus conventional deterministic/SAST/SCA/secret gates. Verify primary case study before claims.
