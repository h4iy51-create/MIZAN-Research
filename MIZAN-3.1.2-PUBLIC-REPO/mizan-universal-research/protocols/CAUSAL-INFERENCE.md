# Causal Inference Protocol

Use when the requested conclusion says or implies that one factor causes, prevents, changes, increases, or decreases another.

## 1. Define the causal question

- Specify the exposure/intervention, outcome, target population, setting, and time horizon.
- State the causal estimand: the effect being estimated (for example, average treatment effect, effect among treated, direct/indirect effect, or policy effect).
- Define the comparison or counterfactual: what would happen to the same target population under the alternative condition?
- Distinguish the causal question from a descriptive association or prediction task.

## 2. Map the causal structure

Where useful, draw a directed acyclic graph (DAG) or describe it in words. Identify:

- Confounders: common causes of exposure and outcome.
- Mediators: variables on the causal pathway.
- Colliders: common effects whose conditioning can create spurious associations.
- Reverse causation and feedback loops.
- Selection, attrition, survivorship, and measurement mechanisms.

Do not adjust mechanically for every available variable. Conditioning on mediators or colliders can bias estimates.

## 3. Rank the design and identify assumptions

Assess the design actually used:

- Randomized experiment: allocation, adherence, attrition, blinding, contamination, outcome reporting, and intention-to-treat versus per-protocol estimands.
- Natural or quasi-experiment: assignment mechanism, discontinuity validity, parallel trends, instrument relevance/exclusion/independence, spillovers, and manipulation tests as applicable.
- Observational study: measured and unmeasured confounding, overlap/positivity, consistency, selection, measurement error, model specification, and residual confounding.
- Mechanistic, qualitative, and historical evidence: whether it supports plausibility, process tracing, or causal attribution, and what competing explanations remain.

State the key identification assumptions and which can or cannot be tested. A sophisticated statistical model does not repair a weak design by itself.

## 4. Stress-test the result

- Check baseline balance, pre-trends, placebo outcomes/exposures, negative controls, sensitivity to model choices, and robustness where relevant.
- Examine effect size, uncertainty intervals, practical importance, subgroup multiplicity, and external validity.
- Consider reverse causation, omitted confounding, selection, publication bias, and alternative mechanisms.
- Distinguish within-study validity from generalization to a different population, period, or setting.

## 5. Match language to evidence

Use “causes” only when the design and assumptions warrant a causal inference. Otherwise prefer “is associated with,” “is consistent with,” “may contribute to,” or “the evidence cannot establish causality.”

## 6. Reporting checklist

Report the estimand, design, population, comparison, effect size and uncertainty where available, identifying assumptions, key threats, robustness checks actually performed, and limits on generalization. Do not claim a test was run if it was only suggested.
