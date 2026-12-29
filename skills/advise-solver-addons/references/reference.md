# advise-solver-addons - reference

## How it runs — wraps the installed kernel, never re-implements it

The work is the `loomground_solver.addons.advise` public API. This skill builds the JSON
payload and reads the result; it holds no copied decision engine and fails closed if the
Solver package is absent or the payload is invalid.

## Inputs

- **policy** — `world_model.mode`, `world_model.threshold` (default 2), `metacognition.mode`,
  `metacognition.minimum_runs` (default 3). A mode that is not given is `off`, unless that block has
  `enabled: true`: then the world model is `required` and metacognition is `manual`.
- **problem** — the keys that are read: `as_of` or `reference_time`, `requires_current_state`,
  `evidence_refs`, `sources`, `claims_may_conflict`, `freshness_required`, `available_inputs`.
- **runs** — optional array of run records with the keys `run_id`, `scope_id`, `verified`,
  `proposal_reviewer`. Any other key is ignored without a warning (`scope` is not `scope_id`).
  Declare `verified: true` only after the host has verified the replay/signature.

Unknown keys in `policy`, `problem` and run records are ignored without a warning, so check the spelling.

## What it returns

`schema`, `recommendations` (first `world_model`, then `metacognition`) and, once at the top level,
`activation_performed`, always `false`. Each recommendation has:

- **addon**, **mode**.
- **eligible** — whether the policy and the counts allow it.
- **recommended** — world model: same as eligible; metacognition: only in `scheduled` mode.
- **score** — number of world-model signals, or number of verified runs.
- **threshold** — the configured threshold or minimum.
- **reasons** — short codes such as `multiple-sources` or `mixed-scopes`.
- **required_inputs**, **missing_inputs** — the latter is empty when not eligible.
- **expected_benefits**, **risks** — fixed lists for each add-on, not an assessment of the problem.
- **authorization_required** — always `true`.

## Guardrails

- **Provider-neutral.** Does not import, name, or select any graph, retriever, model,
  vector database, or storage provider.
- **Advice only.** Never retrieves evidence, inspects a graph, loads a provider, writes
  proposals, or activates an add-on.
- **No authorization.** A recommendation is not an authorization; the host must authorize
  and load its own configured provider separately.
- **Verification is host-asserted.** Does not infer verification from a signature; accepts
  `verified: true` only when the host has actually verified.
- **Fail closed.** Returns an error when the Solver is missing or the payload/mode is invalid.

## Pairing

This skill produces recommendations that a host or orchestrator may act on. It does not
depend on other Loomground skills but complements the analytic solver skills by advising
when their add-ons are useful.
