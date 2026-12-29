---
name: estimate-liability
description: Estimate the conditional probability of liability (or another adverse outcome) by Bayes' rule from a prior and likelihoods the user states, one evidence factor per call. Solver analytic skill wrapping the kernel's Bayesian method; an organisational estimate, not legal advice. Use when the user has a base rate and evidence factors with numbers. Do not use it without a prior and likelihoods, or to decide the legal question. Triggers - "how likely is liability", "exposure probability", "odds of an adverse finding".
allowed-tools: solver_estimate_liability
governance:
  grade: L1
  actions:
    - { kind: estimate_liability, risk: low }
    - { kind: release_liability_estimate, risk: medium, grade: L2 }
  reserved:
    - { kind: release_liability_estimate, by: workspace_owner }
  prohibited:
    - estimate_without_kernel
    - present_estimate_as_legal_advice
  obligations:
    - delegates_to_installed_engine
    - assumptions_shown
    - calibrated_range_reported
  redress:
    - { kind: release_liability_estimate, by: workspace_owner, overturn: true }
  budget: { usd: 1, iters: 20 }
  on-boundary: fail-closed-without-kernel
---

# estimate-liability

Update a stated base rate with one evidence factor. Each call returns one number per hypothesis,
not a range. The number is only as good as the prior and likelihoods put in.

## Run it

Primary path: call `solver_estimate_liability` with:

```json
{"prior": {"at-fault": 0.45, "not-at-fault": 0.55},
 "likelihoods": {"at-fault": {"photo": 0.55}, "not-at-fault": {"photo": 0.15}},
 "evidence": "photo"}
```

It returns `scores` at-fault 0.75, not-at-fault 0.25. Through the tool the path is `result.result`, for example `result.result.scores`.

Shell fallback (output path `result.scores`):

```
echo '{"prior":{"at-fault":0.45,"not-at-fault":0.55},"likelihoods":{"at-fault":{"photo":0.55},"not-at-fault":{"photo":0.15}},"evidence":"photo"}' | python3 scripts/run.py
```

Delegates to the installed engine; holds no copied logic and exits non-zero if the engine is absent.

## A range comes from repeated calls

The tool gives one point per call. The skill can give a sensitivity range over stated
assumptions: repeat the call with the likelihoods (and, if unsure, the prior) moved to other
values you can defend, and report the lowest and highest result. In the example above:

| likelihoods (at-fault / not-at-fault) | at-fault |
|---|---|
| 0.45 / 0.25 | 0.595588 |
| 0.55 / 0.15 | 0.75 |
| 0.65 / 0.05 | 0.914062 |

Report this as "60 % to 91 %, central 75 %", with the values you varied. It is not a
confidence interval. Calibration has not been established for this skill, so do not call the
range calibrated.

## More than one factor

Call once per factor and pass the returned `scores` as the next `prior`. In the example, a second
factor with likelihoods 0.5 / 0.2 takes 0.75 to 0.882353. Only chain factors that are
independent once the outcome is fixed. Count the same information only once.

## In the answer

- List the prior, each likelihood, its source, and which are guesses.
- List any factor you left out.
- The estimate is an organisational estimate, not legal advice, and is released only by the workspace owner.

## More

- `references/reference.md` - inputs, outputs, limits.
- `references/eval.json` - what it wraps.
