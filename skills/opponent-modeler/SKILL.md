---
name: opponent-modeler
description: Rank an opponent's possible moves by expected utility from payoffs and probabilities the user supplies. Solver analytic skill wrapping the installed loomground_solver kernel; fails closed without it. Use when the user can list a counterparty's options and value them from that side. Do not use it to infer their type from past behaviour or to find weaknesses; it returns only a choice, a ranking and scores. Triggers - "model the opponent", "rank their moves", "which move would they prefer".
allowed-tools: solver_opponent_model
governance:
  grade: L1
  actions:
    - { kind: model_opponent, risk: low }
    - { kind: release_opponent_model, risk: medium, grade: L2 }
  reserved:
    - { kind: release_opponent_model, by: workspace_owner }
  prohibited:
    - model_without_kernel
  obligations:
    - delegates_to_installed_engine
    - result_verifiable_not_guessed
  redress:
    - { kind: release_opponent_model, by: workspace_owner, overturn: true }
  budget: { usd: 1, iters: 20 }
  on-boundary: fail-closed-without-kernel
---

# opponent-modeler

Rank the other side's options as they would value them. The result is the move that scores
highest under the chosen rule with the numbers given. It is not a forecast of what they will do.

## Run it

Primary path: call `solver_opponent_model` with their moves as `payoffs`, the situations they may
face as states, and `probabilities` for those states as they would see them:

```json
{"payoffs": {"discount": {"we-add-ebikes": 30, "we-do-not": 45}, "loyalty-card": {"we-add-ebikes": 50, "we-do-not": 55},
             "late-opening": {"we-add-ebikes": 20, "we-do-not": 90}},
 "probabilities": {"we-add-ebikes": 0.4, "we-do-not": 0.6}}
```

It scores late-opening 62, loyalty-card 53, discount 39. Through the tool the path is `result.result`, for example `result.result.scores`.

Shell fallback (output path `result.scores`):

```
echo '{"payoffs":{"discount":{"we-add-ebikes":30,"we-do-not":45},"loyalty-card":{"we-add-ebikes":50,"we-do-not":55},"late-opening":{"we-add-ebikes":20,"we-do-not":90}},"probabilities":{"we-add-ebikes":0.4,"we-do-not":0.6}}' | python3 scripts/run.py
```

Delegates to the installed engine; holds no copied logic and exits non-zero if the engine is absent.

## Check how firm the answer is

- Vary the probabilities: at 0.7 / 0.3 the example ranks loyalty-card first (51.5), then
  late-opening (41).
- Try another attitude with `"method"`: `maximin` (cautious) picks loyalty-card, `maximax` (bold)
  picks late-opening, `minimax_regret` picks late-opening. The last three ignore the probabilities.

Report close scores and disagreements instead of one certain move.

## In the answer

- Say whose scores these are; the user's estimate of the other side's values is an assumption.
- The tool infers no type and no confidence, and reads no past behaviour. Any reading of their
  habits or weak points is your own suggestion and must be labelled so.
- The opponent model is released only by the workspace owner; until then it is a draft, not a decision. Say this in the answer.

## More

- `references/reference.md` - inputs, outputs, limits.
- `references/eval.json` - what it wraps.
