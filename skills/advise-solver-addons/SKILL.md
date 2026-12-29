---
name: advise-solver-addons
description: Deterministically assess whether a Loomground Solver problem benefits from the optional world-model add-on or whether verified historical runs are ready for metacognitive analysis. Use when users ask whether to enable Solver add-ons, need an explainable add-on recommendation, want required or missing inputs identified, or need provider-neutral activation guidance. Do not use it to select a graph, retriever, model, storage provider, or authorization mechanism.
allowed-tools: solver_advise_addons
governance:
  grade: L1
  actions:
    - { kind: advise_addons, risk: low }
  prohibited:
    - activate_addon
    - load_provider
    - write_proposal
    - inspect_graph
    - retrieve_evidence
    - name_provider_in_recommendation
    - convert_recommendation_to_authorization
    - claim_unverified_as_verified
    - choose_provider_on_activation
    - advise_without_solver
  obligations:
    - providers_kept_opaque
    - metadata_only_input
    - activation_performed_disclosed
    - host_authorizes_activation
  redress:
    - { kind: advise_addons, by: workspace_owner, overturn: true }
  budget: { usd: 1, iters: 20 }
  on-boundary: fail-closed-without-solver
---

# Advise Solver add-ons

Produce advice, never activation. Keep every graph, retrieval system, model,
database and product adapter opaque. Use only declared request/run metadata.

## Workflow

1. Build a JSON payload with `policy`, `problem`, and/or `runs`.
2. Call `solver_advise_addons` with that payload (primary path); its `result`
   is what the script prints. Shell fallback: run
   `python scripts/advise.py INPUT.json`, or pipe the payload on stdin.
3. Report each score, threshold, reason, required input and missing input.
4. State explicitly that `activation_performed` is false.
5. If activation is requested, require the host to authorize and load its own
   configured provider separately. Never choose one.

## Input

```json
{
  "policy": {
    "world_model": {"mode": "required", "threshold": 3},
    "metacognition": {"mode": "manual", "minimum_runs": 2}
  },
  "problem": {
    "requires_current_state": true,
    "evidence_refs": ["note:opening-hours"],
    "freshness_required": true,
    "available_inputs": ["context_provider"]
  },
  "runs": [
    {"run_id": "a", "scope_id": "bike-shop", "verified": true, "proposal_reviewer": "reviewer-1"},
    {"run_id": "b", "scope_id": "bike-shop", "verified": true}
  ]
}
```

Allowed world-model modes are `off`, `recommend`, and `required`. Allowed
metacognition modes are `off`, `manual`, and `scheduled`.

The advisor reads only these keys of a run record. Any other key is ignored
without a warning, so a run given with `scope` instead of `scope_id` falls into
the `default` scope and mixed projects are not noticed. Check the spelling:

- `verified` - JSON `true` counts the run; anything else does not.
- `scope_id` - the project the run belongs to. This exact name. Runs without it
  all count as one scope, `default`, so set it on every run.
- `proposal_reviewer` - who reviews proposals; without it on any record,
  `proposal-reviewer` is reported as missing when the add-on is eligible.
- `run_id` - your own label; not read.

Run records may declare `verified: true` only after the host has actually
verified the replay/signature. Do not infer verification from a signature.

With the payload above the call returns, among other fields: world model score 3 of threshold 3,
recommended, missing `reference_time`; metacognition score 2 of 2, eligible, not recommended
(`manual`); `activation_performed` false.

## Mathematics

World-model score:

```text
W = I(time-sensitive) + I(current-state-required) + I(external-evidence)
  + I(multiple-sources) + I(possible-conflict) + I(freshness-required)
```

Recommend when the configured mode is not `off` and `W >= threshold`.

Metacognition is eligible only when the number of declared verified records is
at least `minimum_runs` and those records occupy at most one `scope_id`. `manual`
mode is eligible but never automatically recommended. `scheduled` may be
recommended. This is deterministic counting, not model judgment.

## Hard boundaries

- Do not import or name a graph, orchestrator, world-model implementation,
  vector database, model vendor, or other provider in recommendation logic.
- Do not retrieve evidence, inspect a graph, load a provider, write proposals,
  or activate an add-on.
- Do not convert a recommendation into authorization.
- Do not claim records are verified unless a host verified them first.
- Fail closed when Solver is missing or the payload/mode is invalid.

The script delegates to the installed `loomground_solver.addons.advise` public
API. It does not contain a copied decision engine.
