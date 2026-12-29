# NOESIS Cognitive Orchestration System

## Computational architecture specification

Engineering baseline informed by CTPBOK Reference Edition v2.0. See the [source analysis and traceability](../foundations/reference-traceability.md) and [edition catalog](../../method-catalog.json). Operation execution policies require validation during development.

## 1. Executive summary

NOESIS is a general-purpose computational infrastructure for coordinating, executing, evaluating, and governing intellectual work. Powered by CTPBOK, it provides a Python-oriented architectural baseline for a system that records inquiry as a series of revisable decisions and delegates intellectual operations to interchangeable executors.

An orchestration policy selects eligible operations based on unresolved issues, available evidence, and inquiry purpose. Each execution proposes a change with provenance. Validation and authorization precede acceptance. A human reviewer retains authority over consequential judgments and closure.

This document specifies the full NOESIS architecture. The companion [MEAP specification](meap-specification.md) defines a bounded executable-architecture baseline. The MEAP demonstrates selected boundaries and contracts in a local, deterministic slice; it is not a claim that the full system or its substantive analytical methods are validated. The first increment should demonstrate reconsideration after contrary evidence using a few operation contracts.

## 2. System definition

The system manages methodological catalogs, inquiry state, execution, evaluation, and review. Source repositories, reviewers, model providers, simulation tools, and empirical observation lie outside the kernel. Inquiry owners set purpose and scope. Analysts supply evidence and investigate issues. Reviewers assess judgments and methodological decisions. Catalog maintainers curate operation definitions. Administrators manage access and resource limits. Inputs include a question, scope, constraints, criteria, evidence, and an edition. Outputs include findings, alternatives, judgments, unresolved issues, and replayable audit records.

```mermaid
flowchart LR
  Analyst --> Inquiry[Inquiry system]
  Reviewer <--> Inquiry
  CatalogMaintainer --> Inquiry
  Sources --> Inquiry
  Inquiry <--> Tools[External tools and models]
  Inquiry --> Audit[Reviewable evidence and decision export]
```

## 3. Concept of operations

An analyst investigates unreliable water service. They set a neighborhood boundary and distinguish service continuity from pressure. Observations support competing explanations involving capacity and maintenance. An operation proposes a system-level capacity constraint inferred from local observations. Review flags the cross-level inference and requests evidence that links local measurements to the wider system. A parallel investigation evaluates alternatives against operational constraints. A signed maintenance record changes the basis of the original finding and reopens its dependent judgment. Closure records the eventual decision, its scope, dissent, and remaining unknowns. This example is illustrative.

## 4. Requirements

The architecture shall allow catalog import with immutable edition IDs and per-field source locators (R1), evaluate operation applicability against a pinned snapshot (R2), and record typed results and decision provenance (R3). It shall support branches, contradictions, supersession and review (R4), preserve modal and constitutive context (R5), and support actual and hypothetical configurations through shared contracts (R6). It shall enforce explicit authority for judgment and closure (R7), and allow several criteria and competing methods to remain in view (R8).

Engineering constraints include transactional acceptance, deterministic state replay where recorded outputs are available, pluggable executors, versioned schema migrations, scoped permissions, bounded run budgets, and auditable access to evidence. Availability and latency targets require workload measurements. Analysis quality depends on source access and human expertise.

## 5. Computational ontology

Use a small set of persistent record families.

| Family | Concepts and representation | Invariants |
|---|---|---|
| Method catalog | Domain, AnalyticalComponent, IntellectualOperation, Tool, Technique | Stable edition-qualified identity. Membership and prerequisite edges have declared meanings |
| Inquiry context | Inquiry, InquiryState, AnalyticalContext, Phenomenon, Objective, Criterion, Constraint | Scope, purpose, time and frame are versioned. A criterion can reference a measurable test or require judgment |
| System description | Entity and typed Relationship, Dependency as specialized edge, Configuration as contextual graph snapshot | Every edge references scoped entities. Structure is a graph view. Function, Mechanism and Process are typed descriptions supported by claims |
| Epistemic records | Proposition as assertion content. Claim as scoped commitment. Evidence as source artifact and observation. Assumption and Hypothesis as claim roles | Provenance and status are independent. An accepted hypothesis can remain uncertain |
| Issues and options | Uncertainty as issue, Contradiction as scoped relation, Possibility as candidate configuration, Alternative as comparison entry, Transformation as proposed or observed transition | Alternatives carry baseline, assumptions and feasibility assessments. Contradiction requires comparable scope |
| Outcomes | OperationResult as execution receipt, Finding as supported claim set, Judgment as decision with criteria, AnalyticalSynthesis as a composite view | Results retain executor identity. Synthesis retains support links. Judgments retain author and reasons |

Represent evidential support, opposition, derivation, and invalidation as explicit links. An entity may appear in several configurations. Its role and membership are contextual.

## 6. Functional architecture

```mermaid
flowchart TD
  Inquiry --> Constitute
  Inquiry --> Analyze
  Inquiry --> Evaluate
  Inquiry --> Transform
  Inquiry --> Reconsider
  Analyze --> DescribeActuality
  Analyze --> ExplorePossibility
  Evaluate --> ReviewEvidence
  Evaluate --> CompareAlternatives
  Reconsider --> ReviseMethods
  Reconsider --> ReviseScope
```

These are capabilities. Governance and critical interrogation can intervene across the entire investigation.

## 7. Logical architecture

```mermaid
flowchart LR
  UI[CLI / API / workspace] --> O[Inquiry orchestration]
  O --> K[Kernel and state contracts]
  O --> E[Execution registry]
  O --> Q[Evaluation and review]
  C[Edition catalog] --> K
  E --> A[Analytical engines]
  A --> T[Computational tools]
  A --> M[AI adapters]
  Q --> K
  K --> P[Persistence ports]
  P --> DB[(Events and snapshots)]
```

The kernel defines contracts and validation. The orchestrator schedules and records choices. Executors receive scoped inputs and produce candidate results. Evaluators assess evidence, logic, concepts, causal mechanisms, level changes, feasibility, values, completeness, uncertainty, and choice of method. Policy determines which assessments can block acceptance and which require review. At each handoff, compare the scope and warrant the result establishes with the receiving operation’s needs. Retain qualifications or surface the shortfall as a new issue (CTPBOK §10, p. 570).

## 8. Information architecture

Use JSON for interchange and schema validation, with YAML as an optional authoring form compiled into JSON. Keep canonical records in relational storage for transactions and referential integrity. Store large evidence objects separately with integrity digests and access policies. Provide graph projections for dependencies and lineage. RDF/OWL exports can support vocabulary interoperability and open-world inference. Keep closed-world acceptance checks in the application contract. Search indexes and graph projections can be rebuilt from canonical records.

```mermaid
erDiagram
  EDITION ||--o{ OPERATION_SPEC : defines
  INQUIRY ||--o{ BRANCH : contains
  BRANCH ||--o{ EVENT : records
  OPERATION_SPEC ||--o{ RUN : governs
  RUN ||--o{ EVENT : proposes
  CLAIM ||--o{ SUPPORT : receives
  EVIDENCE ||--o{ SUPPORT : supplies
```

## 9. Behavioral architecture

```mermaid
sequenceDiagram
  Analyst->>Controller: Submit question and evidence
  Controller->>Kernel: Read scoped snapshot and open issues
  Controller->>Executor: Run eligible contract against snapshot
  Executor-->>Controller: Return result and proposed changes
  Controller->>Reviewer: Request decision when gate applies
  Reviewer-->>Controller: Record authorization and reasons
  Controller->>Kernel: Validate and append events at expected revision
```

```mermaid
stateDiagram-v2
  [*] --> Open
  Open --> Reviewing: candidate closure
  Reviewing --> Open: deficiencies identified
  Reviewing --> ProvisionallyClosed: authorized
  ProvisionallyClosed --> Open: reconsideration trigger
  Open --> Suspended: budget or prerequisite blocks execution
  Suspended --> Open: resources or prerequisites restored
```

The sequence shows one execution and acceptance path. Multiple runs can read the same snapshot. The state machine describes inquiry lifecycle. Individual branches and executions have separate lifecycles.

## 10. Intellectual operation architecture

An OperationSpec holds ID, semantic version, edition, domain and component IDs, definition, purpose, input and output schemas, applicability, preconditions, postconditions, allowed execution kinds, tools and techniques, dependencies, limits, quality checks, failure conditions, reconsideration triggers and source locators. Field-level provenance distinguishes source content, interpretation, engineering policy, and unspecified fields. Dependencies distinguish prerequisites, suggested companions, and invalidation relationships. Cyclic recommendations are legal. Cyclic hard prerequisites require a catalog error or a declared composite with bounded iteration.

Executors can be deterministic, symbolic, numerical, graph-based, model-mediated, human-mediated, hybrid or composite. Their common result envelope identifies status, outputs, proposed events, limitations, resource use and provenance. Deterministic results retain assumptions and tool versions. Numerical outputs record error bounds where meaningful. Model outputs retain provider and model identifiers, prompt template and sampling metadata when permitted, and require corroboration where treated as evidence. Human results record author and reasons. Composite runs preserve child receipts and declare partial-failure behavior. Statuses distinguish succeeded, inapplicable, blocked, failed and awaiting review.

## 11. Inquiry state architecture

Use append-only semantic events and periodic snapshots. Competing claims coexist within contextual branches. Supersession records both the old and new stance. Evidence updates follow dependency edges to mark affected conclusions for review. Branch merges use a common ancestor and explicit decisions for conflicting scope, claims or criteria. Merging preserves both authorship trails. Undo appends a compensating event. Corrections and retention-related redactions carry their own audit records. A stale revision rejects a proposed write and triggers revalidation. Idempotency keys cover accepted runs and protect retries. Replay reads recorded results, avoiding fresh calls to nondeterministic services.

## 12. Meta-methodological control

Select an issue by asking which plausible answers would change the explanation, set of options or action (CTPBOK §8.1.1). Record the expected consequence of each answer and the premises set aside. Then consider reducibility, analytical burden and reviewer priorities. Filter candidates by applicability, dependencies, permission and budget. Use a partial ordering over expected contribution, time, cost, and burden of review. Present incomparable choices to a reviewer or explore both within budget. Record the choice, deferred options and reasons. A repeated failure triggers method switching or explicit escalation. Expansion of subquestions consumes the parent budget. Detect loops by comparing issue, relevant state fingerprint and attempted method. Closure requires the narrowest warranted conclusion, the strongest remaining objection, outstanding obligations, and reopening criteria with authority and scope (CTPBOK §8.4 and §10.10).

```mermaid
flowchart TD
  S[Read inquiry state] --> I[Identify consequential issue]
  I --> F[Filter applicable methods]
  F --> C{Eligible method within budget?}
  C -->|Yes| E[Execute or delegate]
  E --> V[Evaluate and review]
  V --> U[Commit approved changes]
  U --> S
  C -->|No| H[Request judgment, suspend or propose closure]
```

Rules make eligibility auditable. State machines specify lifecycle. Graphs support dependency analysis. A blackboard supports concurrent findings. Planning helps with prerequisite chains and must replan when findings change. Behavior trees help with local recovery but can harden defaults into fixed paths. Agents offer specialization with coordination costs. LLM suggestions can widen candidate search and require independent gating. The proposed controller combines rules, a versioned blackboard, lifecycle states, and bounded planning.

## 13. Analytical engine specifications

Actuality and Possibility share a versioned configuration graph with entity identity, typed directed links, time, boundary, parameter domains and contextual claims. Actuality adds observation, history, mechanism and material-condition analysis. Possibility generates variants under explicit assumptions, tests constraints, evaluates viability across scenarios and proposes transformation pathways. Functional equivalence is relative to declared functions, thresholds, conditions and tolerances. A feasible solver assignment establishes feasibility within the modeled constraints. Material feasibility and implementation viability require separate evidence checks. A realized alternative becomes a new actual configuration only after observation and review.

Each claim has a modal context, such as observed baseline, stipulated counterfactual or projected intervention. It also declares its relevant whole, part and level. Relative wholes can overlap. Nested frames can represent a neighborhood within a distribution network. Cross-level inferences require a mechanism or aggregation rule with documented limits. Emergent behavior can be stated as a claim supported by an observed pattern or model result. An operation can move between contexts or compare several contexts in one run.

Use domain associations for discovery and coverage. Foundation and governance map to catalog and policies. Constitution maps to context and framing. Actuality and possibility map to configuration services. Critical interrogation and judgment map to reusable review operations. Practical transformation maps to transition and monitoring contracts. Meta-methodological integration maps to the controller and reconsideration hooks. These capabilities can share executors.

## 14. Interface architecture

Expose catalog search, inquiry creation, evidence registration, issue listing, operation proposal, run status, review, branch comparison and audit export via a CLI and later a versioned HTTP API. Mutations accept an expected revision and idempotency key. Review interfaces display sources, disputes, limitations, policy decisions and state differences. Long-running work returns a job ID. Use role-scoped permissions and job-specific evidence access. Provide adapter contracts for graph algorithms, mathematical modeling, symbolic reasoning, statistics, constraint solving, optimization, simulation, causal inference, retrieval, semantics, multi-objective evaluation and multi-agent modeling. Each adapter declares versions, capabilities, limits, timeouts and result semantics.

## 15. Formal computational models

Let S(b,r) be a projection of events visible on branch b at revision r. For pinned operation o and context c, evaluate applicability A(o,S,c) in {eligible, ineligible, unknown}. Unknown may itself open a prerequisite issue. Invocation run(o, select(S), c) produces a receipt and proposed patch P. commit(b,r,P) succeeds only if the expected revision matches and invariants and authorization pass. Composition o₂ ∘ o₁ requires compatible outputs and inputs plus applicable context. Each step retains its own receipt.

A configuration G=(V,E,θ,F) has entities, typed relations, parameters and frame F. A finite candidate space can be defined by admissible graph edits and parameter ranges. For each constraint Cᵢ(G), record pass, fail or unknown plus the test conditions. A transformation τ maps a baseline to a candidate and records prerequisites, intermediate states, action owners and reversibility. Rank eligible alternatives by Pareto dominance on comparable declared objectives, leaving incomparable alternatives for judgment. Store uncertainty as scoped issues, optional intervals or distributions when justified, and evidential relations. Shared evidence creates dependencies between evaluations. Interpretive adequacy, contested values and purposes, or material conditions outside the model require explicit contextual judgment.

## 16. Architectural alternatives and trade-offs

| Alternative | Fidelity and epistemic limits | Engineering trade-offs |
|---|---|---|
| Knowledge-base-centered | Good source fidelity and retrieval. Weak endogenous revision | Straightforward to maintain and scale for read-heavy use. Needs execution and state services |
| LLM-centered | Flexible interpretation. Weak guarantees for provenance and reproducible selection | Fast to prototype. Variable cost and reliability. Behavior changes across models |
| Deterministic computational | Strong repeatability for formal domains. Limited interpretive and normative coverage | Predictable verification and deployment. High effort to encode heterogeneous tasks |
| Knowledge-graph-centered | Strong relational explanation and lineage. Semantics require careful contextual scoping | Extensible querying. Transaction and schema evolution complexity |
| Multi-agent | Supports parallel perspectives. Requires controls for duplicate or contradictory work | Flexible specialization. Cost and coordination rise with agent count |
| Hybrid neuro-symbolic | Combines interpretation and formal checks. Needs clear epistemic boundaries | Strong potential for validated structured outputs. Integration and model drift add maintenance |
| Modular kernel | Explicit evidence, uncertainty and revision across methods | Higher initial contract design cost. Supports incremental adapters and independent testing |

## 17. Architecture decision records

- **ADR 1** adopts a modular kernel with a hybrid controller. Replay, provenance, and executor substitution justify the contract overhead. Revisit if representative methods repeatedly require changes to the state schema.
- **ADR 2** adopts relational event storage and derived graph projections. Transactional acceptance and portable audit history drive this decision. Revisit if cross-branch lineage workloads breach measured latency targets.
- **ADR 3** adopts a shared configuration model with modal contexts. This makes comparison and transformation explicit. Revisit if actual and possible configurations require irreconcilable identity semantics.
- **ADR 4** makes closure and consequential judgment subject to human authorization. Track review latency and clarify delegation policy during pilots.

## 18. Python implementation architecture

The package names and layout below are candidate engineering choices, not currently implemented modules. The [repository layout decision](../decisions/0005-repository-organization.md) proposes a consolidated `src/noesis/` namespace; the MEAP may begin as a smaller standalone slice.

Use Python 3.12 as a provisional baseline. Keep kernel records and ports in standard-library dataclasses and typing protocols, with Pydantic considered at input boundaries for schema export and validation. SQLite supports an initial single-machine deployment. Evaluate PostgreSQL for concurrent clients and transaction isolation. Consider NetworkX for bounded in-memory graphs, OR-Tools for constrained search and RDFLib for exchange. Add each dependency when measured use warrants it. Package with pyproject.toml, a locked development environment, pytest and optional Hypothesis. Version operation definitions, schemas, adapters and application separately.

The repository MEAP realization should follow the package and maturity boundaries in the [MEAP specification](meap-specification.md#11-repository-architecture). The illustrative worked example is a local architecture exercise; it does not elevate the repository’s implementation maturity until executable package and tests exist.

```mermaid
classDiagram
  class OperationSpec
  class Snapshot
  class ExecutionContext
  class Executor
  class OperationResult
  class ProposedEvent
  Executor --> OperationSpec
  Executor --> Snapshot
  Executor --> ExecutionContext
  Executor --> OperationResult
  OperationResult *-- ProposedEvent
```

Illustrative object state: inquiry Q1 has branch B1 at revision 8, housing claim C1 scoped to neighborhood N1 and support E1. Alternative A1 shares baseline configuration G1 but carries counterfactual frame F2. Run R1 proposes opening an issue about C1 after E2 challenges E1.

```python
class Executor(Protocol):
    def execute(self, spec: OperationSpec, inputs: OperationInputs,
                context: ExecutionContext) -> OperationResult: ...

class StateStore(Protocol):
    def load(self, branch: BranchId, revision: int) -> Snapshot: ...
    def append(self, branch: BranchId, expected_revision: int,
               events: tuple[ProposedEvent, ...], key: str) -> int: ...
```

Packages: kernel contains records and ports; catalog loads edition data; orchestration depends on kernel and catalog; engines and adapters implement execution ports; persistence implements storage; application wires implementations and exposes CLI/API. The local deployment runs a CLI, SQLite and an evidence directory. A later service deployment separates API, isolated workers, relational database and object store. Data flows from evidence registration through immutable source records to claims, execution, reviewed decisions and an export. Restrict sensitive evidence access and isolate external tool execution from canonical writes.

## 19. Verification and validation

| Level | Verification and acceptance |
|---|---|
| Unit and property | Validate schemas and lifecycle rules. Generate event sequences and prove snapshot replay equivalence by comparison. Reject stale revisions and preserve both sides of a conflicted merge |
| Integration | Exercise catalog import, tool timeouts, duplicate requests, recovery after commit interruption, disabled adapters, and exports with evidence links |
| System | Introduce contrary evidence after closure, verify affected judgments are reopened, and confirm the audit export explains the decision |
| Methodological fidelity | Review source locators and semantic mappings with domain reviewers. Check modal frame changes, cross-level claims, and legitimate alternative operation sequences |
| Empirical effectiveness | Use blinded expert review and cases with known evidence. Compare against analyst-only and retrieval-only workflows. Measure analytical accuracy, contradiction handling, uncertainty preservation and review effort |
| Resources | Measure latency, storage, tool calls and review time per scenario. Confirm budget exhaustion produces suspension with resumable state |

## 20. Incremental development roadmap

| Increment | Scope and deliverable | Dependencies and risks | Gate and verification |
|---|---|---|---|
| 0 | Review a representative source-linked operation sample from the extracted edition catalog; finalize the MEAP slice and acceptance claims | Reviewer availability. Risk of overinterpreting ambiguous passages | Reviewer accepts mappings, unresolved fields are explicitly tagged, and the MEAP scope and evidence limits are approved |
| 1 | Realize the NOESIS MEAP locally with evidence registration, scoped claim review, issue selection, authority-controlled closure, and reopening. Use source-linked contracts for 8.1.1, 2.4.2 and 8.4.2, with 8.1.2 for method switching | Stable schema and scenario fixtures. Risk of overfitting operations | Replay a complete inquiry. Demonstrate a branch, contradiction, human judgment and reconsideration. Pass the MEAP Definition of Done for the exercised slice |
| 2 | Add configuration comparison, constraint checking, and transformation proposals | Shared configuration semantics. Risk of treating model feasibility as material feasibility | Independent checks reproduce formal outputs and preserve unknown viability |
| 3 | Add external adapters, parallel scheduling, API and review workspace | Data controls, branch semantics and stable ports. Risk of nondeterminism and stale changes | Exercise interrupted runs, two concurrent writers and reproducible export |
| 4 | Expand edition coverage in reviewed batches | Validated abstractions and curation capacity | Audit coverage, run scenario suites and document method-specific limitations before each batch |

## 21. Requirements traceability matrix

The catalog contains eight domains, 64 components and 143 operations matched against the full entries and the quick reference. The [source-derived matrix](../foundations/reference-traceability.md#source-derived-requirements-and-tests) identifies edition locators for the main architectural requirements. For each catalog row, retain edition ID, stable item ID, locator, source field, requirement, implemented contract, validation fixture, reviewer and disposition. Do not invent missing definitions, dependencies or locators.

| ID | Basis in supplied brief | Architecture | Verification |
|---|---|---|---|
| R1 | §§2,7 edition extraction and operation specification | Catalog and field-level source attribution | Import counts, locator coverage and reviewer sampling |
| R2 | §§8–9 adaptive selection | Applicability gates and controller | Change uncertainty and confirm eligible operations change |
| R3 | §§6.8,7 provenance | Run receipts and events | Reconstruct evidence-to-judgment lineage |
| R4 | §§8–9 state and reconsideration | Branches, issues and review | Contrary evidence, merge and closure tests |
| R5 | §10 transversal dimensions | Modal and constitutive contexts | Frame-aware comparison and cross-level inference tests |
| R6 | §11 Actuality and Possibility | Shared configuration model | Compare actual baseline, alternative and transformation |
| R7 | §§3,6.7,19 oversight | Role-gated judgments | Unauthorized acceptance blocked. Review reasons preserved |
| R8 | §§9,12 plural evaluation | Partial ordering and documented dissent | Keep incomparable methods or alternatives visible |
| E1 | Engineering extension | Optimistic concurrency and idempotency | Simultaneous acceptance and retry tests |
| E2 | Engineering extension | Versioned events and derived graphs | Replay after schema migration and rebuild projection |

## 22. Technical risks and open questions

Catalog curators need agreement on granularity and operation identity across editions. Revision propagation can overwhelm reviewers if dependencies are too broad. Evidence with restricted retention can limit reproducibility. Conflicting values require governance over who may close an inquiry. Model drift limits rerun equivalence. Configuration identity across historical, hypothetical, and transformed states needs pilot evidence. Track each risk through increment gates and keep dissent and rejected models available for review.

## 23. Glossary

**NOESIS** is the Cognitive Orchestration System: infrastructure for coordinating, executing, evaluating, and governing intellectual work. **CTPBOK** is Critical Technical Pluralism Body of Knowledge, the methodological foundation used by NOESIS. **MEAP** is the Minimum Executable Architectural Prototype: a bounded realization used to test selected architectural responsibilities and contracts.

**Applicability** describes whether a method can address an issue within the current context. **Frame** specifies scope, time, level and assumptions. **Receipt** records execution and its declared conditions. **Provisional closure** is a reviewed decision to suspend investigation with explicit reopening conditions. **Constitutive context** relates entities and claims to a specified whole and its parts. **Modal context** identifies how a claim relates to actuality or possibility. **Provenance** links evidence, revisions, methods, authors and decisions across the inquiry.
