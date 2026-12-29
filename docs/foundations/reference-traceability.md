# CTPBOK v2.0 source analysis and traceability

Source: Avery Rijos, *The CTP Body of Knowledge*, Reference Edition v2.0, December 28, 2026, CC BY 4.0. Page numbers follow the supplied PDF. [License terms](https://creativecommons.org/licenses/by/4.0/).

The [method catalog](../../method-catalog.json) is an attributed extraction with normalized layout and editorial field names. It records component definitions and, for each operation, the definition, purpose, applicability, inputs, procedure, tools, output and quality guidance, failures, limits, handoffs and review text. It also records the four fields of each §10 quick reference. The numerical mention index is a navigation aid. Mentions can signal suggested follow-up, limits, examples, or actual dependencies and require semantic review before use as executable edges. Source text and software contracts have independent versions.

## Coverage against the edition

| Domain | Printed start | Components | Operations | Architectural consequence |
|---|---:|---:|---:|---|
| 1 Foundations | 31 | 8 | 18 | Record warrant, conceptual commitments, material conditions, values and standpoint |
| 2 Constitution of inquiry | 92 | 8 | 18 | Version question, unit, boundary, representation and analytical purpose |
| 3 Analysis of actuality | 156 | 10 | 21 | Represent structures, functions, dependencies, causes and interpretations in scope |
| 4 Critical interrogation | 233 | 7 | 15 | Expose premises, conditions, power, constraints and revisability |
| 5 Analysis of possibility | 289 | 7 | 15 | Generate alternatives, classify obstacles and test viable configurations |
| 6 Evaluation and intellectual judgment | 344 | 10 | 23 | Assess evidence, criteria, consequences, scope and practical judgment |
| 7 Practical and transformative thinking | 425 | 5 | 11 | Specify implementation, trials, transition and recovery |
| 8 Meta-methodological integration | 467 | 9 | 22 | Select, switch, integrate, close provisionally and evaluate inquiry itself |
| Total | | 64 | 143 | |

Coverage joins the full headings in §§1–8 against the operation IDs and four quick-reference fields in §10.1–10.8 and the component index in Appendix B. Integrated-use entries ending in X are domain synthesis guidance. §§9 and 10.9 provide applications. §10.10 provides working forms and §10.11 demonstrates links between forms and decisions. The architecture uses these as separate catalog asset types.

## Source-derived requirements and tests

| Trace ID | Edition locator | Methodological requirement | Engineering realization and verification |
|---|---|---|---|
| S1 | §1.2.1 p. 41, quick reference p. 572 | Keep observed, inferred and assumed elements distinguishable | Evidence record retains observation and interpretation separately. Test whether narrowing an unsupported premise preserves independently supported facts |
| S2 | §§2.4.1–2, §2.4.2 p. 118, quick reference p. 581 | Select the unit deliberately and explain transitions between levels | Scope includes unit, property, mechanism, effect and supporting bridges. A missing link opens a review issue |
| S3 | Reference architecture pp. 27–29, fig. 0.9 | Actuality and possibility intersect with relative totality and particularity. Use the distinctions when they could affect a conclusion | Carry frame and modal status on outputs and permit multiple orientations in an operation. Test a conclusion that changes when the system boundary moves |
| S4 | §4.2.1 p. 243, quick reference p. 595 | Identify what constitutes the object and what would change its identity | Track dependencies on constitutive relations separately from parameter changes. Test a proposed redesign that changes the governing relation |
| S5 | §5.6.1 p. 327, quick reference p. 606 | Classify the obstacle and preserve the conditions under which it could change | Record feasibility claims by obstacle, scope and evidence. Test that available technology and absent local authority can coexist in the same assessment |
| S6 | §6.7.1 p. 387, quick reference p. 612 | Follow who bears gains, losses and displaced burdens | Preserve incidence by actor and period. Test a global efficiency gain with a local burden that remains visible |
| S7 | §7.5.1 p. 456, quick reference p. 620, §10.10 | Articulate the conjecture and the conditions for evaluating intervention | Keep delivery and outcome checks separate. Preserve pause authority, spillovers and remedy. Test failed delivery and an adverse outcome as distinct findings |
| S8 | §§8.1.1–2 pp. 470–475, quick reference p. 622 | Prioritize uncertainty by its plausible effect on explanation, options or action. Reassess an approach that leaves the consequential gap open | Record sensitivity, proposed method and what could disconfirm the choice. Test a cheap measurement that leaves the decision unchanged |
| S9 | §8.3.1 p. 484, quick reference p. 624, §8.4.2 p. 493, quick reference p. 625 | Localize disagreement and specify evidence or changes that warrant reopening | Retain scoped disagreements, trigger, authority and obligations. Test new evidence within and outside the closure scope |
| S10 | §8.5.1 p. 498, quick reference p. 625, §8.9.3 p. 537, quick reference p. 629 | Examine the investigator's influence and assess the method's contribution and cost | Record standpoint, analyst intervention, comparison and evaluation criteria. Pilot a comparison with and without the procedure |
| S11 | §10 p. 570, handoffs and feedback | Preserve the limits of an upstream result when handing it off | Consumer declares the warrant it needs. Test that a plausible simulated mechanism can motivate inquiry while leaving empirical attribution unverified |

Human review gates, event sourcing, typed schemas, retries, registries and the Python package layout are proposed engineering mechanisms. CTPBOK describes the methodological work these mechanisms should support. The numeric cross-reference index and extracted prose do not by themselves define machine-evaluable applicability or justified acceptance.

## Operations for the first development increment

Use 8.1.1 to select a decision-sensitive uncertainty, 2.4.2 to examine a proposed cross-level inference when relevant, and 8.4.2 to set a reopening condition. Add 8.1.2 when the original operation cannot close the gap. Each can begin with structured human input. Implement state transitions and review gates around these operations before attempting automation of judgment.

In the water service scenario, an analyst identifies which plausible answer would change the intervention. If neighborhood pressure readings are offered as evidence of network-wide capacity, the level-bridging operation identifies the hydraulic mechanism and missing support. Closure records the remaining caveat and a specific evidence trigger. A later maintenance record reopens the capacity issue when it bears on the identified mechanism. A record from an unrelated service area leaves the closure in place and records the reason.

## Architecture choices exposed to reconsideration

- A common configuration schema supports comparison. It may also privilege graph-shaped explanations or conceal meanings that depend on standpoint. Preserve interpretive descriptions alongside graphs, with explicit paths for model extension and review.
- A central catalog gives interoperable IDs and consistent locators. Local methods and changes need reviewable extension namespaces so the catalog can admit alternatives without conflating edition text and implementation policy.
- Approval can provide oversight while concentrating revision authority. Register who decides, who bears consequences, who can contest a finding, and what happens when an approver is unavailable.
- An event trail supports audit. Selective recording, retention, and access restrictions affect who can challenge a synthesis. Test the review workflow with evidence of unequal availability.
- Compare the first increment against a manual working-form workflow as suggested by §§8.5, 8.8 and 8.9. Track what changed in the analysis, the work required, the missed considerations, and which conclusions a reviewer could independently inspect.
