# Moana validator patch guide

This is the source change applied and tested in the isolated Moana development copy. Apply it to the matching Moana release source, not to an installed hash-pinned release.

## 1. Add the X48-hub worker roster

Immediately after the existing CONTROL_PLANE_ONLY_WORKERS constant in federation_coordinator.py, add:

```python
# In the X48-hub topology, X48 is coordinator-only and the four X24 nodes compute.
X48_HUB_FOUR_X24_WORKER_IDS = frozenset({
    "x24-01", "x24-02", "x24-03", "x24-04"
})
```

## 2. Extend validate_policy

Replace the hard-coded coordinator check and retain the worker-map type check:

```python
coordinator_id = policy.get("coordinator_id")
if set(policy) != required or coordinator_id not in {"x24", "x48"}:
    raise ValueError("invalid federation policy")
workers = policy["workers"]
if not isinstance(workers, dict):
    raise ValueError("invalid worker policy")
if coordinator_id == "x48":
    if policy["schema"] != "moana.federation.policy.v2":
        raise ValueError("x48 coordinator requires schema v2")
    if set(workers) != X48_HUB_FOUR_X24_WORKER_IDS:
        raise ValueError("x48 coordinator requires exactly four x24 workers")
```

This is intentionally additive: the existing X24-coordinator policies remain valid. X48 is excluded from the worker map in the new topology, so it cannot be selected as a compute target.

## 3. Policy and tests

- Policy template: moana_x48_hub_four_x24_policy.template.json
- Focused tests: test_moana_x48_hub_four_x24_policy.py
- Run with PYTHONPATH pointing to the patched Moana release directory:
  `python3 -m unittest -v test_moana_x48_hub_four_x24_policy.py test_three_x24_worker_matrix.py`

The focused run completed 11 tests successfully in the isolated development copy. Do not activate the policy until real machine IDs, worker credentials, dedicated scratch mounts and the X48 coordinator service configuration are provisioned.
