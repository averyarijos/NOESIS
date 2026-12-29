# Minimum Executable Architectural Prototype specification

**Status:** Proposed architectural baseline, version 0.1. Implementation approval and empirical validation are separate milestones.

## 1. Executive summary

A Minimum Executable Architectural Prototype (MEAP) is a runnable realization of selected architectural responsibilities and contracts. It demonstrates how components exchange information, coordinate decisions, change state, handle failures, and expose their behavior. Some mechanisms can be simulations. Their outputs carry explicit labels and limits so that architectural evidence remains distinguishable from evidence of functional effectiveness.

For this repository, the first slice should register a scoped conclusion, select a decision-sensitive issue from supplied candidate assessments, record provisional closure under explicit authority, and reopen the issue when a matching evidence event arrives. The slice should demonstrate an irrelevant event and a rejected write as well as the successful path. One local Python process, explicit composition, a typed in-memory state port, and a deterministic fixture are sufficient. The document is the current deliverable. The Definition of Done in §15 applies to a future executable realization.

### 1.1 Contents

1. [Executive summary](#1-executive-summary)
2. [Scope and repository assessment](#2-scope-and-repository-assessment)
3. [Conceptual foundations](#3-conceptual-foundations)
4. [Architectural principles](#4-architectural-principles)
5. [Architectural views](#5-architectural-views)
6. [Component reference architecture](#6-component-reference-architecture)
7. [Architectural metamodel](#7-architectural-metamodel)
8. [Component maturity](#8-component-maturity)
9. [Realization techniques](#9-realization-techniques)
10. [Execution architecture](#10-execution-architecture)
11. [Repository architecture](#11-repository-architecture)
12. [Development lifecycle](#12-development-lifecycle)
13. [Verification and validation](#13-verification-and-validation)
14. [Progressive elaboration](#14-progressive-elaboration)
15. [Definition of Done](#15-definition-of-done)
16. [Risks and anti-patterns](#16-risks-and-anti-patterns)
17. [Worked Python example](#17-worked-python-example)
18. [Glossary](#18-glossary)
19. [Open decisions and limitations](#19-open-decisions-and-limitations)
20. [Version history](#20-version-history)

## 2. Scope and repository assessment

### 2.1 Applicability

Use a MEAP when it matters whether proposed component boundaries and handoffs work together and complete mechanisms are unavailable, expensive, or still under investigation. Select a slice by its ability to distinguish competing architectures or expose a consequential failure. A thin demonstration may suffice for a stable local utility. Distributed behavior requires additional views and an execution environment capable of exhibiting the relevant failures.

### 2.2 Observed baseline

| Artifact | Observed content | Implication |
|---|---|---|
| [README.md (original guide)](../foundations/design-baseline.md) | Design-stage navigation and catalog lookup | Preserve the documentation-first repository and existing entry points |
| [architecture.md](system-architecture.md) | Requirements, ontology, event-oriented state design, operation adapters, branch and revision semantics, Python plan | Reuse the kernel and executor boundaries and document prototype reductions |
| [reference-traceability.md](../foundations/reference-traceability.md) | Edition locators, domain counts and candidate first operations | Preserve method IDs and source qualifiers |
| [method-catalog.json](../../method-catalog.json) | Edition metadata, 8 domains, 64 components, 143 operations and source fields | Use as read-only design input. Numeric mentions require interpretation before becoming executable edges |

At the time of this specification, the tracked baseline contained no package, runtime entry point, automated suite, dependency manifest, or deployment configuration. Repository preparation subsequently extracted the worked example and added artifact checks; the runtime package remains unimplemented. Architecture decisions for a modular kernel, relational event storage, shared configurations and human review are documented proposals. The local slice explores a subset through an in-memory mechanism. Durable replay, branch merging, production permissions and full catalog execution remain later decisions or increments.

### 2.3 Methodological source and implications

Directly consulted Avery Rijos, *The CTP Body of Knowledge*, Reference Edition v2.0, supplied PDF. Page numbers below are printed pages. MEAP terminology, maturity levels, interfaces, and gates are engineering proposals.

| Source | Methodological implication | MEAP application |
|---|---|---|
| §3.1.1–2, pp. 159, 161 | Explain how relations constitute a whole and test reconstruction | Model dependency direction and vary an adapter or handoff. Check the resulting system behavior |
| §3.2.1–2, pp. 166, 168 | Separate intended purpose, actual contribution, beneficiaries and necessity | Document each responsibility, observe its contribution, and test whether removal breaks a declared scenario |
| §5.5.1–2, pp. 320, 322 | Specify what crosses a boundary, who verifies it, and who absorbs exceptions | Name producer, consumer, acceptance checks and failure owner for each handoff |
| §5.6.1–2, pp. 327, 329 | Identify the conditions that limit an alternative and the evidence that could alter them | Separate a logically coherent design from one feasible under resource, authorization, and operating constraints |
| §6.3.1, p. 361 | Distinguish ends from indicators | Treat a passing fixture as evidence about a particular contract path. Validate usefulness separately |
| §8.1.1–2, pp. 470, 472 | Choose work by its effect on a consequential unknown and revisit the approach | Prioritize architectural experiments by decisions they can change. Replace a fixture when it ceases to discriminate alternatives |
| §8.4.1–2, pp. 491, 493 | Scope conclusions and state reopening conditions | Constrain acceptance claims to exercised scenarios and record when to revisit an ADR |
| §8.9.3, p. 537 | Test incremental contribution and cost | Compare a MEAP review with a documentation-only review and record defects surfaced, time, and false confidence |

The source distinguishes actuality from possibility and totality from particularity on pp. 27–29. A passing actual local run supports claims about that configuration. Proposed deployment conditions remain possibilities. A component’s successful call supports a local claim. System behavior also depends on composition, ordering and shared constraints.

## 3. Conceptual foundations

### 3.1 Controlled terminology

| Term | Meaning in this specification |
|---|---|
| System | A bounded whole of interacting elements organized for a purpose in an environment |
| Architecture | Consequential decisions about the system’s elements, relations, and principles of organization and evolution |
| Structure | Arrangement of constituents and their relationships at a stated level |
| Function | Intended contribution or responsibility within a system |
| Behavior | Observable response or trajectory under given stimuli and conditions |
| Mechanism | Processes and interactions that produce a behavior |
| Implementation | Concrete artifacts realizing a specification in a technology |
| Component | Unit of architectural responsibility with a boundary and identifiable contracts |
| Module | Language-level unit that groups declarations and controls visibility |
| Package | Named grouping of modules or distributable unit, as identified in context |
| Interface | Exposed interaction surface through which parties exchange data or signals |
| Contract | Obligations governing a surface, including types, timing, preconditions, postconditions, errors and effects |
| Entity | Domain referent with identity across changes |
| Object | Runtime instance carrying identity, value, state or behavior |
| Class | Language construct describing a family of objects and available behavior |
| Operation | Discrete invocation with inputs and an observable result or effect |
| Relationship | Typed association between model elements |
| Dependency | Directed relationship in which one element requires another’s capability or conditions |
| State | Information relevant to future transitions at a particular point |
| Event | Immutable record of an occurrence accepted within a declared boundary |
| Input / output | Material received / produced at a named interaction boundary |
| Constraint | Condition that restricts acceptable designs, values, or transitions |
| Parameter | Variable that qualifies an invocation or configuration |
| Configuration | Selected components, bindings and parameter values for a context |
| Capability | Ability to produce an outcome under stated conditions |
| Abstraction | Selective model that retains distinctions relevant to a purpose |
| Realization | Mapping from a specification to concrete mechanisms and artifacts |
| Architectural fidelity | Degree to which an execution represents the specified boundaries, contracts, dependencies and observable behaviors in scope |
| Functional fidelity | Degree to which mechanisms and results represent substantive domain work under relevant conditions |

A function can be realized by several operations. A component may own several functions, and a function may span components through explicit handoffs. A module can host several components. Neither a module division nor a class hierarchy establishes a meaningful architectural boundary by itself. A contract connects specification to realization by defining the observable behavior that any acceptable implementation must support.

### 3.2 Related artifacts

| Artifact | Primary evidence or purpose | Relationship to a MEAP |
|---|---|---|
| Conceptual architecture | Purpose, actors, capabilities and abstractions | Supplies the scope and responsibilities to exercise |
| Logical architecture | Interfaces and collaborations independent of placement | Supplies candidate contracts |
| Physical architecture | Allocation to processes, machines, networks and storage | Supplies environment constraints where they matter |
| Architectural scaffolding | Skeleton modules, signatures and wiring placeholders | Becomes executable architecture when meaningful interactions and outcomes are exercised |
| Proof of concept | Evidence on a constrained feasibility question | May validate one mechanism used by the MEAP |
| Walking skeleton | Thin end-to-end integration | Can realize the first MEAP scenario when contracts and evidence match its purpose |
| Software simulation | Behavior generated under modeled conditions | Can supply limited mechanisms with declared assumptions |
| Functional prototype | Evidence about substantive functions or user behavior | Adds domain fidelity beyond integration |
| Minimum viable product | A usable product tested for value with its intended users | Requires product, operational and usability evidence |
| Production software | Service under real constraints and operational obligations | Requires support, reliability, security and domain validation |

MEAP is a methodology proposed here. Its unit of evidence is a specified architectural claim exercised under a recorded configuration.

## 4. Architectural principles

| Principle | Definition and rationale | Practice | Limitation or check |
|---|---|---|---|
| Architecture before complete mechanisms | Explore consequential boundaries while change is cheap | Run a slice with fixtures before building sophisticated engines | Investigate mechanisms early where they determine feasible boundaries |
| Function and mechanism | Separate contribution from how it is produced | Define selection output and use a fixture strategy initially | Mechanism limits still belong in the contract |
| Specification and realization | Separate obligations from concrete artifacts | Test multiple implementations through one port | Revise the contract when assumptions prove false |
| Explicit responsibilities | Assign ownership of decisions and effects | Kernel owns transition invariants. Controller owns coordination | Shared outcomes still need named handoffs |
| Explicit contracts | Specify data, errors and effects at boundaries | Define missing, stale and valid input cases | Types alone cannot express warrant |
| Modularity and composability | Join coherent parts through compatible seams | Compose selector, store and trace sink in the entry point | A syntactic fit may hide incompatible semantics |
| Loose coupling and high cohesion | Minimize shared assumptions and group work that changes together | Pass immutable values and keep CLI parsing outside policy | Extra interfaces can add cost without reducing coupling |
| Dependency management | Make required capabilities and direction inspectable | Kernel defines ports. Composition root binds implementations | Runtime plugins need separate compatibility checks |
| Substitutability | Preserve contract guarantees across replacements | Run the same provider tests against a fake and its successor | Record differences in fidelity and timing |
| Separation of concerns | Isolate different reasons to change | Keep human authorization independent of fixture selection | Splitting a cohesive domain rule across layers obscures it |
| Observable execution | Expose relevant order, decisions and failures | Emit scoped trace records with correlation and revision | Bound trace size and sensitive content |
| Progressive elaboration | Increase fidelity in small measurable increments | Replace a single fixture and compare behavior | Compatibility is revisable when evidence changes the design |
| Traceability | Connect need, source, decision and verification evidence | Maintain stable IDs and a scenario matrix | Record confidence and scope, especially for inferred links |
| Testability and verifiability | Make architectural claims falsifiable | Test stale writes, invalid contracts, adapter substitution and successful flow | Passing tests cover only exercised criteria |
| Implementation independence | Keep changeable providers outside domain rules | Use structural Python protocols at external seams | Platform obligations can legitimately shape contracts |
| Constitutive revisability | Reconsider element identity, boundaries and relations | Reopen ADRs when scope or mechanism changes invalidate assumptions | Migration and compatibility need explicit ownership |
| Proportional complexity | Use architectural structure where it changes a decision or reduces risk | Start in one process with three modules | Defer costly seams until expected variation is demonstrated |

## 5. Architectural views

Update the views touched by a contract change. A single artifact can answer several views. The `In → out` column describes modeling inputs and deliverables. The gate defines minimum completeness.

| View and purpose | Scope, constituents and relations | In → out and technique | Minimum gate and related views |
|---|---|---|---|
| System context and boundary | Actors, system, external sources, responsibilities | Purpose and actors → context diagram and trust boundary | Every external interaction has an owner. Links to deployment and interfaces |
| Domain and meaning | Inquiry, evidence, issue, judgment and scoped associations | Edition and scenario → vocabulary and domain class view | Example data can be interpreted without code. Links to information and state |
| Structural composition | Kernel, controller, port and adapters with containment | Responsibilities → component diagram | Each component has a parent or system assignment. Links to dependency |
| Functional contribution | Capabilities, functions and allocations | Requirements and domain → function tree and allocation matrix | Each in-scope function has an owner and outcome. Links to verification |
| Behavioral collaboration | Actors, action ordering and error branches | Scenarios and contracts → sequence and activity diagrams | Success and material failure paths are bounded. Links to execution and state |
| Information semantics | Record identity, shape, scope, lineage and transfer | Domain and contracts → field dictionary and flow model | Each consumed field has a producer and a validation rule. Links to interface |
| Interface obligations | Commands, ports, responses, failures and guards | Responsibilities and data → contract table and signatures | Every crossed boundary includes error behavior. Links to behavior and verification |
| Dependency direction | Required capabilities, bindings and acyclic module imports | Structure and configuration → dependency graph | Startup checks required bindings. Import direction is inspectable. Links to configuration |
| State consistency | Revisions, invariants, lifecycle and transitions | Domain and behaviors → state chart and transition table | Every mutation has a guard and observable result. Links to execution and information |
| Execution continuity | Bootstrap, dispatch, integration and cleanup in one run | Behavioral paths and bindings → runnable scenario and traces | One scenario reaches a meaningful terminal outcome. Links to deployment and verification |
| Configuration variability | Profiles, supported parameters, defaults, bindings | Deployment conditions and alternatives → settings table and composition root | Valid and invalid configurations have defined outcomes. Links to dependency |
| Verification evidence | Claims, probes, expected outcomes, evidence | Requirements and contracts → test matrix and run record | Required claims map to a falsifiable check. Links to all views |
| Deployment allocation | Local process, trust boundary and resource ownership | Execution and constraints → process allocation diagram | Runtime, network assumptions and state lifetime are explicit. Links to context |
| Evolution and revision | Versions, maturity, substitutions and decision triggers | Observations and alternatives → ADRs and maturity matrix | Each substantial deferral has an owner or review role and trigger. Links to structure and verification |

```mermaid
flowchart LR
    Analyst --> CLI[Local entry point]
    Fixture[Scenario or input record] --> CLI
    CLI --> Controller
    Controller --> Policy[Selection and transition contracts]
    Controller --> Store[State port]
    Controller --> Trace[Trace port]
    Store --> Memory[In-memory realization]
    Policy --> Stub[Fixture selector]
    Trace --> Export[Local execution record]
```

The local process contains all executable boxes. The actor and input files are outside the process. The selector may be replaced without changing the controller’s orchestration responsibility.

## 6. Component reference architecture

**Mandatory** responsibilities apply to every accepted slice. **Conditional** responsibilities apply where the stated condition holds. **Optional** mechanisms require an architectural question that justifies their inclusion. One module can satisfy several specifications. In each row, “evolution” describes a possible extension and requires evidence before adoption.

### 6.1 Entry point (mandatory)

| Field | Specification |
|---|---|
| Definition and purpose | Invocation boundary and composition root, responsible for a repeatable run |
| Responsibilities and structure | Parse input, validate configuration, wire ports, run controller, emit outcome. Function or thin command module |
| Inputs, outputs and state | Scenario and settings → outcome, exit status and trace. Holds invocation-local bindings |
| Interfaces and dependencies | Command/function call. Depends on controller and selected adapters |
| Behavior and constraints | Reject invalid input before mutation. No hidden network calls or mutable global bindings |
| Minimum realization and alternatives | `main()` with a deterministic scenario. File-backed command or scripted entry when justified |
| Verification and failures | Run from documented directory. Bad settings return a nonzero exit. Missing bindings fail before execution |
| Evolution | Reuse the composition and application services behind a CLI or API |

### 6.2 Domain model (mandatory)

| Field | Specification |
|---|---|
| Definition and purpose | Scoped vocabulary and invariants representing inquiry |
| Responsibilities and structure | Define evidence, issue, closure, authority and revision. Immutable records and constructors |
| Inputs, outputs and state | Source-bearing values → validated records. Records hold domain state |
| Interfaces and dependencies | Types and validation functions. Standard library in the slice |
| Behavior and constraints | Preserve frame, identity and evidential provenance through transitions |
| Minimum realization and alternatives | Frozen data classes. Validated mapping or richer value objects where semantics warrant them |
| Verification and failures | Test missing source, incompatible scope and illegal state. Reject or capture uncertainty explicitly |
| Evolution | Add hypothesis, alternative and warrant semantics when scenarios require them |

### 6.3 Component model (mandatory)

| Field | Specification |
|---|---|
| Definition and purpose | Inventory and allocation of architectural responsibility |
| Responsibilities and structure | Identify owner, ports and dependencies for each unit. Documentation plus explicit bindings |
| Inputs, outputs and state | Functions and constraints → allocation and component graph. Holds no shared runtime state |
| Interfaces and dependencies | Composition root and typed ports. Depends on functional and structural views |
| Behavior and constraints | Receiver owns contract validation and reports its handling decision |
| Minimum realization and alternatives | Explicit constructor arguments. Registry only when variable discovery is needed |
| Verification and failures | Review ownership and test missing bindings. Detect duplicate responsibility and unreachable components |
| Evolution | Split components where independent change, security or scaling warrants it |

### 6.4 Interface and contract model (mandatory)

| Field | Specification |
|---|---|
| Definition and purpose | Specifies obligations and interoperability at a boundary |
| Responsibilities and structure | Define shapes, scope, ordering, guards, postconditions and failure types. Protocols and contract tables |
| Inputs, outputs and state | Invocation and context → typed result or failure. No independent state |
| Interfaces and dependencies | Selector, store and trace contracts. Depends on domain values |
| Behavior and constraints | Selector must return an eligible issue. Store accepts a single authorized revision transition or rejects it atomically |
| Minimum realization and alternatives | Python protocols with runtime guard checks. Versioned JSON for process boundaries |
| Verification and failures | Run contract probes on each implementation. Reject invalid IDs and stale revision |
| Evolution | Add schema negotiation, idempotency or asynchronous semantics where needed |

### 6.5 Behavioral model (mandatory)

| Field | Specification |
|---|---|
| Definition and purpose | Specifies observable action order and responses |
| Responsibilities and structure | Define success, rejection, no-change and termination. Sequence diagrams and transition rules |
| Inputs, outputs and state | Stimulus and state → result and trace. Lifecycle represented in domain records |
| Interfaces and dependencies | Command results and scenario assertions. Depends on state and contracts |
| Behavior and constraints | An unrelated evidence record can be retained without reopening. Matching evidence triggers review |
| Minimum realization and alternatives | Guarded methods. Transition table when alternatives grow |
| Verification and failures | Exercise legal and illegal paths. Detect completion with missing trace or wrong terminal state |
| Evolution | Model richer branch and review lifecycles independently of executor status |

### 6.6 Orchestration and control (mandatory)

| Field | Specification |
|---|---|
| Definition and purpose | Coordinates eligible work and hands results to state management |
| Responsibilities and structure | Select, validate, close, evaluate trigger and schedule review. Application service |
| Inputs, outputs and state | Commands, current snapshot and service results → transition proposals, outcomes and trace. No authority state outside the store |
| Interfaces and dependencies | Uses injected selector, store and trace. Invoked by entry point |
| Behavior and constraints | Record why selection was possible. Preserve the human closure decision and stop at a bounded scenario boundary |
| Minimum realization and alternatives | Synchronous coordination. Bounded planner or event dispatcher if demand emerges |
| Verification and failures | Substitute selector and check changed behavior. Reject inadmissible selection and stale write |
| Evolution | Add method switching, budgets and branch-aware scheduling |

### 6.7 Information and data (mandatory)

| Field | Specification |
|---|---|
| Definition and purpose | Specifies the structure, interpretation and retention of exchanged records |
| Responsibilities and structure | Field dictionary, lineage, schema validation and serialization. Domain records and boundary mapping |
| Inputs, outputs and state | Scenario values and evidence → typed records and inspectable output. Data lifetime follows store ownership |
| Interfaces and dependencies | Domain types, state and output serialization |
| Behavior and constraints | Keep source, scope and simulated origin attached to outputs |
| Minimum realization and alternatives | Immutable Python values and JSON rendering. Schema-validated interchange at external boundaries |
| Verification and failures | Test required fields and inspect serialized output. Reject unknown scope and missing provenance |
| Evolution | Introduce versioned interchange and separately retained evidence artifacts |

### 6.8 State management (mandatory for stateful slices)

| Field | Specification |
|---|---|
| Definition and purpose | Owns authoritative snapshots and transition guards |
| Responsibilities and structure | Load, commit and compare expected revision. Port and in-memory adapter |
| Inputs, outputs and state | Proposed snapshot and revision → committed snapshot or conflict. Owns current immutable snapshot |
| Interfaces and dependencies | `read()` and `commit(expected, next_state)`. Depends on domain state and transition invariants |
| Behavior and constraints | Rejection leaves state intact. No durability or concurrent writers assumed in first slice |
| Minimum realization and alternatives | In-memory state, with traces separate. Transactional events and projections for durability |
| Verification and failures | Test stale writes, ordering and valid lifecycle changes. Fail on inconsistent revisions |
| Evolution | Validate replay, atomicity, idempotency and migration before claiming durable storage |

### 6.9 Configuration (mandatory)

| Field | Specification |
|---|---|
| Definition and purpose | Explicit set of active bindings, parameters and policy |
| Responsibilities and structure | Declare scope, threshold or trigger and supported profile. Typed fixture and composition root |
| Inputs, outputs and state | Settings → validated profile. Immutable for one run |
| Interfaces and dependencies | Application settings passed to entry point. Depends on supported adapter configuration |
| Behavior and constraints | Report active simulated selector. Refuse unsupported versions or missing settings |
| Minimum realization and alternatives | Named fixture and validated values. File or environment-backed settings when needed |
| Verification and failures | Exercise valid profile and missing or invalid values. Stop before mutation on configuration error |
| Evolution | Add deployment-specific binding and secret references when external services are introduced |

### 6.10 Dependency management (mandatory)

| Field | Specification |
|---|---|
| Definition and purpose | Governs dependency direction and the lifetime of bindings |
| Responsibilities and structure | Keep core independent of adapters. Record required and optional capabilities. Composition root |
| Inputs, outputs and state | Adapter implementations and port requirements → valid bindings. Run-local ownership |
| Interfaces and dependencies | Constructor injection. Imports follow package graph in §11 |
| Behavior and constraints | Resolve required bindings before use. A missing optional adapter is an explicit profile choice |
| Minimum realization and alternatives | Direct construction. Factory for multiple supported profiles |
| Verification and failures | Inspect imports and test replacement. Reject circular imports and global service lookup |
| Evolution | Use explicit adapter discovery only if independently deployed extensions emerge |

### 6.11 Event and communication (conditional for eventful slices)

| Field | Specification |
|---|---|
| Definition and purpose | Represents occurrences and transports information between participants |
| Responsibilities and structure | Type evidence arrivals and append trace records after effects. Synchronous dispatch in this slice |
| Inputs, outputs and state | Evidence occurrence → state change or no reopening. Ordering derives from revision and trace ordinal |
| Interfaces and dependencies | Typed command/event values and handlers. Depends on domain and state contracts |
| Behavior and constraints | Separate external occurrences, accepted state and diagnostic trace. Define duplicate semantics before adding delivery retries |
| Minimum realization and alternatives | Direct typed call. In-process queue or durable broker if delivery conditions demand it |
| Verification and failures | Test order and scope. Report missing event provenance and revision conflict |
| Evolution | Add delivery guarantees, deduplication, replay and dead-letter handling if justified |

### 6.12 Stub and simulation mechanisms (conditional, optional for fully functional slices)

| Field | Specification |
|---|---|
| Definition and purpose | Bounded substitutes that exercise a contract before the substantive mechanism is available |
| Responsibilities and structure | Return deterministic, documented outputs or simulate chosen conditions. Named adapter |
| Inputs, outputs and state | Candidate issues and fixture rules → selected issue with provenance. Fixture holds no independent inquiry state |
| Interfaces and dependencies | Implements selector port. Depends on supplied assessments |
| Behavior and constraints | Label simulated selection. Include contrasting outcomes where behavior matters |
| Minimum realization and alternatives | Rank supplied impacts with deterministic tie-break. Fixture stub or scenario model |
| Verification and failures | Compare outputs across changed inputs and invalid adapter results. Detect constant success hiding error behavior |
| Evolution | Replace with reviewable selection logic and verify analytical quality on domain cases |

### 6.13 Observability and execution tracing (mandatory)

| Field | Specification |
|---|---|
| Definition and purpose | Evidence of component interactions, order and effects |
| Responsibilities and structure | Capture run identifier, action, outcome, revision, adapter kind and relevant record IDs. Trace sink |
| Inputs, outputs and state | Lifecycle observations → ordered trace export. Run-local buffer |
| Interfaces and dependencies | Append trace record and read/export. Uses diagnostic values with stable names |
| Behavior and constraints | Emit a rejection separately from a committed transition. Exclude full evidence payloads from diagnostic traces |
| Minimum realization and alternatives | In-memory ordered records and JSON output. Structured logs or tracing backend later |
| Verification and failures | Assert transition trace order and reason for rejection. Treat incomplete traces as failed observability evidence |
| Evolution | Add correlation across processes, sampling and protected audit retention |

### 6.14 Error and exception handling (mandatory)

| Field | Specification |
|---|---|
| Definition and purpose | Separates invalid input, conflict, unavailable mechanism and unexpected failure |
| Responsibilities and structure | Define error categories, owner, state effects and caller response |
| Inputs, outputs and state | Failure context → typed rejection or terminal error. Committed revision remains authoritative |
| Interfaces and dependencies | Domain exceptions and entry-point exit status. Depends on store and trace |
| Behavior and constraints | Expected rejections carry reason. Unexpected faults propagate to the invocation boundary |
| Minimum realization and alternatives | Typed exceptions. Tagged results when callers need recovery without exceptions |
| Verification and failures | Test stale revision and invalid selector output. Detect partial commit, swallowed fault and false success |
| Evolution | Add retry policies by effect, transaction boundaries, recovery and interruption tests |

### 6.15 Verification and test harness (mandatory)

| Field | Specification |
|---|---|
| Definition and purpose | Executes checks against architecture claims |
| Responsibilities and structure | Construct isolated scenarios, exercise contracts, assert outputs and record results |
| Inputs, outputs and state | Fixtures, requirements and adapters → outcomes and trace assertions. Fresh state per test |
| Interfaces and dependencies | Standard-library runner and application ports |
| Behavior and constraints | Include negative paths and bounded independently inspectable results |
| Minimum realization and alternatives | `unittest` integration checks. Add property or environment tests when behaviors demand them |
| Verification and failures | Deliberately break a guard and check that its test fails. Zero executed tests provide no verification |
| Evolution | Reuse common contract suites across adapter implementations |

### 6.16 Architectural documentation (mandatory)

| Field | Specification |
|---|---|
| Definition and purpose | Versioned record of decisions, obligations and results |
| Responsibilities and structure | Maintain views, maturity, limitations, reproduction instructions and traceability |
| Inputs, outputs and state | Requirements and observations → specification, ADRs and evidence. Git history records revisions |
| Interfaces and dependencies | Stable section and requirement IDs link documents, fixtures and tests |
| Behavior and constraints | Reassess claims after changed assumptions and label proposed elements |
| Minimum realization and alternatives | One specification and existing baseline files. Split by decision lifecycle when editing becomes difficult |
| Verification and failures | Verify links, commands and requirement coverage. Flag stale claims and unspecified boundaries |
| Evolution | Separate maintainer notes, operations documentation and deployment runbooks as those workflows exist |

## 7. Architectural metamodel

### 7.1 Associations and cardinalities

```mermaid
classDiagram
    System "1" *-- "0..*" Subsystem
    System "1" *-- "0..*" Component : direct ownership
    Subsystem "1" *-- "1..*" Component : grouped ownership
    Component "1..*" -- "1..*" Function : allocation
    Function "1..*" -- "0..*" Operation : realization
    Component "1" *-- "0..*" Interface
    Interface "1" *-- "1..*" Contract
    Contract "1..*" --> "0..*" DataEntity
    Contract "1..*" --> "0..*" Constraint
    Contract "1..*" --> "0..*" Operation
    Operation "0..*" --> "0..*" State : reads or proposes
    Operation "0..*" --> "0..*" Event : consumes or emits
    Dependency "0..*" --> "1" Component : consumer
    Dependency "0..*" --> "1" Interface : required port
    Implementation "0..*" --> "1" Component : realizes
    Configuration "0..*" --> "0..*" Implementation : binds
    ExecutionScenario "0..*" --> "1" Configuration
    ExecutionScenario "0..*" --> "1..*" Operation
    VerificationCase "0..*" --> "1..*" ExecutionScenario
    EvidenceArrival --|> Event
```

Direct and grouped ownership are exclusive. Shared use is modeled as dependency rather than composition. State and event relationships describe declared reads and effects, with ordered occurrences captured by an execution record. A scenario may exercise several operations of the same kind. A contract can describe data or behavior even when no implementation is bound.

### 7.2 Attributes and invariants

| Entity | Minimum attributes |
|---|---|
| System / subsystem | Stable ID, purpose, scope, owner and parent when grouped |
| Component / function | ID, responsibility, allocated contributions, maturity and decision reference |
| Operation | ID, input/output types, invocation guard, declared effects and optional edition locator |
| Interface / contract | ID, consumer/provider role, version, obligations, failure types and compatibility policy |
| Data entity / state / event | Type and identity, scope and provenance. State has revision. Event has occurrence ID and order |
| Dependency / constraint | Consumer, required capability, requiredness and compatible version. Constraint has predicate or review criterion |
| Configuration / implementation | Configuration ID and parameter bindings. Implementation ID, component ID, supported contracts, fidelity and version |
| Execution scenario / verification case | Scenario ID, configuration, stimuli and expected effects. Case ID, target claims, oracle, observed outcome and evidence locator |

Invariants include unique IDs within each model namespace, referential integrity, exactly one owning parent per component, acyclic containment, and compatible bindings for every required port on an essential path. Within a configuration, each required single-provider binding resolves to exactly one implementation. Static kernel imports must remain acyclic. Event feedback is permitted when a termination or scheduling bound is explicit. Every accepted state transition preserves identity and increments the revision once. Every accepted architecture claim cites a verification case and its scope.

### 7.3 Illustrative design records

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Dependency:
    consumer: str
    port: str
    required: bool

@dataclass(frozen=True)
class Binding:
    port: str
    implementation: str
    contract_version: str

@dataclass(frozen=True)
class VerificationCase:
    id: str
    scenario_id: str
    requirement_ids: tuple[str, ...]
    expected_observations: tuple[str, ...]
```

These types illustrate an exportable design model. Runtime code may use direct constructors and documentation links until a machine-readable architecture inventory provides value.

## 8. Component maturity

Maturity measures the kind of evidence available for a component in a declared scope. A component can provide a functional storage contract in a local scenario while offering no persistence across runs.

| Level | Definition and artifacts | Entry and implementation | Exit and verification | Limits and transition |
|---|---|---|---|---|
| M0 Declared | Name, purpose, candidate scope | Responsibility discovered. No interface required yet | Reviewer locates owner and intended outcome | Unallocated effects remain unknown. Specify interfaces and limits for M1 |
| M1 Specified | Contract, data, effects, failures and cases | Scope stable enough to review. Design records available | Review testability, provider obligations and rationale | No execution evidence. Add importable structure for M2 |
| M2 Scaffolded | Types, wiring points and explicit placeholders | Reviewed signature and allocation. Skeleton importable | Check imports and make unavailable behavior explicit | Placeholder path may terminate. Add bounded behavior for M3 |
| M3 Simulated | Contract-conforming executable substitute and fixture evidence | Essential path defined. Fixture limitations recorded | Verify representative integration, negative path and simulated output labels | Shows architecture under test conditions. Replace simulated mechanisms and validate outcomes for M4 |
| M4 Functional | Substantive mechanism for declared domain scope | Representative cases and domain oracles available | Verify contracts and validate domain results and performance for stated workload | Operational dependencies may be untested. Add operational evidence for M5 |
| M5 Operational | Maintained capability under declared service obligations | Deployment, reliability, security and support criteria reviewed | Demonstrate monitoring, recovery, rollout and maintenance under intended conditions | Reassess when context, scale or obligations change |

### 8.1 Assessment for this repository

| Responsibility | Tracked baseline | First slice target | Evidence expected |
|---|---|---|---|
| Entry, configuration and wiring | M1 design | M3+ | Local invocation with a declared profile |
| Domain state and transition guards | M1 design | M4 within local scope | Actual validation and version checks |
| Selector for §8.1.1 | M1 design | M3 | Fixture implements a simplified ranking using given assessments |
| Controller and reopening | M1 design | M3+ | Contextual transitions, authority guard and alternate paths |
| In-memory state port | M1 design | M4 within single-run scope | Actual state updates and conflict rejection |
| Durable storage and branch merge | M1 design | M1 in first slice | Requirements and review triggers documented |
| External model adapters | M0–M1 design | M0–M1 in first slice | Boundary and provenance requirements stated |
| Trace and integration harness | M1 design | M4 within local scope | Observable trace and asserted checks |

The Markdown example is executable when extracted. It does not change the maturity of a tracked runtime package. Essential paths generally reach M3 or higher. Lower maturity is acceptable for peripheral work if its absence is visible and the scenario does not silently rely on it.

## 9. Realization techniques

The snippets are independent illustrations unless they explicitly refer to §17. Introduce a technique when a current architectural uncertainty or verification need justifies it.

| Technique | Definition, purpose and use | Illustrative Python | Advantage, limit and elaboration |
|---|---|---|---|
| Abstract class | Nominal contract with enforced abstract operations, useful with shared lifecycle | `SelectionPolicy(ABC)` with the abstract method shown below | Enforces subclass completeness. Inheritance couples implementations. Prefer a protocol when no shared base behavior is needed |
| Protocol / interface | Structural call contract at a substitution seam | `class Store(Protocol): ...` with `read(self) -> Snapshot` as in §17 | Allows independent adapters. Types alone do not verify semantic guarantees. Add contract tests |
| Type definition | Names a data shape or identity | `IssueId = NewType("IssueId", str)` | Separates identities for type checking. Validate strings at runtime |
| Data class | Record with generated construction and equality | `Issue = make_dataclass("Issue", [("id", str)], frozen=True)` | Supports transparent fixtures. Frozen fields can still contain mutable values. Use immutable members |
| Method signature | Declares invocation inputs and response | `def read(self) -> Snapshot: ...` | Gives a concise interface. Document errors and effects separately |
| Placeholder | Explicit unavailable responsibility while scaffolding | `raise NotImplementedError("durable store")` | Makes absence visible. Keep out of accepted essential paths or replace with a supported substitute |
| Stub | Supplies a controlled answer to exercise a caller | `select = lambda issues: issues[0].id` | Repeatable boundary behavior. Cannot assess selection quality. Replace with a domain method |
| Fake | Working simplified implementation, such as a memory store | `records[issue.id] = issue` | Supports real local effects. May differ from production consistency. Run shared contracts |
| Mock | Instrumented double for collaboration checks | `sink = Mock(); sink.emit("open"); sink.emit.assert_called_once_with("open")` | Verifies calls. Can overfit interaction details. Prefer outcome assertions for flexible internals |
| Test double | Substitute family including stubs, fakes and mocks | `controller = Controller(FirstSelector(), memory, trace)` | Isolates mechanisms. Label scope and run real integration once an adapter exists |
| Simulated behavior | Modeled response to state or conditions | `delay = max(0, requests - capacity)` | Explores sensitivities and failure paths. Model assumptions constrain inference. Calibrate or replace |
| Dependency injection | Supplies collaborator from outside consumer | `controller = Controller(selector, store, trace)` | Makes binding visible. Avoid indirection for stable local helpers |
| Adapter | Translates an external contract into a local port | `evidence = Evidence(row["id"], row["zone"], row["kind"], row["source"])` | Contains translation. Can lose semantics. Preserve source fields and test edge cases |
| Factory | Central construction for multiple supported configurations | `store = {"memory": MemoryStore}[profile](initial)` | Localizes variation. Direct construction suffices for one profile |
| Strategy | Interchangeable operation policy | `selected = selector.select(issues)` | Enables policy comparison. Require shared applicability and result obligations |
| In-memory repository | Process-local storage with repository semantics | `store = MemoryStore(Snapshot("north"))` | No external service. Storage lifetime and concurrency claims need a durable test |
| Event simulation | Injects a modeled occurrence | `controller.ingest(Evidence("E2", "north", "maintenance", "fixture"), 3)` | Reproduces event order and scope. Delivery guarantees need a representative transport |
| Deterministic scenario | Fixed inputs and controlled ordering with an oracle | `assert run_demo()[0].revision == 4` | Repeatable. Add boundary and varied-input cases |
| Contract test | Executes common obligations for each adapter | `with self.assertRaises(Conflict): store.commit(-1, candidate)` | Protects substitution. Integration tests still cover composition |
| Integration test | Exercises real collaborations across components | `self.assertEqual(run_demo()[0].status, "open")` | Detects wiring and effect errors. Domain quality needs substantive mechanisms |
| Walking skeleton | Thin scenario crossing essential architectural boundaries | `if __name__ == "__main__": raise SystemExit(main())` calling the §17 scenario | Exposes integration early. Expand by consequential scenarios rather than placeholders |

An abstract selection policy can declare a nominal contract.

```python
from abc import ABC, abstractmethod

class SelectionPolicy(ABC):
    @abstractmethod
    def select(self, issues: tuple["Issue", ...]) -> str:
        raise NotImplementedError
```

## 10. Execution architecture

### 10.1 Bootstrap and lifecycle

1. Load and validate the named local scenario configuration. Resolve actor, scope, permitted trigger and adapter binding.
2. Instantiate immutable domain values, the initial state store, selector and trace sink. Reject missing bindings before processing.
3. Acquire input records and validate shapes, IDs, authority and scope. Preserve evidence origin. The example obtains records from a deterministic scenario.
4. Invoke the selector with candidate issues. Verify the returned issue is eligible before using it. Report that the score came from the fixture.
5. Apply guarded transitions using the expected revision. The store commits exactly one new snapshot per successful command and rejects conflicts.
6. Dispatch evidence arrivals sequentially. Retain accepted evidence. Reopen only if its type and scope match the active trigger. End the first scenario after reopening and inspection.
7. Write result and trace. Expected failures include reason and unchanged revision. Unexpected failure propagates to the invocation boundary and the command returns failure.

Sequential execution is sufficient initially. Conditionals resolve authority, applicability and triggers. Bounded iteration can process a fixture event list. Recursive inquiry can follow a reopened issue with another pass when a step budget and progress rule exist. Event-driven execution can use the same handler behind a delivery adapter after ordering and idempotency are specified. The prototype has no background work.

```mermaid
sequenceDiagram
    participant E as Entry point
    participant C as Controller
    participant P as Fixture selector
    participant S as Revision store
    participant T as Trace sink
    E->>C: Select issue at revision 0
    C->>P: Eligible issues and supplied impacts
    P-->>C: Selected ID
    C->>S: Commit selected issue at revision 1
    C->>T: Selection and simulated origin
    E->>C: Authorized closure at revision 1
    C->>S: Commit scoped closure at revision 2
    E->>C: Unrelated evidence at revision 2
    C->>S: Retain evidence at revision 3
    E->>C: Matching evidence at revision 3
    C->>S: Commit reopening at revision 4
    C->>T: Reopened with evidence ID
    C-->>E: Final snapshot and trace
```

```mermaid
flowchart TD
    Start[Load profile and construct ports] --> Validate{Validate input and revision}
    Validate -->|Reject| Fail[Trace error and preserve committed state]
    Validate -->|Accept| Dispatch[Dispatch command]
    Dispatch --> C{Closed inquiry and matching evidence?}
    C -->|Yes| R[Propose reopening]
    C -->|No| N[Apply declared command effect]
    R --> Commit{Commit expected revision}
    N --> Commit
    Commit -->|Conflict| Fail
    Commit -->|Success| Trace[Emit committed outcome]
    Trace --> End{More fixture input within budget?}
    End -->|Yes| Validate
    End -->|No| Done[Report snapshot and terminate]
```

### 10.2 State and data contracts

| Transition | Guard | Effect |
|---|---|---|
| Select | Open inquiry, nonempty unique candidate IDs, accepted selector result | Selected ID and revision increment |
| Close | Open inquiry, selected issue, authorized actor, scoped conclusion and trigger | Closed status, closure record and increment |
| Ingest unrelated | Unique source-bearing evidence, fresh revision | Append evidence and preserve lifecycle |
| Ingest matching | Same ingestion guards plus closed status, same scope and trigger type | Append evidence, reopen, increment and retain prior closure for audit |
| Reject | Invalid command, unexpected selector result or conflict | Preserve state. Emit rejection at current revision |

Recorded origin for the run is one of example fixture, real local state behavior, or future substantive mechanism. The example has two evidence records from a fixture. The accepted and rejected transitions are actual Python behavior. The simulated selector uses preassigned impact and supplies no independent methodological judgment. A trace is an execution aid with a separate lifetime from authoritative state. The initial slice does not promise atomic trace publication with state.

## 11. Repository architecture

The following trees are original implementation candidates from the design-stage baseline, not the present checkout. See the [repository organization proposal](../decisions/0005-repository-organization.md) and [current layout](../../README.md#repository-layout). Root `method-catalog.json` remains stable for readers; documentation is now organized under `docs/`.

### 11.1 Minimal proposed realization

```text
README.md
architecture.md
reference-traceability.md
method-catalog.json
MEAP-SPECIFICATION.md
ctpbok_meap/
  __init__.py
  __main__.py        # Composition, input and output
  kernel.py         # Domain records, ports and transition guards
  scenario.py       # Controller, fixture and memory adapters initially
tests/
  test_meap.py      # Contract and end-to-end checks
```

Use `python -m ctpbok_meap` and standard-library testing once those files exist. A `pyproject.toml` becomes useful when packaging, version metadata, or dependency declarations are required. A reproducible development lock becomes relevant when third-party dependencies are adopted. Keep the catalog root path compatible for existing readers.

### 11.2 Elaborated candidate

```text
src/ctpbok_meap/
  kernel/           # Domain, events, interfaces, invariants
  application/      # Commands, scheduling, policy and review
  catalog/          # Edition validation and operation mappings
  adapters/         # Store, analytical executor and trace realizations
  cli.py            # Composition and invocation boundary
tests/
  contract/        # Shared adapter obligations
  integration/     # Collaborations and failures
  scenarios/       # Domain fixtures and outcome oracles
docs/decisions/    # ADRs with alternatives and reopening conditions
pyproject.toml
```

Domain and port modules do not import application or adapter modules. Application depends on kernel contracts. Adapters implement those contracts. Composition imports both. Split modules when there are different change patterns, incompatible dependencies, parallel ownership, security isolation, or independent test requirements. Add configuration files where users need supported choices. Introduce a service deployment when a justified client, concurrency or operational requirement outweighs the local model’s simplicity.

## 12. Development lifecycle

Each activity can reopen prior work. Use failures and changes in analytical scope to select the next activity rather than completing all rows as a gate sequence.

| Activity and objective | Inputs and dependencies | Work and technique | Output and completion criterion |
|---|---|---|---|
| 1 Define purpose | Sponsor question, stakeholder needs | Interview, purpose statement, identify beneficiary | Success outcome and consequential unknown accepted |
| 2 Bound scope | Purpose and operating environment | Context diagram and boundary alternatives | Actors, external obligations and deferrals identified |
| 3 Identify requirements | Scope, source and use cases | Write falsifiable requirement and source ID | Priority, rationale and acceptance probe recorded |
| 4 Model domain | Terms, data and expert examples | Examples and counterexamples, identity and scope | Representative scenario can be expressed |
| 5 Decompose functions | Purpose and domain | Contribution mapping, removal test | Each essential output has an accountable contribution |
| 6 Identify components | Function map and change risks | Explore candidate groupings | Boundaries have reasons and alternatives |
| 7 Allocate responsibility | Components and functions | Allocation matrix and ownership review | Every essential function and failure has an owner |
| 8 Specify interfaces | Responsibilities and handoffs | Define port and contract with negative examples | Consumer/provider agree on effects and rejection |
| 9 Model information | Domain, contracts and source formats | Field dictionary, lineage and scope checks | Required data has producer, receiver and validity rule |
| 10 Model dependencies | Interfaces and configuration | Graph imports and capability bindings | No undeclared required dependency on essential paths |
| 11 Model behavior | Contracts, state and scenarios | Sequence, activity and transition models | Paths include terminal behavior and expected failures |
| 12 Scaffold | Reviewed design and planned entry | Importable types and direct wiring | Skeleton exposes intentional unavailability |
| 13 Implement substitutes | Contracts and bounded scenario | Use stubs, fakes or simulation | Substitute outputs labeled and negative behavior represented |
| 14 Integrate | Scaffold and substitutes | Compose and test boundaries | Essential components exchange typed data |
| 15 Run end to end | Integrated slice and fixtures | Invoke entry, capture result and trace | Expected terminal state and observable effects obtained |
| 16 Verify architecture | Requirements and run evidence | Contract tests, import checks, trace inspection | Required probes pass or fail with recorded evidence |
| 17 Validate architecture | Intended use, user and scenario evidence | Review alternative conditions and compare baseline | Stakeholder judges fitness for declared scope |
| 18 Revise architecture | Findings, pressures and unresolved issues | Update ADR, contracts and migration strategy | New decisions, checks and reopening conditions recorded |
| 19 Realize mechanisms | Verified seam and domain oracles | Replace one substitute and run shared tests | Contracts preserved or explicitly migrated. Functional evidence added |
| 20 Prepare operations | Functional evidence and service obligations | Load, recovery, security, rollout and support exercises | Operational criteria met for a declared environment |

## 13. Verification and validation

**Verification** asks whether the realization satisfies specified architectural obligations. **Validation** asks whether those obligations and realized behaviors are adequate for the inquiry workflow and operating context. A fixture can demonstrate the existence of an observable handoff or the integrity of a guarded transition. Analytical validity requires suitable methods, reliable evidence, domain error cases, and evaluation by people qualified for the intended inquiry.

| Case | Target and level | Procedure | Acceptance evidence |
|---|---|---|---|
| V1 | Structural consistency, allocation, coherence | Compare component graph, function map and source imports | All essential owners and bindings are accounted for. Imports follow §11 |
| V2 | Interface, information and contract compatibility | Pass eligible candidates and then substitute an adapter returning an unknown ID | Correct selection succeeds. Unknown selection is rejected without a commit |
| V3 | State consistency and error propagation | Attempt closure with wrong actor and attempt a stale write | Both reject and preserve state. Trace identifies reason and current revision |
| V4 | Continuity and information flow | Execute initial selection, closure, unrelated evidence and matching evidence | Terminal state is open at revision 4. Evidence IDs and prior closure are inspectable |
| V5 | Observability and traceability | Link source ID and scope through evidence event and trace | Trace identifies evidence and declared selector fidelity. Reopening reason is reconstructable |
| V6 | Substitutability and extensibility | Swap selector to choose another eligible issue using same controller | Choice changes while state and entry contracts remain coherent |
| V7 | Configuration and failure | Supply absent or invalid profile and attempt a forbidden transition | Controlled rejection. Invocation reports failure or a documented diagnostic outcome |
| V8 | Traceability review | Follow source citation through requirement, component and case | Reviewer can locate design rationale and every acceptance probe |
| V9 | Validation under altered workload | Use two scopes with different conclusions and evidence timing. Review with analysts | Investigators can reconstruct why closure held or reopened, identify omitted distinctions and judge workflow fit |
| V10 | Comparative validation | Compare two architecture options using equivalent cases and review conditions | Record differences in defects detected, effort and unresolved risks before selecting a configuration |

V2–V6 have representative checks or assertions in §17. Full V1, V7–V10 and production conditions are future verification and validation work. A failing integration test can expose ambiguity in the specification as well as defects in code. A substitute with a constant successful answer can leave contract violations unexercised.

## 14. Progressive elaboration

1. **Select a limitation to resolve.** Prioritize by its ability to change project conclusions, for example scope-sensitive selection or loss of inquiry after a restart.
2. **Pin the comparison.** Freeze current scenario, contract and evidence. Record the candidate mechanism, changed assumptions, migration needs and rollback option.
3. **Substitute one seam.** Provide real algorithm behavior, durability, or provider integration behind its port. Extend validation to quality and failure conditions the previous fixture concealed.
4. **Compare and revise.** Retain a boundary if it localizes change and preserves obligations. Split where separate ownership, change rate or scaling warrants it. Consolidate interfaces that always change together and expose no useful seam. Remove unused elements only after checking dependencies and evidence retention. Revise the contract if a validated mechanism requires changed semantics, with explicit compatibility and data migration.
5. **Record consequences.** Update maturity, ADR rationale, trade-offs, open risks and a trigger or date for review.

Introduce persistence when replay, independent review or multi-run continuity is required. Verify atomic commits, migrations and restore. Introduce external services with explicit timeouts, provenance, budgets, failure contracts and access protection. Optimize when trace or profiling identifies a workload constraint. Before operational use test authorization, sensitive data handling, backup/restore, interrupted work, reliability targets and incident ownership. Consider deployment topology only when the workload or security boundary demands it. Track technical debt by scenario impacted and condition making it costly, with an owner and a review trigger.

## 15. Definition of Done

### 15.1 Acceptance checklist

- [ ] A documented local entry point runs the intended profile end to end.
- [ ] Essential responsibilities have programmatic realizations and named owners. Every essential path reaches M3 or higher.
- [ ] Interfaces define input, output, guards, effects and failure conditions.
- [ ] Dependencies, bindings and information flows can be inspected.
- [ ] The successful scenario reaches the expected revision and result. Negative cases demonstrate controlled rejection.
- [ ] State is inspectable and interactions have an ordered trace.
- [ ] Simulated, functional and unresolved stages are labeled with limits.
- [ ] Architectural integration tests pass with meaningful outcomes and observed evidence.
- [ ] Decisions and open questions are documented with reconsideration conditions.
- [ ] At least one adapter can be substituted under a common contract with a test demonstrating preserved guarantees.
- [ ] Reviewers inspect fitness for the proposed workflow and record scope and unresolved uncertainty. Further domain and operational claims require separate evidence.

### 15.2 Requirements traceability

| Requirement | Origin | Realization | Verification |
|---|---|---|---|
| MEP-01 Runnable scope and explicit configuration | Brief §§5,10,15 | Entry and composition, §§6.1, 6.9, 10 | V4, V7 |
| MEP-02 Essential component allocation and dependencies | Brief §§6–7, CTPBOK §§3.1–3.2 | §§5–7, 11 | V1, V8 |
| MEP-03 Verifiable boundaries and information handoffs | Brief §§6,13, CTPBOK §5.5 | §§6.4, 6.7, 10.2 | V2, V4 |
| MEP-04 State consistency and observable effects | Brief §§10,15 | §§6.8, 6.13, 10.2 | V3–V5 |
| MEP-05 Substitution and maturity disclosure | Brief §§8–9,14 | §§8–9, 14 | V2, V6 |
| MEP-06 Decision-sensitive inquiry and reopening | CTPBOK §§8.1, 8.4, repository S8–S9 | §§6.6, 10, 17 | V4, V5, V9 |
| MEP-07 Bounded evidence and architectural validation | Brief §§13,16, CTPBOK §§6.3, 8.9 | §§13, 16, 19 | V8–V10 |
| MEP-08 Progressive evolution and revisable decisions | Brief §§12,14–15 | §§12, 14, 19 | V6, V8, V10 |

Record the revision of the implementation, scenario ID, configuration, tests executed, exit status, and acceptance or rejection rationale for each release candidate. Evidence from the illustrative excerpt does not count as a release candidate.

## 16. Risks and anti-patterns

| Failure mode | Detection | Prevention or corrective action |
|---|---|---|
| Premature implementation | Algorithm development begins before a reviewable seam exists | Isolate the mechanism behind a small contract and test the handoff first |
| Premature abstraction | A generic framework serves one concrete use | Simplify to explicit construction. Introduce abstraction after a demonstrated second use |
| Overengineering | Infrastructure does not test an architectural uncertainty | Remove it from the slice. Document the condition that would justify it |
| Architectural rigidity | A failed assumption cannot be revised without extensive rework | Compare alternatives and revise ownership and dependency direction |
| Excessive decomposition | Many pass-through units change together | Consolidate around cohesive responsibilities |
| Circular dependencies | Components import or construct each other | Move ports to the owning boundary and bind at entry. Bound intentional event cycles |
| Hidden coupling | Tests pass only with implicit globals, order or shared environment | Declare configuration and assert independence under a reordered or isolated case |
| Unspecified interfaces | Same types produce incompatible scope or effects | Write preconditions, effects and failure cases. Test both sides |
| Unobservable behavior | Outcome cannot be attributed to a specific operation or input | Add structured traces with revision and origin, then assert them |
| Misleading simulations | Stub creates authoritative-looking evidence or succeeds for all inputs | Mark fidelity, use meaningful adverse fixtures and validate against real cases |
| False confidence from fixtures | Report claims about analytical quality, throughput or durability after local tests | Constrain claims to the tested configuration and add required functional or operational probes |
| Architectural and functional completeness confused | Implemented class list is reported as analytical capability | Report per-path maturity and compare real outcomes against a domain oracle |
| Prototype and production readiness confused | No backup, authorization or recovery evidence while planning deployment | Establish operations and security criteria for the target environment before exposure |

## 17. Worked Python example

The following single standard-library block can be copied into an isolated scratch file for review. An identical standalone extraction is available at [examples/meap_example.py](../../examples/meap_example.py); it is a demonstration, not the Kernel package. Executing it normally prints the scenario result. Running it with `--test` executes the included integration checks. The fixed fixture assesses candidate impact and simulates selection. Authorization here is a declared fixture identity, which demonstrates a guard without testing real authentication. Real local state mutation, stale revision checks, authority checks, and observable event ordering are exercised.

```python
import json
import sys
import unittest
from dataclasses import asdict, dataclass, replace
from typing import NoReturn, Protocol


class Rejected(ValueError):
    pass


class Conflict(Rejected):
    pass


@dataclass(frozen=True)
class Issue:
    id: str
    impact: int


@dataclass(frozen=True)
class Evidence:
    id: str
    scope: str
    kind: str
    source: str


@dataclass(frozen=True)
class Closure:
    conclusion: str
    actor: str
    trigger_kind: str


@dataclass(frozen=True)
class Snapshot:
    scope: str
    revision: int = 0
    status: str = "open"
    selected: str | None = None
    closure: Closure | None = None
    evidence: tuple[Evidence, ...] = ()


@dataclass(frozen=True)
class TraceRecord:
    action: str
    revision: int
    detail: str


class Selector(Protocol):
    def select(self, issues: tuple[Issue, ...]) -> str: ...


class Store(Protocol):
    def read(self) -> Snapshot: ...
    def commit(self, expected: int, candidate: Snapshot) -> Snapshot: ...


class FixtureSelector:
    def select(self, issues: tuple[Issue, ...]) -> str:
        return min(issues, key=lambda issue: (-issue.impact, issue.id)).id


class MemoryStore:
    def __init__(self, initial: Snapshot):
        if not initial.scope.strip():
            raise Rejected("scope is required")
        self._state = initial

    def read(self) -> Snapshot:
        return self._state

    def commit(self, expected: int, candidate: Snapshot) -> Snapshot:
        if self._state.revision != expected:
            raise Conflict("stale revision")
        if candidate.scope != self._state.scope or candidate.revision != expected + 1:
            raise Rejected("invalid snapshot identity or revision")
        if candidate.status not in ("open", "closed"):
            raise Rejected("invalid inquiry status")
        if candidate.status == "closed" and (
            candidate.closure is None or candidate.selected is None
        ):
            raise Rejected("closure requires a decision and selected issue")
        self._state = candidate
        return candidate


class Controller:
    def __init__(
        self,
        selector: Selector,
        store: Store,
        trace: list[TraceRecord],
        reviewer: str = "reviewer",
    ):
        if not reviewer.strip():
            raise Rejected("review authority is required")
        self.selector = selector
        self.store = store
        self.trace = trace
        self.reviewer = reviewer

    def _reject(self, reason: str, error: type[Rejected] = Rejected) -> NoReturn:
        self.trace.append(TraceRecord("rejected", self.store.read().revision, reason))
        raise error(reason)

    def _read(self, expected: int) -> Snapshot:
        snapshot = self.store.read()
        if snapshot.revision != expected:
            self._reject("stale revision", Conflict)
        return snapshot

    def _save(self, baseline: Snapshot, action: str, detail: str, **updates):
        candidate = replace(baseline, revision=baseline.revision + 1, **updates)
        try:
            result = self.store.commit(baseline.revision, candidate)
        except Rejected as exc:
            self._reject(str(exc), type(exc))
        self.trace.append(TraceRecord(action, result.revision, detail))
        return result

    def choose(self, issues: tuple[Issue, ...], expected: int) -> Snapshot:
        baseline = self._read(expected)
        ids = {issue.id for issue in issues}
        if (
            baseline.status != "open"
            or not issues
            or len(ids) != len(issues)
            or any(not item.strip() for item in ids)
        ):
            self._reject("selection requires an open inquiry and unique candidate IDs")
        selected = self.selector.select(issues)
        if selected not in ids:
            self._reject("selector returned an unknown issue")
        return self._save(baseline, "selected", selected, selected=selected)

    def close(self, decision: Closure, expected: int) -> Snapshot:
        baseline = self._read(expected)
        if (
            baseline.status != "open"
            or baseline.selected is None
            or decision.actor != self.reviewer
            or not decision.conclusion.strip()
            or not decision.trigger_kind.strip()
        ):
            self._reject("closure requires an open selected issue and authorized decision")
        return self._save(
            baseline, "closed", decision.trigger_kind, status="closed", closure=decision
        )

    def ingest(self, item: Evidence, expected: int) -> Snapshot:
        baseline = self._read(expected)
        if (
            not all(value.strip() for value in (item.id, item.scope, item.kind, item.source))
            or any(previous.id == item.id for previous in baseline.evidence)
        ):
            self._reject("evidence requires provenance and a unique ID")
        matches = (
            baseline.status == "closed"
            and baseline.closure is not None
            and item.scope == baseline.scope
            and item.kind == baseline.closure.trigger_kind
        )
        return self._save(
            baseline,
            "reopened" if matches else "evidence_retained",
            item.id,
            status="open" if matches else baseline.status,
            evidence=baseline.evidence + (item,),
        )


def make_controller(selector: Selector | None = None):
    trace: list[TraceRecord] = []
    store = MemoryStore(Snapshot("north"))
    if selector is None:
        selector = FixtureSelector()
        trace.append(TraceRecord("configured", 0, "selector=fixture_simulated"))
    return Controller(selector, store, trace), store, trace


def run_demo():
    controller, store, trace = make_controller()
    controller.choose((Issue("measure", 1), Issue("capacity", 3)), expected=0)
    controller.close(
        Closure("Capacity attribution remains provisional.", "reviewer", "maintenance"),
        expected=1,
    )
    controller.ingest(Evidence("E1", "south", "maintenance", "fixture"), expected=2)
    controller.ingest(Evidence("E2", "north", "maintenance", "fixture"), expected=3)
    return store.read(), tuple(trace)


class ArchitectureTests(unittest.TestCase):
    def test_end_to_end(self):
        state, trace = run_demo()
        self.assertEqual((state.status, state.revision, state.selected), ("open", 4, "capacity"))
        self.assertIsNotNone(state.closure)
        self.assertEqual([item.id for item in state.evidence], ["E1", "E2"])
        self.assertEqual(
            [(record.action, record.revision) for record in trace],
            [("configured", 0), ("selected", 1), ("closed", 2),
             ("evidence_retained", 3), ("reopened", 4)],
        )
        self.assertEqual(trace[-1].detail, "E2")

    def test_unauthorized_and_stale_writes_preserve_state(self):
        controller, store, trace = make_controller()
        controller.choose((Issue("capacity", 3),), expected=0)
        before = store.read()
        with self.assertRaises(Rejected):
            controller.close(Closure("Claim", "visitor", "maintenance"), expected=1)
        with self.assertRaises(Conflict):
            controller.ingest(Evidence("E1", "north", "maintenance", "fixture"), expected=0)
        with self.assertRaises(Conflict):
            store.commit(0, replace(before, revision=1))
        self.assertEqual(store.read(), before)
        self.assertEqual([entry.action for entry in trace[-2:]], ["rejected", "rejected"])

    def test_substitution_and_contract_rejection(self):
        class FirstSelector:
            def select(self, issues):
                return issues[0].id

        controller, store, _ = make_controller(FirstSelector())
        controller.choose((Issue("measure", 1), Issue("capacity", 3)), expected=0)
        self.assertEqual(store.read().selected, "measure")

        class InvalidSelector:
            def select(self, issues):
                return "unknown"

        controller, store, trace = make_controller(InvalidSelector())
        with self.assertRaises(Rejected):
            controller.choose((Issue("capacity", 3),), expected=0)
        self.assertEqual(store.read().revision, 0)
        self.assertEqual(trace[-1].action, "rejected")


def main() -> int:
    if sys.argv[1:] == ["--test"]:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(ArchitectureTests)
        return 0 if unittest.TextTestRunner().run(suite).wasSuccessful() else 1
    if sys.argv[1:]:
        print("usage: example.py [--test]", file=sys.stderr)
        return 2
    try:
        state, trace = run_demo()
    except Rejected as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(json.dumps({"state": asdict(state), "trace": [asdict(row) for row in trace]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### 17.1 What the example demonstrates

The composition root binds store and selector implementations. Immutable state flows through contracts, while the controller verifies each decision before committing effects. The unrelated event leaves closure in place, and the matching event reopens it at the next revision. The integration checks drive actual behavior and inspect the committed state. The example uses one issue selection and a retained closure. Full branching, repeated closure history, durable audit, multithreaded atomicity, external authorization and a complete 8.1.1 realization are outside its scenario. The proposed repository realization should preserve source IDs and attach fuller selection reasons, supported alternatives and warrant limits.

## 18. Glossary

- **ADR** means an architecture decision record containing context, alternatives, rationale, consequences and review conditions.
- **Composition root** is the invocation boundary that chooses concrete implementations and wires dependencies.
- **Essential path** is an execution path required to substantiate an acceptance claim for the current slice.
- **Fidelity** describes correspondence to architectural obligations or substantive domain behavior, with scope stated in each claim.
- **Fixture** is a controlled set of inputs, identities, conditions and expected effects used to reproduce a scenario.
- **Oracle** is the rule or authority used to decide whether a test result meets a requirement.
- **Port** is a consumer-facing contract through which a collaborator provides a capability.
- **Provisional closure** is an authorized conclusion held under explicit scope and reconsideration conditions.
- **Realization** is a concrete implementation of a specification, including limited substitutes where declared.
- **Revision** is an ordered version of an accepted inquiry state.
- **Trace** is an ordered record of execution observations. **Provenance** captures the origins and derivation of claims, evidence and decisions.

## 19. Open decisions and limitations

| Decision | Current recommendation | Alternatives and reopening condition |
|---|---|---|
| Scope of first slice | Keep one inquiry, deterministic selection and controlled reopening | Add the cross-level bridge from 2.4.2 if reviewers cannot distinguish scope from warrant without it |
| State persistence | Exercise a local revision port, defer durable realization | Compare SQLite event storage and snapshot repository when replay or cross-run review becomes necessary |
| Handoff warrant | Preserve qualifiers and require human review | Introduce executable warrant types when representative cases identify stable distinctions |
| Control architecture | Synchronous controller, bounded scenario | Choose queue or planner when work requires independent scheduling, interruption or retries |
| Authority | Fixture reviewer for architecture experiment | Define real identity, delegation and audit requirements before multi-user deployment |
| Catalog interpretation | Reference stable IDs and source pages | Review candidate mappings before converting mentions or prose into runtime prerequisites |
| Deployment | One local Python process | Revisit when concurrency, process isolation, access restrictions or resource requirements change |
| Test evidence | Standard library. Compare design-only and executable evidence | Select richer tooling after measuring gaps in tests or environment coverage |

Major proposed defaults are local execution, immutable snapshots with revision guards, explicit injection, and deterministic scenarios. Their feasibility has a small local scope. Design adoption, real operating load, source interpretation reliability, full method effectiveness and operational readiness require separate decisions and evidence.

## 20. Version history

| Version | Change |
|---|---|
| 0.1 | Initial MEAP methodology and repository baseline. Includes source traceability, component contracts, maturity gates, and a bounded illustrative Python scenario |
