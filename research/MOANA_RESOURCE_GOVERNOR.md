# Moana resource governor

`moana_resource_governor.py` is a pure per-worker budget recommender. It does not authenticate workers, authorize task dispatch, launch or kill processes, transfer artifacts, or change host configuration. Call it only after the separate Moana identity, signed-heartbeat, route, ABI, and task-admission gates pass.

The input is a normalized, timestamped telemetry snapshot. Missing, malformed, boolean-as-number, non-finite, stale, negative, or out-of-range values fail closed. Hard CPU/I/O stalls, D-state processes, critical memory/scratch pressure, critical root-disk pressure, or excessive load pause all new work. Soft pressure throttles new CPU/I/O task caps. Active job counts are subtracted from the caps; existing jobs are never killed. For each class the configured throttled cap must be no greater than its normal cap (including disabled classes); an invalid cap ordering pauses both classes. With the same active count N, max(0, throttled_cap-N) cannot exceed max(0, normal_cap-N). Integer telemetry counters are preserved exactly instead of rounded through a binary float. These checks are budget invariants, not authentication or replay protection.

The governor has load hysteresis: normal mode uses the normal load watermark, while a throttled/paused worker must remain below the lower resume watermark for three consecutive healthy samples before normal budgets return. Soft pressure resets the recovery counter. The pure decision returns the next state for the caller to persist; no hidden state or timers are used.

`moana-resource-governor-policy.example.json` can be loaded with `json.load` and passed as `GovernorPolicy(**data)`. The default policy is conservative and must be calibrated against each worker class. A positive budget is not proof of worker identity, route safety, billing treatment, or operator approval.

Run the full Moana regression suite with:

```sh
PYTHONPATH=research python3 -B -m unittest discover -s research -p 'test_moana*.py' -v
```

The current fleet audit remains observation-only. This module does not enroll or enable any X24 worker.
