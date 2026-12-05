#!/usr/bin/env python3
"""Fail-closed validation for the Moana Navier--Stokes task manifest.

This validates a proposed queue and an admission snapshot. It never dispatches
jobs and never treats an online SSH endpoint as an admitted worker.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
REQUIRED_GATES = (
    "canonical_identity_verified",
    "signed_roster_verified",
    "worker_config_present",
    "enrollment_token_valid",
    "worker_service_active",
    "persistent_mount_verified",
    "private_vpc_path_verified",
    "resource_budget_verified",
)


def load_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot load {path.name}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must contain a JSON object")
    return value


def validate(topology: dict[str, Any], queue: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if topology.get("schema_version") != 2:
        errors.append("topology schema_version must be 2")
    if topology.get("project") != queue.get("project"):
        errors.append("topology/queue project mismatch")

    pools = {p.get("id"): p for p in topology.get("pools", [])}
    if len(pools) != len(topology.get("pools", [])):
        errors.append("duplicate or missing pool id")

    workers: dict[str, dict[str, Any]] = {}
    for pool_id, pool in pools.items():
        for worker in pool.get("workers", []):
            wid = worker.get("id")
            if not wid or wid in workers:
                errors.append(f"duplicate or missing worker id: {wid}")
                continue
            gates = worker.get("admission_gates", {})
            missing = [gate for gate in REQUIRED_GATES if gate not in gates]
            if missing:
                errors.append(f"{wid}: missing admission gates: {', '.join(missing)}")
            all_gates = not missing and all(gates.get(g) is True for g in REQUIRED_GATES)
            should_be_eligible = worker.get("host_binding_verified") is True and all_gates
            if worker.get("eligible") is not should_be_eligible:
                errors.append(f"{wid}: eligible flag does not match verified admission gates")
            workers[wid] = {**worker, "pool": pool_id}

    for pool_id, pool in pools.items():
        coordinator = pool.get("coordinator")
        if coordinator is not None and coordinator not in workers:
            errors.append(f"{pool_id}: unknown coordinator worker {coordinator}")

    limits = queue.get("dispatch_policy", {})
    task_ids: set[str] = set()
    allowed_status = {"queued", "running", "completed", "blocked"}
    dispatch_enabled = topology.get("dispatch_enabled") is True
    hub = topology.get("hub", {})

    if dispatch_enabled:
        if hub.get("role_confirmed") is not True:
            errors.append("dispatch enabled without confirmed x48 hub identity")
        if hub.get("coordinator_service_active") is not True:
            errors.append("dispatch enabled without active authenticated hub coordinator")
        if hub.get("moana_config_present") is not True:
            errors.append("dispatch enabled without hub Moana configuration")
        if not workers or any(w.get("eligible") is not True for w in workers.values()):
            errors.append("dispatch enabled while one or more workers are not admitted")
        for pool_id, pool in pools.items():
            coordinator = pool.get("coordinator")
            if coordinator is not None and workers.get(coordinator, {}).get("eligible") is not True:
                errors.append(f"{pool_id}: coordinator {coordinator} is not admitted")
        if topology.get("cross_vpc_policy", {}).get("direct_x24_x48_data_plane") is not False:
            errors.append("direct x24/x48 data plane must remain disabled")

    for task in queue.get("tasks", []):
        tid = task.get("id", "<missing-id>")
        if tid in task_ids:
            errors.append(f"duplicate task id: {tid}")
        task_ids.add(tid)
        wid = task.get("preferred_worker")
        worker = workers.get(wid)
        if worker is None:
            errors.append(f"{tid}: unknown worker {wid}")
            continue
        if task.get("pool") not in pools:
            errors.append(f"{tid}: unknown pool {task.get('pool')}")
        elif worker["pool"] != task["pool"]:
            errors.append(f"{tid}: worker {wid} is not in pool {task['pool']}")
        if task.get("status") not in allowed_status:
            errors.append(f"{tid}: invalid status {task.get('status')}")
        if dispatch_enabled and task.get("status") == "running" and worker.get("eligible") is not True:
            errors.append(f"{tid}: running task assigned to an unadmitted worker")
        if not dispatch_enabled and task.get("status") == "running":
            errors.append(f"{tid}: running task forbidden while dispatch is disabled")
        if task.get("cpu_slots", 0) > limits.get("cpu_slots_per_job", float("inf")):
            errors.append(f"{tid}: cpu_slots exceeds dispatch policy")
        for field in ("max_memory_gib", "max_cpu_seconds", "max_wall_seconds"):
            if task.get(field, 0) > limits.get(field, float("inf")):
                errors.append(f"{tid}: {field} exceeds dispatch policy")
            if task.get(field, 0) > worker.get(field, float("inf")):
                errors.append(f"{tid}: {field} exceeds worker {wid} budget")

    if limits.get("max_concurrent_jobs_per_worker") != 1:
        errors.append("dispatch must limit each worker to one concurrent job")
    cross = topology.get("cross_vpc_policy", {})
    if cross.get("direct_x24_x48_data_plane") is not False:
        errors.append("cross-VPC direct data plane must remain disabled")
    if cross.get("cross_vpc_payloads") != "github-metadata-only":
        errors.append("cross-VPC payload policy must be github-metadata-only")
    if limits.get("cross_vpc_payloads") != "github-metadata-only":
        errors.append("queue cross-VPC payload policy must be github-metadata-only")
    return errors


def main() -> None:
    try:
        topology = load_json(ROOT / "topology.json")
        queue = load_json(ROOT / "tasks" / "queue.json")
    except ValueError as exc:
        raise SystemExit(f"INVALID MOANA QUEUE:\n- {exc}") from exc
    errors = validate(topology, queue)
    if errors:
        raise SystemExit("INVALID MOANA QUEUE:\n- " + "\n- ".join(errors))
    admitted = sum(
        1 for pool in topology["pools"] for worker in pool["workers"]
        if worker.get("eligible") is True
    )
    if topology.get("dispatch_enabled") is True:
        print(f"VALID AND ADMITTED: {len(queue['tasks'])} tasks, {admitted} workers")
    else:
        print(f"VALID PROPOSAL ONLY: {len(queue['tasks'])} tasks, {admitted} admitted workers; dispatch disabled")


if __name__ == "__main__":
    main()
