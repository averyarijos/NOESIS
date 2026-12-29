# Machine-readable specifications

The existing canonical [method catalog](../method-catalog.json) remains at the repository root so existing readers are not broken. It is edition data, not executable operation policy. No separately validated machine-readable operation contracts exist yet.

Future versioned specifications should include:
- A catalog schema with edition ID, stable operation identity and source locator.
- Operation contracts containing purpose, required inputs, applicability, outputs, warrant limits, failure modes, provenance, authority, resource needs and declared dependencies.
- Inquiry state, event and executor result schemas with version and compatibility rules.
- Validation examples including negative cases and explicit unknowns.

Keep source extracts separate from new computational interpretation. A numeric mention in the catalog is not itself a prerequisite or workflow edge. Validate contracts first against the [source traceability](../docs/foundations/reference-traceability.md) and [MEAP](../docs/architecture/meap-specification.md).
