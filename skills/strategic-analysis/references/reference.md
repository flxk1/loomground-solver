# strategic-analysis - reference

## What runs

`scripts/run.py` and `solver_strategy` call one `decision` method of the installed
`loomground_solver` kernel per call. This skill holds no engine of its own.

## Methods and inputs

| method | input | note |
|---|---|---|
| `minimax_regret` (default) | `payoffs` | scores are largest regret; lower is better |
| `maximin`, `maximax` | `payoffs` | worst or best value per option |
| `hurwicz` | `payoffs`, `alpha` (default 0.5) | alpha x best + (1 - alpha) x worst |
| `expected_utility` | `payoffs`, `probabilities` | without probabilities, all states equally likely |
| `satisficing` | `valuations` `{option: number}`, `aspiration` (default 0) | lists options at or above the aspiration, in input order; none gives an empty ranking |
| `pareto` | `vectors` `{option: [values]}` | 1 if not dominated, else 0 |
| `lexicographic` | `vectors`, `order` | priority order over the values |

The tool accepts `options`, `payoffs`, `method` and `extra` by name. Put `alpha`,
`probabilities`, `valuations`, `aspiration`, `vectors` and `order` inside `extra`, for example
`{"method": "hurwicz", "extra": {"alpha": 0.8}, "payoffs": {...}}`. A `probabilities` key given
outside `extra` is dropped without a warning. The script reads all keys at the top level.

`pareto` or `satisficing` given only `payoffs` returns an empty ranking with exit code 0.

## What it returns

`{"method": ..., "result": {"choice": ..., "ranking": [...], "scores": {...}}}`. The tool puts
this under `result` in its own reply, so there the scores are at `result.result.scores`. Equal scores keep their input order (`pareto` lists each group alphabetically); ties are not
marked.

It does not run several rules at once, and returns no possible worlds, threats, opportunities,
plan, escalation status or signature. No Nash or Level-k solver is included. The same input gives
the same output.

## Guardrails

- Options and payoffs are given; do not fabricate them.
- Name the method with every recommendation.
- Where rules disagree, say so; the choice between them is the user's.

## Pairing

`opponent-modeler` and `probability-tracker` can supply numbers; carry them over yourself.
