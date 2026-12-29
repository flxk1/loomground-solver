---
name: strategic-analysis
description: Rank the user's strategic options against the other side's possible moves, one decision rule per call, from payoffs the user supplies. Solver analytic skill; fails closed without the kernel. Use when the user can lay out options, rival moves and a value for each pairing. Do not use it for a Nash or other equilibrium, or to generate the options and payoffs. Triggers - "analyse this position", "what's my best move", "compare my options", "think through the strategy".
allowed-tools: solver_strategy
governance:
  grade: L1
  actions:
    - { kind: analyse_strategy, risk: low }
    - { kind: release_strategic_plan, risk: medium, grade: L2 }
  reserved:
    - { kind: release_strategic_plan, by: workspace_owner }
  prohibited:
    - analyse_without_kernel
  obligations:
    - delegates_to_installed_engine
    - decision_rules_shown
  redress:
    - { kind: release_strategic_plan, by: workspace_owner, overturn: true }
  budget: { usd: 1, iters: 20 }
  on-boundary: fail-closed-without-kernel
---

# strategic-analysis

Rank your options against what the other side may do. One call applies one decision rule and
returns `choice`, `ranking` and `scores`. Run several rules and compare.

## Run it

Primary path: call `solver_strategy` with your options as rows and their moves as states:

```json
{"payoffs": {"open-sundays": {"rival-discounts": 4,  "rival-expands": 22, "rival-idle": 64},
             "add-repairs":  {"rival-discounts": 18, "rival-expands": 26, "rival-idle": 33},
             "no-change":    {"rival-discounts": 21, "rival-expands": 21, "rival-idle": 21}}}
```

With method `minimax_regret` (lower is better): open-sundays 17, add-repairs 31, no-change 43.
Through the tool the path is `result.result`, for example `result.result.scores`.

Shell fallback (output path `result.scores`):

```
echo '{"payoffs":{"open-sundays":{"rival-discounts":4,"rival-expands":22,"rival-idle":64},"add-repairs":{"rival-discounts":18,"rival-expands":26,"rival-idle":33},"no-change":{"rival-discounts":21,"rival-expands":21,"rival-idle":21}}}' | python3 scripts/run.py
```

Delegates to the installed engine; holds no copied logic and exits non-zero if the engine is absent.

## Run the other rules too

Repeat the same input with `"method"`, and show a table of the choices:

| method | ranking in the example |
|---|---|
| `minimax_regret` (default) | open-sundays, add-repairs, no-change |
| `maximin` (worst case) | no-change, add-repairs, open-sundays |
| `maximax` (best case) | open-sundays, add-repairs, no-change |
| `hurwicz` (default `alpha` 0.5) | open-sundays, add-repairs, no-change |

Point out where they disagree. Change a value you are unsure of and run again: with 40 in place
of 64, `minimax_regret` puts add-repairs first.

## In the answer

- Name the rule behind every recommendation.
- Threats and opportunities are not returned. Read them from the payoff table and say it is your reading.
- No equilibrium is computed. Never present a rule's result as a Nash equilibrium.
- The strategic plan is released only by the workspace owner; until then it is a draft, not a decision.

## More

- `references/reference.md` - inputs, outputs, limits.
- `references/eval.json` - what it wraps.
