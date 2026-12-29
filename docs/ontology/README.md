# Computational ontology

The inquiry is the proposed primary domain object, not a synonym for a conversation or report. It has an enduring identity, a purpose, a versioned state and relationships between its constituent analytical entities.

The current canonical model is [system architecture §5](../architecture/system-architecture.md#5-computational-ontology), extended by the [MEAP metamodel](../architecture/meap-specification.md#7-architectural-metamodel). These are design specifications. No stable ontology API or schema release exists.

| Entity family | Purpose |
| --- | --- |
| Inquiry, branch, snapshot, analytical context | Identify scope, objectives, boundaries, assumptions and revision |
| Phenomenon, evidence, claim, hypothesis, issue | Represent the object investigated, support, competing accounts and consequential uncertainties |
| Configuration, possibility, constraint, dependency | Represent actual or hypothetical arrangements and relations in declared contexts |
| Operation specification, execution record, proposed event | Link methodological identity to inputs, output, provenance and proposed state transition |
| Judgment, review, closure, reopening trigger | Represent explicitly authorized decisions and the conditions for reconsideration |

Preserve modal status (actuality/possibility) and constitutive context (totality/particularity) without mistaking a graph or schema for the entire inquiry. Establish identity, cardinality, ownership, validation and versioning for each implemented record family.

Open design issues: granularity of claims and warrants; non-hierarchical constitutive relationships; alternative model forms; branch semantics; authority and privacy; schema evolution without losing provenance. Proposed solutions require representative cases and counterexamples.
