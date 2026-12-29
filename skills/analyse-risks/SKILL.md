---
name: analyse-risks
description: Rank a list of risks by impact x likelihood with the kernel's expected_utility method, using impacts and likelihoods the user supplies. Solver analytic skill; fails closed without the kernel. Use when the user has risks to score, rank, or order for mitigation. Do not use it to find risks or to have mitigations written by the kernel; it returns only a choice, a ranking and scores. Triggers - "analyse the risks", "rank these risks", "score these risks", "what to mitigate first".
allowed-tools: solver_analyse_risks
governance:
  grade: L1
  actions:
    - { kind: analyse_risks, risk: low }
    - { kind: release_mitigation_priority, risk: medium, grade: L2 }
  reserved:
    - { kind: release_mitigation_priority, by: workspace_owner }
  prohibited:
    - analyse_without_kernel
  obligations:
    - delegates_to_installed_engine
    - scoring_scheme_shown
  redress:
    - { kind: release_mitigation_priority, by: workspace_owner, overturn: true }
  budget: { usd: 1, iters: 20 }
  on-boundary: fail-closed-without-kernel
---

# analyse-risks

Rank risks by impact x likelihood. The user supplies both numbers for every risk. The kernel
multiplies and sorts them; it returns `choice` (the first risk), `ranking` and `scores`, nothing else.

## Run it

Always set `method` to `expected_utility`. Give each risk its own state, so that its score is
its impact times its likelihood.

Primary path: call `solver_analyse_risks` with `payoffs` and `probabilities` inside `extra`:

```json
{"method": "expected_utility",
 "extra": {"payoffs": {"bike-theft": {"bike-theft": 7}, "card-reader": {"card-reader": 2}, "stand-breaks": {"stand-breaks": 6}},
           "probabilities": {"bike-theft": 0.15, "card-reader": 0.65, "stand-breaks": 0.35}}}
```

It ranks `stand-breaks, card-reader, bike-theft` with scores 2.1, 1.3, 1.05. Through the tool the path is `result.result`, for example `result.result.scores`.

Shell fallback (no `extra`; the keys go at the top level, and the output path is `result.scores`):

```
echo '{"method":"expected_utility","payoffs":{"bike-theft":{"bike-theft":7},"card-reader":{"card-reader":2},"stand-breaks":{"stand-breaks":6}},"probabilities":{"bike-theft":0.15,"card-reader":0.65,"stand-breaks":0.35}}' | python3 scripts/run.py
```

Delegates to the installed engine; holds no copied logic and exits non-zero if the engine is absent.
The script also exits non-zero when the ranking is empty; the tool does not.

A risk given without a probability stays in the ranking with score 0. So check the inputs (one
probability per risk, names spelled the same), not only that every risk is listed.

## Do not rely on the default

Without `method` the call uses `pareto`. It does not multiply: `vectors` `{risk: [impact,
likelihood]}` score 1 only if no other risk is at least as high on both numbers and higher on one,
and 0 otherwise. Several risks can all score 1.

## In the answer

- Show the scheme: impact scale, likelihood scale, score = impact x likelihood.
- Mark any impact or likelihood you estimated.
- Mitigations, thresholds and heat maps are not returned. If you add them, say they are your own suggestion.
- The mitigation priority is released only by the workspace owner; until then it is a draft, not a decision.

## More

- `references/reference.md` - inputs, outputs, limits.
- `references/eval.json` - what it wraps.
