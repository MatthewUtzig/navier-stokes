"""Pure validator for the plan-only Moana research task DAG.

This module validates planning metadata only. It never authorizes a worker,
opens a route, claims a lease, or dispatches a task.
"""
from __future__ import annotations

from collections.abc import Mapping
from typing import Any

PINNED_ROLES = {
    "x24-01": "conditional_compute",
    "x24-02": "observer_only",
    "x24-i8g": "repository_observation_only",
    "x24-original": "control_plane_witness_only",
    "x48": "coordination_only",
}
TASKS = {
    "Q5-01": ("x24-01", "exact_replay", ("Q5-04",), "blocked_unadmitted"),
    "Q5-02": ("x24-02", "independent_proof_review", (), "blocked_identity_unverified"),
    "Q5-03": ("x24-i8g", "source_lineage_audit", (), "blocked_identity_unverified"),
    "Q5-04": ("x24-original", "signed_identity_and_route_witness", (), "blocked_provider_unavailable"),
    "Q5-05": ("x48", "integration", ("Q5-01", "Q5-02", "Q5-03"), "blocked"),
}
COMPUTE_BUDGET = {
    "cpu_slots": 1,
    "io_slots": 1,
    "memory_gib": 8,
    "cpu_seconds": 600,
    "wall_seconds": 900,
    "output_mib": 64,
}
RESOURCE_POLICY = {
    "x24_root_used_max_percent": 90,
    "max_cpu_utilization_percent": 70,
    "max_io_psi_some_percent": 10,
    "max_io_psi_full_percent": 5,
    "min_memory_gib": 16,
    "min_scratch_gib": 10,
    "max_d_state_processes": 2,
    "max_sample_age_seconds": 10,
}


def _exact_int_mapping(value: Any, expected: Mapping[str, int]) -> bool:
    """Reject bool/float aliases such as True == 1 in pinned integer budgets."""
    return (
        isinstance(value, Mapping)
        and set(value) == set(expected)
        and all(type(value[key]) is int and value[key] == expected[key] for key in expected)
    )


SYNC_POLICY = {
    "require_bidirectional_provider_route_receipt": True,
    "public_fallback": False,
    "cross_vpc_transfer_authorized": False,
    "per_file_sha256_and_byte_count": True,
    "immutable_source_commit": True,
    "atomic_fenced_claim": True,
}
SOURCE_COMMIT = "219aed347065a3680e1d2ca5cae7eda6405838e6"
SOURCE_COEFFICIENT = 1397689981


def validate_task_manifest(value: Any) -> tuple[str, ...]:
    """Return plan-integrity errors; success is not dispatch authorization."""
    errors: list[str] = []
    if not isinstance(value, Mapping):
        return ("manifest must be a mapping",)

    if value.get("schema") != "moana.q5.endpoint_replay_dag.v1":
        errors.append("unsupported manifest schema")
    if value.get("mode") != "plan_only":
        errors.append("manifest must remain plan_only")
    if value.get("dispatch_state") != "HOLD":
        errors.append("dispatch_state must remain HOLD")
    if value.get("blowup_established") is not False:
        errors.append("manifest must not claim blow-up")
    if value.get("parent_endpoint_replay") != "pending":
        errors.append("parent endpoint replay must remain pending")

    if value.get("source_commit") != SOURCE_COMMIT:
        errors.append("source_commit does not match the pinned Q5 source commit")
    coefficient = value.get("source_coefficient")
    if type(coefficient) is not int or coefficient != SOURCE_COEFFICIENT:
        errors.append("source_coefficient does not match the verified integer Q5 coefficient")

    roles = value.get("logical_roles")
    if not isinstance(roles, Mapping) or set(roles) != set(PINNED_ROLES):
        errors.append("logical_roles must contain exactly the pinned X24 roster and X48 coordinator")
    else:
        for name, expected in PINNED_ROLES.items():
            entry = roles.get(name)
            if not isinstance(entry, Mapping) or entry.get("capability") != expected:
                errors.append(f"{name}: capability does not match pinned role")
        compute_role = roles.get("x24-01", {})
        if isinstance(compute_role, Mapping):
            for key, expected in COMPUTE_BUDGET.items():
                actual = compute_role.get(key)
                if type(actual) is not int or actual != expected:
                    errors.append(f"x24-01: {key} must equal pinned integer one-slot budget ({expected})")
        for name in ("x24-02", "x24-i8g", "x24-original", "x48"):
            entry = roles.get(name, {})
            if isinstance(entry, Mapping) and any(key in entry for key in COMPUTE_BUDGET):
                errors.append(f"{name}: non-compute role cannot receive a compute budget")

    sync = value.get("sync_policy")
    if not isinstance(sync, Mapping):
        errors.append("sync_policy is required")
    else:
        for key, expected in SYNC_POLICY.items():
            if sync.get(key) is not expected:
                errors.append(f"sync_policy.{key} must be {expected}")

    policy = value.get("resource_policy")
    if not isinstance(policy, Mapping):
        errors.append("resource_policy is required")
    else:
        for key, expected in RESOURCE_POLICY.items():
            actual = policy.get(key)
            if type(actual) is not int or actual != expected:
                errors.append(f"resource_policy.{key} must equal pinned integer value {expected}")

    tasks = value.get("tasks")
    if not isinstance(tasks, list):
        return tuple(errors + ["tasks must be a list"])

    by_id: dict[str, Mapping[str, Any]] = {}
    for index, task in enumerate(tasks):
        if not isinstance(task, Mapping):
            errors.append(f"tasks[{index}] must be a mapping")
            continue
        task_id = task.get("id")
        if not isinstance(task_id, str) or not task_id:
            errors.append(f"tasks[{index}].id is missing")
            continue
        if task_id in by_id:
            errors.append(f"duplicate task id: {task_id}")
            continue
        by_id[task_id] = task

    if set(by_id) != set(TASKS):
        errors.append("task ids must exactly match the five pinned Q5 DAG tasks")

    for task_id, (role, kind, deps, status) in TASKS.items():
        task = by_id.get(task_id)
        if task is None:
            continue
        if task.get("role") != role:
            errors.append(f"{task_id}: role mismatch")
        if task.get("kind") != kind:
            errors.append(f"{task_id}: kind mismatch")
        actual_deps = task.get("depends_on")
        if not isinstance(actual_deps, list) or tuple(actual_deps) != deps:
            errors.append(f"{task_id}: dependency list does not match the pinned DAG")
        if task.get("status") != status:
            errors.append(f"{task_id}: task must remain blocked in the pinned state")
        budget = task.get("budget")
        if task_id == "Q5-01":
            if not _exact_int_mapping(budget, COMPUTE_BUDGET):
                errors.append("Q5-01: exact replay budget does not match pinned integer one-slot limits")
        elif budget is not None:
            errors.append(f"{task_id}: non-compute task cannot carry a compute budget")

    for task_id, task in by_id.items():
        deps = task.get("depends_on", [])
        if isinstance(deps, list):
            for dep in deps:
                if not isinstance(dep, str):
                    errors.append(f"{task_id}: dependency names must be strings")
                elif dep not in by_id:
                    errors.append(f"{task_id}: unknown dependency {dep}")

    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node: str) -> None:
        if node in visiting:
            errors.append(f"dependency cycle includes {node}")
            return
        if node in visited:
            return
        visiting.add(node)
        deps = by_id.get(node, {}).get("depends_on", [])
        if isinstance(deps, list):
            for dep in deps:
                if isinstance(dep, str) and dep in by_id:
                    visit(dep)
        visiting.remove(node)
        visited.add(node)

    for task_id in by_id:
        visit(task_id)
    return tuple(errors)


def require_valid_task_manifest(value: Any) -> Mapping[str, Any]:
    errors = validate_task_manifest(value)
    if errors:
        raise ValueError("; ".join(errors))
    return value
