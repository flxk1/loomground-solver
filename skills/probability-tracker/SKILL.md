---
name: probability-tracker
description: Update a probability over an uncertain hypothesis by Bayes' rule from a stated prior and likelihoods, one piece of evidence per call. Solver analytic skill wrapping the loomground_solver kernel; fails closed without it. Use when the user has a prior and can say how likely each piece of evidence is with and without the hypothesis. Do not use it without those numbers. Triggers - "track the odds", "update the probability", "what's the likelihood now", "chances given this evidence".
allowed-tools: solver_probability
governance:
  grade: L1
  actions:
    - { kind: track_probability, risk: low }
    - { kind: release_probability_estimate, risk: medium, grade: L2 }
  reserved:
    - { kind: release_probability_estimate, by: workspace_owner }
  prohibited:
    - track_without_kernel
    - invent_a_prior
    - assert_unsupported_probability
  obligations:
    - delegates_to_installed_engine
    - absent_prior_disclosed
  redress:
    - { kind: release_probability_estimate, by: workspace_owner, overturn: true }
  budget: { usd: 1, iters: 20 }
  on-boundary: fail-closed-without-kernel
---

# probability-tracker

Keep a running estimate of how likely something is. Each call applies Bayes' rule once and
returns the new probabilities. It shows no working and stores nothing: you keep the running
value and the log.

## Run it

Primary path: call `solver_probability` with:

```json
{"prior": {"puncture": 0.15, "sound": 0.85},
 "likelihoods": {"puncture": {"low-reading": 0.9}, "sound": {"low-reading": 0.3}},
 "evidence": "low-reading"}
```

It returns `scores` puncture 0.346154, sound 0.653846. Through the tool the path is `result.result`, for example `result.result.scores`.

Shell fallback (output path `result.scores`):

```
echo '{"prior":{"puncture":0.15,"sound":0.85},"likelihoods":{"puncture":{"low-reading":0.9},"sound":{"low-reading":0.3}},"evidence":"low-reading"}' | python3 scripts/run.py
```

Delegates to the installed engine; holds no copied logic and exits non-zero if the engine is absent.

For the next piece of evidence, pass the returned `scores` as the new `prior`. With likelihoods
0.6 / 0.04 (a nail seen in the tyre) the example moves to puncture 0.888158.

The posterior is released as the standing estimate only by the workspace owner.

## When to use

- "What are the chances now, given this evidence?"
- Keeping a running estimate that updates as observations come in.

Do NOT invent a prior, and do NOT assert a probability the evidence does not support. If there is
no prior, say so and ask for one. Count the same evidence only once
yourself; the tool does not detect repeats.

## More

- `references/reference.md` - inputs, outputs, limits.
- `references/eval.json` - what it wraps.
