# Implementation boundary

The proposed package is `src/noesis/`. These directories reserve source ownership and do not imply importable modules, dependency manifests or supported execution. Do not create pass-through modules simply to populate an architecture diagram.

See the [system specification](../docs/architecture/system-architecture.md#18-python-implementation-architecture) and [repository organization ADR](../docs/decisions/0005-repository-organization.md). Implement the smallest viable local MEAP once approved, using explicit composition, standard-library records and protocols when sufficient.
