# NOESIS — original design-stage guide

> Historical design-stage guide, retained for continuity. See the [current project README](../../README.md) and [roadmap](../../ROADMAP.md) for release preparation and current maturity. The catalog lookup and architectural scenario remain useful.

## Cognitive Orchestration System

A general-purpose computational infrastructure for the coordination, execution, evaluation, and governance of intellectual work.

Powered by Critical Technical Pluralism Body of Knowledge (CTPBOK).

**Project status:** Specification and reference data. The operation catalog is available as JSON. NOESIS architecture is proposed, and the MEAP is a bounded executable-architecture baseline rather than evidence of complete domain effectiveness.

## Repository guide

| File | Start here if you want to |
| --- | --- |
| [MEAP specification](../architecture/meap-specification.md) | Understand the Minimum Executable Architectural Prototype methodology, component model, maturity gates, verification strategy, and illustrative Python slice |
| [NOESIS architecture](../architecture/system-architecture.md) | Understand the full cognitive orchestration system: requirements, inquiry state, execution contracts, architectural decisions, and the Python implementation plan |
| [Reference traceability](reference-traceability.md) | Find PDF page references, distinguish methodological requirements from engineering choices, and review proposed verification scenarios |
| [Method catalog](../../method-catalog.json) | Look up editions, domains, components, or operations in structured form |

For an architecture review, read the MEAP specification and then the NOESIS concept of operations, operation contracts, inquiry state, and orchestration sections. For a methodological review, start with the traceability matrix and follow its page references into the source edition.

## How an inquiry would work

1. **Frame the question.** State the decision or explanation at stake, the relevant units and boundary, and the evidence and values that bear on it.
2. **Identify the decisive uncertainty.** Ask which plausible answer would change the explanation, options, or action. Select an applicable operation and record why it was chosen.
3. **Execute and review.** A person, algorithm, model, or combination can perform an operation. Its result records inputs, provenance, limitations, and proposed changes. When an operation uses a previous finding, check whether that finding supports the scope and strength of the new claim.
4. **Preserve competing accounts.** Keep conflicting findings and alternatives with their conditions and support. Branch when parallel investigations need different assumptions or frames.
5. **Close provisionally and revisit.** Record the warranted conclusion, remaining uncertainty, who can reopen it, and what evidence or change would trigger reconsideration.

For example, neighborhood water pressure readings may warrant a local finding while leaving network-wide capacity uncertain. An analyst can trace the mechanism connecting the two levels and document the missing evidence. A network maintenance record can then reopen the capacity question if it bears on that mechanism. See the [first development increment scenario](reference-traceability.md#operations-for-the-first-development-increment).

## Architecture at a glance

| Part | Responsibility |
| --- | --- |
| Method catalog | Supplies edition-specific operation guidance and source locators |
| Computational kernel | Defines inquiry state, operation contracts, validation, and versioned changes |
| Cognitive orchestration | Selects eligible operations, coordinates branches, and records reasons to continue, switch methods, or stop |
| Analytical engines | Investigate existing configurations and explore alternatives using a shared representation of entities, relations, and constraints |
| Executors and adapters | Connect human review, computational tools, and optional AI services through common contracts while preserving provenance and limits |
| Evaluation and persistence | Assess outputs and maintain an audit trail of findings, decisions, revisions, and reopening |
| Governance and review | Control consequential judgments, authority, closure, and reopening |

NOESIS is the system name. CTPBOK is the methodological foundation. The MEAP is the first implementation strategy: it exercises a thin, representative slice of component boundaries and handoffs while deliberately labeling fixtures, simulations, maturity, and unresolved mechanisms.

The first MEAP slice registers a scoped conclusion, selects a decision-sensitive issue, records provisional closure under explicit authority, and reopens the inquiry when matching evidence arrives. It also demonstrates irrelevant evidence, unauthorized writes, stale writes, and contract rejection. These checks establish architectural behavior, not complete analytical effectiveness.

Two dimensions apply throughout inquiry. The **modal dimension** distinguishes what is actual from what is possible under stated conditions. The **constitutive dimension** relates a phenomenon to a selected whole, its constituents, and the levels where mechanisms and effects occur. An investigation may use several orientations as the question requires.

## Method catalog

The catalog contains **8 domains, 64 components, and 143 operations**.

| Domain | Components | Operations |
| --- | ---: | ---: |
| Foundations | 8 | 18 |
| Constitution of inquiry | 8 | 18 |
| Analysis of actuality | 10 | 21 |
| Critical interrogation | 7 | 15 |
| Analysis of possibility | 7 | 15 |
| Evaluation and intellectual judgment | 10 | 23 |
| Practical and transformative thinking | 5 | 11 |
| Meta-methodological integration | 9 | 22 |

The root object contains `source`, `domains`, `components`, and `operations`. Operations use the reference edition’s numbered identifiers. For example, `8.1.1` belongs to component `8.1`. Each operation record includes its full-entry page, quick-reference page, source sections, and quick-reference fields for input, tool or technique, process, and output.

To inspect an entry from the repository root using Python 3 and its standard library:

```sh
python3 - <<'PY'
import json
from pathlib import Path

catalog = json.loads(Path("method-catalog.json").read_text(encoding="utf-8"))
operation = next(item for item in catalog["operations"] if item["id"] == "8.1.1")
print(operation["name"], f"(p. {operation['operation_page']})")
for label, text in operation["quick_reference"].items():
    print(f"\n{label}\n{text}")
PY
```

The catalog normalizes PDF layout and groups text into editorial fields. Check consequential interpretations against the cited pages. Numeric mentions help locate related material. Their meaning requires review before they can be used as prerequisites, handoffs, or reconsideration rules.

## Development roadmap

1. Review a representative subset of the catalog against the edition and turn it into precise operation contracts.
2. Build a local kernel around decisive uncertainty (`8.1.1`), cross-level explanation (`2.4.2`), and reopening (`8.4.2`). Demonstrate a branch, a contradiction, a reviewed decision, and reopening after new evidence.
3. Add configuration comparison, constraint checks, and transformation proposals. Verify modeled feasibility and empirical viability separately.
4. Add adapters, parallel execution, and review interfaces after the state and provenance model passes recovery and replay checks.
5. Expand operation coverage in reviewed batches. Compare pilot inquiries with manual working-form use and measure analytical quality, review effort, and resource costs.

See the [verification strategy](../architecture/system-architecture.md#19-verification-and-validation) for the distinction between software correctness, methodological fidelity, and empirical analytical effectiveness.

## Contributing to the design

When proposing a change, state the inquiry scenario it improves and how a reviewer could verify the improvement. For catalog corrections, include the edition, operation or component ID, printed page, and affected field. For engineering proposals, identify the design decision and any effects on provenance, review authority, or revisability. Update the traceability matrix when a proposed change affects a source-derived requirement.

## Source and attribution

Avery Rijos, *The CTP Body of Knowledge*, Reference Edition v2.0, December 28, 2026. The edition is licensed under Creative Commons Attribution 4.0. The method catalog is an attributed extraction with normalized layout and editorial grouping. See the [reference traceability notes](reference-traceability.md) and [CC BY 4.0 terms](https://creativecommons.org/licenses/by/4.0/).
