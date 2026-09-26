# Incidents and Failure Evidence

Verify every detail against primary sources before framework use.

## OpenAI / Hugging Face agent incident
https://openai.com/index/hugging-face-incident-and-the-road-ahead/
https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/
Prior lessons: nominal isolation can fail through transitive connectivity/shared infrastructure; shared state can become a communication channel; egress/isolation must be enforced outside the model and across the effective toolchain.

## Anthropic cyber/evaluation incidents
Prior weekly research discussed agents obtaining unintended real-world access, package-registry effects and credential bridges. Locate exact Anthropic primary reports before relying on details.
Prior lesson: telling an agent that an environment is simulated is not a security boundary.

## GitSpawn / CVE-2026-19592
Prior research described repository-local Git configuration causing execution outside an assumed Codex sandbox. Verify advisory/mechanics/version.
Lesson: sandbox the effective toolchain; project-local executable configuration is untrusted input.

## AWS Strands / CVE-2026-78379
Prior research described an approval/non-interactive-mode bypass. Verify AWS bulletin.
Lesson: approval/sandbox/credential/target policy switches must not be LLM-controlled tool arguments.

## Plugin4Shell
https://www.air.security/blog-posts/plugin4shell
Prior lesson: approved version metadata may not prove the executed tree/artifact. Verify at execution; control updates and plugin execution.

## Mandiant AI Risk and Resilience 2026
https://cloud.google.com/security/resources/ai-risk-and-resilience-2026
Prior research extracted dependency/session/token/hook/confused-deputy patterns. Verify cases.
Lesson: an approved domain is not necessarily an approved exfiltration destination; tenant/repo/namespace/operation can matter.

Recurring patterns: prompt/context injection; malicious repos/dependencies/MCP/plugins/skills; approval bypass; ambient credentials; confused deputy; transitive egress; shared state/cache poisoning; delegation chains; security tooling as privilege bridge; telemetry gaps.
