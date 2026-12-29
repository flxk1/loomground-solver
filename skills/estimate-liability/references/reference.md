# estimate-liability - reference

## What runs

`scripts/run.py` and `solver_estimate_liability` call the installed `loomground_solver`
`bayesian_update` method. This skill holds no calculation of its own.

## Inputs

- `prior` - `{hypothesis: p}`. List every outcome, including the negative one. With a single
  hypothesis the result is always 1.0. Values are normalised after weighting.
- `likelihoods` - `{hypothesis: {evidence key: p}}`, the chance of seeing that evidence under each
  hypothesis.
- `evidence` - one evidence key per call.

The script and the tool also accept a `method` key that switches to another kernel method; this
skill does not need one.

## What it returns

`{"method": "bayesian_update", "result": {"choice": ..., "ranking": [...], "scores": {...}}}`.
`scores` are the posterior probabilities, rounded to six places; `choice` is the highest one.
The tool puts this output under `result` in its own reply (`result.result.scores`).

It does not return a range, an update chain, sensitivities, an expected value, a threshold result
or a signature. A sensitivity range and a chain come from further calls (see SKILL.md). Comparing a number
with a threshold is your own step.

## Silent failures to check

- A misspelled evidence key, or none: every score is 0 and `choice` is still filled.
- A hypothesis with no likelihood for the key: its score is 0.
- No `prior`: empty result.

The script exits with code 0 in all three cases.

## Guardrails

- State the base rate and every likelihood; never fill one in silently.
- An organisational estimate; a qualified lawyer owns the legal call.

## Pairing

`probability-tracker` runs the same method for a running estimate.
