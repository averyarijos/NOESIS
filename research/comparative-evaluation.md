# Comparative evaluation protocol

**Status:** Proposed protocol; not a preregistration, completed experiment, or funded study.

## Study design

Compare representations of methodological governance, not unrelated model capabilities. Select evidence-rich scenarios where the expected review judgments and consequential uncertainties can be independently assessed.

| Arm | Configuration |
| --- | --- |
| A | Base reasoning model without CTP instructions |
| B | Same model with CTP system prompt |
| C | Same model with CTPBOK corpus/retrieval |
| D | Same model with CTP prompt and corpus/retrieval |
| E | Existing adaptive workflow or meta-reasoning controller with comparable resources |
| F | Noesis operation contracts, inquiry state and methodological orchestration |

Use the same model/version where possible; record prompt, context/retrieval budget, evidence, capability access, execution parameters, repetitions, seeds when applicable, wall time, model and tool costs, and human review effort. Equalize authorized evidence and relevant constraints. Record unavoidable differences and do not suppress unsuccessful runs. Compare arm F against D and E as credible alternatives, not only A.

## Scenario strata

- A clear low-stakes question where additional orchestration may be wasteful.
- Ambiguous problem constitution with consequential boundary or conceptual error.
- Competing causal explanations and cross-level inference.
- Alternatives subject to material constraints and competing objectives.
- An initially warranted scoped decision with both related and unrelated subsequent evidence.

Begin with the water-service scenario in the [MEAP specification](../docs/architecture/meap-specification.md). Treat fixture scores, synthetic evidence and deterministic selector results as simulated inputs, not empirical intelligence.

## Outcomes and decision rule

Record problem formulation adequacy, relevance of chosen operations, supported vs unsupported consequential claims, detection of omissions and false positives, quality of feasible alternatives, scope preservation, correct reopening decisions, reviewability, task completion, resource costs and latency.

Before an experiment, define outcome rubrics with domain reviewers, sampling, meaningful effect thresholds and statistical analysis appropriate to the task; distinguish direct quantitative measurements from ordinal judgments. Use blinded assessment where practical, counterbalance order and report disagreement and uncertainty. Do not aggregate incomparable outcomes without a declared weighting rationale. Report errors, exceptions, and costs, including harm from unnecessary intervention. Separate software verification, fidelity to CTPBOK, and empirical effectiveness.

A custom Kernel is justified only if its incremental benefits over simpler comparators are sufficient for the actual task and resource constraints; if not, simplify or revise the approach. Reopen the decision if new evidence or changes in underlying models alter the comparison.

## Reproducibility and publication

Record study ID, commit, edition, contract versions, scenario ID and provenance, configuration, model and tool versions, raw outputs or authorized anonymized representations, reviewer instructions, scoring, results, uncertainties, exclusions, and limitations. Use consented or synthetic material where appropriate. Do not publish private prompts, confidential source material, personally identifying data, or access credentials. Predefine redactions and retain approved review artifacts.

No study results are present in this repository preparation.
