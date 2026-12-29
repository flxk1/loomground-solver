---
name: litigation-risk-assessor
description: Compare fighting and settling a dispute by expected value from amounts and probabilities the user supplies, via the kernel's decision methods. Solver analytic skill; an organisational assessment, not legal advice. Use when the user faces an actual or threatened dispute and has figures for the outcomes. Do not use it to judge the legal merits or to find the probabilities. Triggers - "assess litigation risk", "what's our exposure", "settle or fight", "expected value of the dispute".
allowed-tools: solver_litigation_risk
governance:
  grade: L1
  actions:
    - { kind: assess_litigation_risk, risk: low }
    - { kind: release_litigation_assessment, risk: medium, grade: L2 }
  reserved:
    - { kind: release_litigation_assessment, by: workspace_owner }
  prohibited:
    - assess_without_kernel
    - present_assessment_as_legal_advice
  obligations:
    - delegates_to_installed_engine
    - decision_rule_shown
  redress:
    - { kind: release_litigation_assessment, by: workspace_owner, overturn: true }
  budget: { usd: 1, iters: 20 }
  on-boundary: fail-closed-without-kernel
---

# litigation-risk-assessor

Put the choices (for example contest, compromise) against the outcomes as money values, and let the
kernel rank the choices. The values and probabilities come from the user. Higher is better, so
enter money paid as a negative number and include legal costs in each value yourself.

## Run it

Primary path: call `solver_litigation_risk` with:

```json
{"payoffs": {"contest": {"dismissed": -8, "upheld": -90}, "compromise": {"dismissed": -30, "upheld": -30}},
 "probabilities": {"dismissed": 0.75, "upheld": 0.25}}
```

With method `expected_utility` it ranks contest first: contest -28.5, compromise -30. Through the tool the path is `result.result`, for example `result.result.scores`.

Shell fallback (output path `result.scores`):

```
echo '{"payoffs":{"contest":{"dismissed":-8,"upheld":-90},"compromise":{"dismissed":-30,"upheld":-30}},"probabilities":{"dismissed":0.75,"upheld":0.25}}' | python3 scripts/run.py
```

Delegates to the installed engine; holds no copied logic and exits non-zero if the engine is absent.

## Show the downside with a second call

One call applies one rule. Add `"method"` to the same input, with the tool or the script:

- `maximin` - ranks by each choice's worst outcome; `scores` are those worst values
  (compromise -30, contest -90 in the example).
- `minimax_regret` - ranks by the largest regret; lower is better (compromise 22, contest 60).

Neither uses the probabilities. Run `maximin` every time and report the worst case beside the
expected value. If the rules disagree, as they do in this example, say so.

## Your own arithmetic, labelled as such

- Flip point: the two choices are equal when P(upheld) = (contest value if dismissed - compromise
  value) / (contest value if dismissed - contest value if upheld), here 22/82 = 0.27. Label it as
  your calculation. Calls at 0.26 (contest first) and 0.28 (compromise first) bracket it.
- Settlement range: on expected value alone, a settlement costing less than the expected cost of
  contesting (here 28.5) ranks above contesting. This is your reading, not a tool output, and not
  a prediction of what the other side accepts.
- Constraints that are not in the numbers are not checked by the tool.

The assessment is an organisational assessment, not legal advice, and is released only by the workspace owner.

## More

- `references/reference.md` - inputs, outputs, limits.
- `references/eval.json` - what it wraps.
