# analyse-risks - reference

## What runs

`scripts/run.py` and `solver_analyse_risks` call one named method of the installed
`loomground_solver` kernel per call. This skill holds no scoring code of its own.

## Inputs

| method | input | what the score is |
|---|---|---|
| `expected_utility` (use this) | `payoffs` `{risk: {risk: impact}}`, `probabilities` `{risk: likelihood}` | impact x likelihood, highest first |
| `pareto` (default) | `vectors` `{risk: [impact, likelihood]}` | 1 if no other risk is at least as high on both and higher on one, else 0 |
| `lexicographic` | `vectors`, optional `order` | no product: sorts by the first number, ties by the second; `scores` echoes the vectors |
| `bayesian_update` | `prior`, `likelihoods`, `evidence` | posterior for one likelihood estimated from one piece of evidence |

The tool accepts `vectors`, `options`, `method` and `extra` by name. Put `payoffs`,
`probabilities`, `order`, `prior`, `likelihoods` and `evidence` inside `extra`. The script reads
them at the top level.

`expected_utility` given only `vectors` returns an empty ranking. A risk with no entry in
`probabilities` (or a misspelled one) scores 0 without a warning. If `probabilities` is left out
altogether, every risk gets the same likelihood (one divided by the number of risks).

## What it returns

`{"method": ..., "result": {"choice": ..., "ranking": [...], "scores": {...}}}`. The tool puts
this under `result` in its own reply, so there the scores are at `result.result.scores`. Equal scores keep their input order (`pareto` lists each group alphabetically); ties are not
marked.

No mitigations, no heat map, no threshold check, no scheme description and no signature are
returned. The same input gives the same output.

## Guardrails

- State the scales and the rule with the scores.
- Impacts and likelihoods come from the user; mark any you estimated.
- Score only the risks you were given.

## Pairing

A likelihood can come from `probability-tracker`; pass the number in yourself. A risk that is
really a rule violation is a question for the host's governance rules, not for this skill.
