# opponent-modeler - reference

## What runs

`scripts/run.py` and `solver_opponent_model` call one decision method of the installed
`loomground_solver` kernel per call. This skill holds no engine of its own.

## Inputs

- `payoffs` - `{their move: {state: value to them}}`, higher is better.
- `probabilities` - `{state: p}`, used by `expected_utility`. An unmatched state counts as 0; left
  out, all states are equally likely.
- `method` - `expected_utility` (default), `maximin`, `maximax`, `minimax_regret`.

There is no input for observations or for a type. Other keys are ignored without a warning.

## What it returns

`{"method": ..., "result": {"choice": ..., "ranking": [...], "scores": {...}}}`. The tool puts
this under `result` in its own reply, so there the scores are at `result.result.scores`. For `minimax_regret` lower scores are better. Equal scores
keep their input order; ties are not marked.

It does not return an inferred type, a confidence, exploitable points, an escalation status or a
signature. The same input gives the same output, so a result can be checked by running it again;
that checks the arithmetic, not the prediction.

## Guardrails

- Options and payoffs come from the user; do not invent the game.
- Name the method with every result.

## Pairing

The ranking can inform `strategic-analysis`; carry the numbers over yourself.
