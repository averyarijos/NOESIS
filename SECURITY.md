# Security and responsible disclosure

NOESIS is a publicly released research repository with a standalone illustrative example. It has no production service, supported runtime release, or tested security perimeter.

Do not post exploitable vulnerabilities, tokens, personal information or confidential evidence in public issues or pull requests. Contact the repository maintainer through an authorized private channel for sensitive reports; do not assume GitHub private vulnerability reporting is enabled. The maintainers should enable and test a dedicated private reporting route as the project develops.

In a report include affected code revision or component, reproducible minimal steps with synthetic data, impact, and possible mitigation. Minimize access and avoid destructive testing or third-party exposure. Maintainers should acknowledge reports, triage risk, agree on handling and disclosure, and record fixes with appropriate attribution.

Runtime proposals should cover scoped executor permissions, untrusted input and prompt-injection boundaries, resource limits, evidence isolation, guarded canonical writes, authorization, persistence, logging and privacy-aware review. Local demonstration checks do not establish authentication, production security or operational readiness.
