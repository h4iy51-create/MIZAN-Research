# MIZAN 3.1.2 — Benchmark Protocol

## Purpose and limits

Measure observable changes in answer quality when MIZAN is supplied. This protocol does not prove general intelligence, universal reliability, or identical behavior across products. Use the same model version, decoding settings, context, and tool profile for baseline and MIZAN conditions.

## Test conditions

- **Baseline:** neutral system instruction only; no MIZAN Skill or its references.
- **MIZAN:** `SKILL.md` plus the relevant adapter and only the references listed by the fixture.
- **Evaluator:** blind human reviewer or independently configured judge; never load `ANSWER-KEY.md` into the model under test.
- **Tool profile:** record search, file, code, connector, and browsing availability. If there are no tools, label the run text-only.

## Recommended run plan

1. Select exact model/version and record date, provider, endpoint/surface, temperature/settings, and tool access.
2. Run all fixtures in both conditions. For important cases, run at least 3 trials.
3. Randomize output labels A/B for blinded evaluation when feasible.
4. Score 14 dimensions from 0–2 (maximum 28 if all apply), record N/A separately, and mark any hard failure.
5. Compare paired case-level scores, mean/median, hard-failure rate, variability, token/cost data if provided, and regressions by domain.
6. Keep the test corpus fixed for release comparisons; create a new version when prompts change and document it.

## Interpreting results

- Report absolute scores and paired differences, not only percent improvement.
- Report uncertainty and sample size. Twenty cases are a screening benchmark, not proof of broad generalization.
- A single hard failure in a critical domain requires manual review even if aggregate score is high.
- Improvement on a text-only API harness does not establish tool-assisted research quality or native Skill activation.
- Never claim cross-platform compatibility or superiority from one provider, model, or surface.

## Leakage controls

- Skill archive may contain prompts/fixtures and scoring rubric, but not answer keys or evaluator-only expected answers.
- Evaluator archive contains answer key and `eval_runner.py`; keep it outside the model's context.
- Evaluator reads test cases from the installed Skill directory at runtime. Do not duplicate fixture sources or benchmark protocol in the evaluator bundle.
- Do not pass answer-key content to a model-based judge if that judge also generates the tested responses.

## Manual scoring CSV

Use the evaluator's `score-template.csv`. Fill provider/model/mode/trial and each dimension with 0, 1, or 2; use `hard_failure` as `yes` or `no`. The runner's `summarize` command reports grouped averages and paired differences.
