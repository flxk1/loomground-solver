# probability-tracker - reference

## What runs

`scripts/run.py` and `solver_probability` call the installed `loomground_solver`
`bayesian_update` method. This skill holds no calculation of its own.

## Inputs

- `prior` - `{hypothesis: p}`. Include the alternative (at least two hypotheses): with one, the
  result is always 1.0.
- `likelihoods` - `{hypothesis: {evidence key: p}}`, the chance of the evidence under each
  hypothesis.
- `evidence` - the one evidence key to apply in this call.

## What it returns

`{"method": "bayesian_update", "result": {"choice": ..., "ranking": [...], "scores": {...}}}`.
`scores` is the posterior (prior x likelihood, normalised to sum to 1), rounded to six places.
`choice` is the most probable hypothesis. The tool puts this under `result` in its own reply, so
there the scores are at `result.result.scores`.

It does not return the working, a range, a history, a calibration check, a note that a prior was
missing, or a signature. The same input gives the same output.

## Update rules

- One call, one piece of evidence. Feed `scores` back as the next `prior`.
- Chain only evidence that is independent once the hypothesis is fixed.
- Count the same evidence only once yourself; the tool does not detect repeats.
- Keep a log of the prior, each evidence item, its two likelihoods and each result.

## Silent failures to check

- No `prior`: empty result. Say that the prior is absent.
- A misspelled evidence key: every score is 0 and `choice` is still filled.
- A hypothesis with no likelihood for the key: its score is 0.

The script exits with code 0 in all three cases.

## Guardrails

- The prior and likelihoods come from the user or a named source; say which are guesses.
- A posterior is no better than those inputs; it is not proof.
