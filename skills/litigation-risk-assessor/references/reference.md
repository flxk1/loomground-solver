# litigation-risk-assessor - reference

## What runs

`scripts/run.py` and `solver_litigation_risk` call one method of the installed
`loomground_solver` kernel per call. This skill holds no calculation of its own.

## Inputs

- `payoffs` - `{choice: {outcome: value}}`. Higher is better; payments are negative. Several
  settlement amounts can be entered as several choices; the ranking does not say whether the other
  side would accept them.
- `probabilities` - `{outcome: p}`, used by `expected_utility` only. Names must match the outcome
  names in `payoffs`, and you must check that they sum to 1: an unmatched outcome counts as 0 and
  nothing is normalised. Left out, all outcomes are equally likely.
- `method` - `expected_utility` (default), `maximin`, `minimax_regret`; the kernel also has
  `maximax` and `hurwicz` (weight `alpha`, passed in `extra` to the tool).

## What it returns

`{"method": ..., "result": {"choice": ..., "ranking": [...], "scores": {...}}}`. The tool puts
this under `result` in its own reply, so there the scores are at `result.result.scores`. Equal scores keep their input order; ties are not marked.

It does not return a settlement figure, the worst case (run `maximin`), sensitivities or a flip
point, or a signature. The same input gives the same output.

## Guardrails

- Values and probabilities are given; do not invent the case.
- Name the rule and show the worst case beside the expected value.
- Not legal advice; the legal merits are a lawyer's call.

## Pairing

A probability can come from `estimate-liability` or `probability-tracker`; pass it in yourself.
