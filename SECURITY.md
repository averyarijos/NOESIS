# Security and responsible disclosure

Noesis is an experimental design repository and standalone illustrative example; there is no production service, supported runtime release or tested security perimeter yet.

Do not post exploitable vulnerabilities, tokens, personal information or confidential evidence in public issues or pull requests. While the repository is private, contact the repository maintainer through an authorized private channel; before publication, the maintainers must enable and test a dedicated private vulnerability reporting route. Do not assume GitHub private reporting is already enabled.

In a report include affected code revision or component, reproducible minimal steps with synthetic data, impact, and possible mitigation. Minimize access and avoid destructive testing or third-party exposure. Maintainers should acknowledge reports, triage risk, agree on handling and disclosure, and record fixes with appropriate attribution.

Runtime proposals should cover scoped executor permissions, untrusted input and prompt-injection boundaries, resource limits, evidence isolation, guarded canonical writes, authorization, persistence, logging and privacy-aware review. Local demonstration tests do not establish authentication, production security or operational readiness.
