# Noesis Project

**Open computational infrastructure for intellectual inquiry**

Noesis is a research and engineering initiative investigating how intellectual work can be represented, coordinated, evaluated, and revised as a persistent system of inquiry. Its proposed Cognitive Orchestration System (Noesis COS) uses methodological knowledge as an explicit computational resource, rather than relying exclusively on an AI model's implicit choices.

**Status: publicly released and operational as a research repository.** The repository is public, the CTPBOK v2.0 catalog and technical specifications are available, and the standalone illustrative MEAP scenario and repository checks can be run locally. The release provides inspectable design artifacts and a bounded demonstration. The production Kernel, Workspace, and empirically validated reasoning capabilities remain future development; the proposed nonprofit Foundation has not been established.

## Why Noesis?

A model may execute an intellectual operation correctly while addressing the wrong uncertainty, using an inappropriate scope, or drawing a conclusion its evidence cannot warrant. Noesis investigates whether explicit inquiry state and methodological orchestration improve quality, traceability, and resource use relative to simpler approaches.

A methodological control plane need not be a separate service, and a system prompt plus corpus may be sufficient for many inquiries. The project's research question is **whether the incremental benefit of an operation-centric Kernel justifies its complexity**. Negative and inconclusive results matter.

## Mission and principles

Advance human intellectual agency through accessible, inspectable, pluralistic, critically revisable computational methods for thinking and analysis. Preserve human authority over normative priorities and consequential decisions; respect domain expertise, evidential limits, differing perspectives, and proportionality. The long-term institutional proposal is a nonprofit steward of open infrastructure; see [mission and governance](GOVERNANCE.md).

## System boundaries

| Entity | Responsibility |
| --- | --- |
| Critical Technical Pluralism (CTP) | Meta-methodology; contextual selection and revision of intellectual operations |
| [CTPBOK Reference Edition v2.0 (PDF)](docs/foundations/CTPBOK-Reference-Edition-v2.0.pdf) | Primary methodological reference: 8 domains, 64 components, 143 intellectual operations; see [source notes](docs/foundations/README.md) |
| Noesis COS | Proposed integrated cognitive orchestration system |
| [Noesis Kernel](docs/architecture/system-architecture.md) | Inquiry state, operation contracts, methodological control, review and state transitions |
| Execution resources | Humans, LLMs, algorithms and tools acting through explicit contracts |
| Noesis Workspace | Future human-facing environment, not implemented |
| Noesis Project | Research and engineering initiative; proposed future nonprofit stewardship |

## CTP and the CTPBOK in NOESIS

**Critical Technical Pluralism (CTP)** is the meta-methodology that informs how NOESIS approaches inquiry. It treats methods as context-dependent intellectual operations: a method is selected because it fits a particular question, uncertainty, evidence base, purpose, scope, and set of constraints. CTP asks the system to make those choices visible, consider alternatives and limits, and revise its approach when results or circumstances warrant it. Pluralism here means maintaining access to different kinds of method and perspective, not treating all methods or claims as equally suitable.

The **Critical Technical Pluralism Body of Knowledge (CTPBOK)** is the reference work that describes this methodological foundation. Reference Edition v2.0 organizes knowledge into 8 domains, 64 components, and 143 intellectual operations. An operation describes a kind of intellectual work and provides source-defined guidance about its purpose and use. The catalog in this repository is an attributed, normalized extraction of that edition, with source locators and editorial structure; it is methodological reference data, not executable software or an independently validated set of rules.

NOESIS is the proposed computational infrastructure for putting that knowledge to work in a persistent inquiry. Its architecture represents an inquiry's purpose and scope, evidence, claims, uncertainty, decisions, and provenance. A methodological controller can use a pinned CTPBOK edition to identify relevant operations, check their applicability and prerequisites, and propose a sequence or set of options. Executors—people, models, algorithms, or tools—may carry out the work under explicit contracts. Results are recorded with their conditions and limitations, then reviewed and either accepted, revised, or used to reopen affected questions. Human authority remains central for consequential judgments and closure.

In this relationship, **CTP supplies the methodological orientation; the CTPBOK supplies structured source knowledge; NOESIS supplies the computational architecture for representing, coordinating, and reviewing inquiry**. The catalog alone does not perform orchestration, and an operation's presence in the reference does not guarantee that it is appropriate or that an executor's result is correct. The proposed Kernel and Workspace remain future development. The released repository includes source materials, specifications, and a bounded illustrative MEAP scenario; it does not yet implement the full CTP-informed system or establish empirical gains in reasoning quality.

Read the [CTPBOK Reference Edition v2.0 (PDF)](docs/foundations/CTPBOK-Reference-Edition-v2.0.pdf). For source attribution and extraction details, see [foundations and traceability](docs/foundations/README.md), [the method catalog](method-catalog.json), and [NOTICE](NOTICE). The [system architecture](docs/architecture/system-architecture.md) describes the proposed relationship in technical terms.

```mermaid
flowchart TD
    U["Human objectives / inquiry"] --> K["Noesis Kernel: methodological control"]
    C["Versioned methodological registry"] <--> K
    S["Inquiry state: evidence, uncertainty, decisions"] <--> K
    K --> E["Executors: humans, models, tools"]
    E --> R["Result + provenance"]
    R --> V["Validation + authorized review"]
    V --> S
    V --> K
    V --> O["Provisional judgment / reopen conditions"]
```

This is a proposed logical relationship, not a deployed topology. CTP is not a substitute for specialized knowledge. Actuality and possibility (modal) and totality and particularity (constitutive) are complementary analytical dimensions, applied when relevant rather than as a mandatory checklist.

## Start here

| Resource | Purpose |
| --- | --- |
| [Business case and architectural rationale](docs/foundations/business-case.md) | Original investment hypothesis and comparison with existing approaches; commercial scenarios retained as alternatives |
| [Foundations and source traceability](docs/foundations/README.md) | Methodological sources, CTPBOK attribution and scope |
| [System architecture](docs/architecture/system-architecture.md) | Logical, functional, information, behavioral and interface architecture |
| [MEAP specification](docs/architecture/meap-specification.md) | Bounded prototype, contracts, verification and maturity gates |
| [Computational ontology](docs/ontology/README.md) | Domain entities, relationships, invariants and open modeling decisions |
| [Requirements](docs/requirements/README.md) | Source-derived requirements and acceptance tests |
| [Method catalog](method-catalog.json) | Edition-specific structured source data; not an executable registry |
| [Specifications](specifications/README.md) | Planned versioned operation contracts and schemas |
| [Research program](research/README.md) | Hypotheses, comparison protocol and reporting |
| [Roadmap](ROADMAP.md) | Milestones and conditional development gates |
| [Contribution guide](CONTRIBUTING.md) | How to review, propose and substantiate changes |

## Repository layout

```text
docs/
  foundations/       Methodology, provenance and original business case
  architecture/      System and MEAP specifications
  ontology/          Domain model and evolution
  requirements/      Requirement and test traceability
  decisions/         Architecture decision records
research/            Research questions and comparative protocol
specifications/      Proposed operation contracts and schemas
method-catalog.json  Canonical edition extraction (stable root path)
src/noesis/          Planned Python package boundaries
  kernel/            Inquiry state, records, ports and invariants
  catalog/           Catalog loading and version binding
  orchestration/     Contextual method selection and planning
  engines/           Analytical mechanisms
  adapters/          Heterogeneous execution resources
  persistence/       State and event storage
  application/       Composition, CLI/API and review interfaces
tests/               Repository checks; future contract and integration tests
benchmarks/          Evaluation specifications; future run manifests
examples/            Illustrative standalone MEAP scenario
governance/          Mission, stewardship, licensing and launch gates
```

The catalog remains at the root for compatibility with existing readers. The planned package folders are reserved, not implemented. There are no package installation or production deployment instructions yet.

## Run the available demonstration and checks

Requires Python 3.12 (provisional target) and the standard library.

From the repository root, inspect the source-defined operation for identifying decisive uncertainty:

```sh
python3 - <<'PY'
import json
from pathlib import Path
catalog = json.loads(Path("method-catalog.json").read_text(encoding="utf-8"))
operation = next(o for o in catalog["operations"] if o["id"] == "8.1.1")
print(operation["name"], f"(p. {operation['operation_page']})")
for label, text in operation["quick_reference"].items():
    print(f"\n{label}\n{text}")
PY
```

Run the extracted illustrative scenario and its embedded tests:

```sh
python3 examples/meap_example.py
python3 examples/meap_example.py --test
python3 -m unittest discover -s tests -v
```

The scenario uses supplied candidate-impact assessments and an in-memory store. It exercises guarded state transitions, not independent analytical validity or production deployment. No model API keys are needed. See [examples](examples/README.md) and [tests](tests/README.md).

## Research and contribution

The current executable example is a bounded local architecture demonstration. The next research goal is to determine whether explicit inquiry state and methodological orchestration add measurable value over prompt-and-corpus baselines. Contributions should identify the uncertainty or requirement they address and evidence that could disconfirm the proposal.

See [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md), and [SECURITY.md](SECURITY.md). The repository is publicly available for review; contribution licensing and broader release governance remain subject to the [licensing and publication decisions](governance/publication-checklist.md).

## Source and licensing status

Avery Rijos, *Critical Technical Pluralism: The CTP Body of Knowledge (CTPBOK), Reference Edition v2.0*, 2026. The source publication is licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the catalog is an attributed, normalized extraction with editorial grouping. See [NOTICE](NOTICE) and [reference traceability](docs/foundations/reference-traceability.md).

The proposed software license is Apache-2.0; the proposed original documentation and research-material license is CC BY 4.0. These recommendations are **not yet a grant of those licenses for repository-authored materials**. Public availability does not itself grant a license. See [licensing plan](governance/licensing.md). Do not infer a blanket source-code license from the CTPBOK license.

Suggested attribution and citation information: [CITATION.cff](CITATION.cff).
