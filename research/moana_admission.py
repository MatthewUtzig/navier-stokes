"""Fail-closed admission and dispatch planning for the Moana research runtime.

This module evaluates worker readiness only. It does not contact hosts, launch
processes, transfer artifacts, or perform Git operations.

Boolean attestation fields are trusted only when populated by the authenticated
control plane after signature, identity, route, and lease verification. They
must never be copied from an untrusted worker-supplied JSON payload.
"""
from __future__ import annotations

import math
from typing import Any, Mapping, Sequence


def _is_finite_nonnegative(value: Any) -> bool:
    if isinstance(value, bool):
        return False
    if isinstance(value, int):
        return value >= 0
    return isinstance(value, float) and math.isfinite(value) and value >= 0


def _section(policy: Mapping[str, Any], key: str, blockers: list[str]) -> Mapping[str, Any]:
    value = policy.get(key, {})
    if not isinstance(value, Mapping):
        blockers.append(f"invalid_policy:{key}")
        return {}
    return value


def _positive_int(value: Any) -> bool:
    return type(value) is int and value > 0


def _nonnegative_int(value: Any) -> bool:
    return type(value) is int and value >= 0


def _policy_bool(
    section: Mapping[str, Any],
    key: str,
    default: bool,
    blockers: list[str],
) -> bool:
    value = section.get(key, default)
    if type(value) is not bool:
        blockers.append(f"invalid_policy:{key}")
        return default
    return value


def _policy_limit(
    section: Mapping[str, Any],
    key: str,
    blockers: list[str],
    *,
    strictly_positive: bool = False,
) -> int | float | None:
    value = section.get(key)
    if not _is_finite_nonnegative(value) or (strictly_positive and value <= 0):
        blockers.append(f"invalid_policy:{key}")
        return None
    return value


def _check_metric(
    worker: Mapping[str, Any],
    field: str,
    limit: float | None,
    blockers: list[str],
    *,
    missing_code: str,
    over_code: str | None = None,
    below_code: str | None = None,
    minimum: bool = False,
) -> None:
    value = worker.get(field)
    if not _is_finite_nonnegative(value):
        blockers.append(missing_code)
    elif limit is not None:
        if minimum and value < limit:
            blockers.append(below_code or f"{field}_below_minimum")
        elif not minimum and value > limit:
            blockers.append(over_code or f"{field}_over_limit")


def evaluate_worker(worker: Mapping[str, Any], policy: Mapping[str, Any]) -> dict[str, Any]:
    """Return an admission decision and explicit blockers for one worker."""
    blockers: list[str] = []
    if not isinstance(worker, Mapping):
        return {
            "worker_id": "unidentified",
            "admitted": False,
            "blockers": ["invalid_worker_record"],
        }
    if not isinstance(policy, Mapping):
        return {
            "worker_id": str(worker.get("worker_id", "unidentified")),
            "admitted": False,
            "blockers": ["invalid_policy"],
        }

    admission = _section(policy, "admission", blockers)
    pool = _section(policy, "worker_pool", blockers)
    transport = _section(policy, "transport", blockers)
    deployment = _section(policy, "deployment_state", blockers)

    worker_id = worker.get("worker_id")
    if not isinstance(worker_id, str) or not worker_id.strip() or worker_id.strip().lower() == "unidentified":
        blockers.append("worker_identity_missing")
        worker_id = "unidentified"
    else:
        worker_id = worker_id.strip()

    dispatch_enabled = _policy_bool(deployment, "dispatch_enabled", False, blockers)
    if not dispatch_enabled:
        blockers.append("dispatch_disabled")
    if _policy_bool(pool, "require_authenticated_registration", True, blockers) and worker.get("registered") is not True:
        blockers.append("worker_not_authenticated_registered")
    if _policy_bool(pool, "require_identity_attestation", True, blockers) and worker.get("identity_attestation_verified") is not True:
        blockers.append("worker_identity_attestation_not_verified")
    if _policy_bool(pool, "require_signed_heartbeat", True, blockers) and worker.get("signed_heartbeat_verified") is not True:
        blockers.append("signed_heartbeat_not_verified")

    if _policy_bool(admission, "require_private_route", True, blockers) and worker.get("private_route_verified") is not True:
        blockers.append("private_route_not_verified")
    if _policy_bool(admission, "require_private_application_handshake", True, blockers) and worker.get("private_application_handshake") is not True:
        blockers.append("private_application_handshake_not_verified")
    if _policy_bool(admission, "require_verified_transfer_cost_path", True, blockers) and worker.get("transfer_cost_path_verified") is not True:
        blockers.append("transfer_cost_path_not_verified")
    if _policy_bool(admission, "require_same_availability_zone", False, blockers) and worker.get("same_availability_zone") is not True:
        blockers.append("availability_zone_policy_not_met")
    allow_public = _policy_bool(transport, "allow_public_worker_hub_traffic", False, blockers)
    if not allow_public and worker.get("public_route_used") is not False:
        blockers.append("public_route_not_excluded")

    if _policy_bool(admission, "require_persistent_scratch_mount", True, blockers) and worker.get("scratch_mount_verified") is not True:
        blockers.append("persistent_scratch_mount_not_verified")

    load_limit = _policy_limit(admission, "max_load1_per_vcpu", blockers)
    memory_min = _policy_limit(admission, "min_available_memory_gib", blockers, strictly_positive=True)
    scratch_min = _policy_limit(admission, "min_scratch_free_gib", blockers, strictly_positive=True)
    _check_metric(
        worker, "load1_per_vcpu", load_limit, blockers,
        missing_code="load_average_telemetry_missing",
        over_code="load_average_per_vcpu_over_limit",
    )
    _check_metric(
        worker, "available_memory_gib", memory_min, blockers,
        missing_code="available_memory_telemetry_missing",
        below_code="available_memory_below_minimum",
        minimum=True,
    )
    _check_metric(
        worker, "scratch_free_gib", scratch_min, blockers,
        missing_code="scratch_capacity_telemetry_missing",
        below_code="scratch_capacity_below_minimum",
        minimum=True,
    )

    if _policy_bool(admission, "require_cpu_pressure_telemetry", True, blockers):
        cpu_limit = _policy_limit(admission, "max_cpu_psi_some_avg10_percent", blockers)
        _check_metric(
            worker, "cpu_psi_some_avg10_percent", cpu_limit, blockers,
            missing_code="cpu_pressure_telemetry_missing",
            over_code="cpu_pressure_over_limit",
        )
    if _policy_bool(admission, "require_io_pressure_telemetry", True, blockers):
        io_limit = _policy_limit(admission, "max_io_psi_some_avg10_percent", blockers)
        _check_metric(
            worker, "io_psi_some_avg10_percent", io_limit, blockers,
            missing_code="io_pressure_telemetry_missing",
            over_code="io_pressure_over_limit",
        )
    if _policy_bool(admission, "require_io_full_pressure_telemetry", True, blockers):
        io_full_limit = _policy_limit(
            admission, "max_io_full_psi_avg10_percent", blockers
        )
        _check_metric(
            worker, "io_psi_full_avg10_percent", io_full_limit, blockers,
            missing_code="io_full_pressure_telemetry_missing",
            over_code="io_full_pressure_over_limit",
        )

    d_state_limit = admission.get("max_d_state_processes")
    if not _nonnegative_int(d_state_limit):
        blockers.append("invalid_policy:max_d_state_processes")
    d_state_processes = worker.get("d_state_processes")
    if not _nonnegative_int(d_state_processes):
        blockers.append("d_state_telemetry_missing_or_invalid")
    elif _nonnegative_int(d_state_limit) and d_state_processes > d_state_limit:
        blockers.append("d_state_processes_over_limit")

    telemetry_age_limit = _policy_limit(
        admission, "max_telemetry_age_seconds", blockers, strictly_positive=True
    )
    heartbeat_age_limit = _policy_limit(
        admission, "max_heartbeat_age_seconds", blockers, strictly_positive=True
    )
    _check_metric(
        worker, "telemetry_age_seconds", telemetry_age_limit, blockers,
        missing_code="telemetry_freshness_missing",
        over_code="telemetry_stale",
    )
    _check_metric(
        worker, "heartbeat_age_seconds", heartbeat_age_limit, blockers,
        missing_code="heartbeat_freshness_missing",
        over_code="heartbeat_stale",
    )

    active_jobs = worker.get("active_jobs")
    max_jobs = pool.get("max_jobs_per_worker", 1)
    if not _nonnegative_int(active_jobs):
        blockers.append("active_job_count_missing_or_invalid")
    elif not _positive_int(max_jobs):
        blockers.append("invalid_policy:max_jobs_per_worker")
    elif active_jobs >= max_jobs:
        blockers.append("worker_job_slots_full")

    cpu_slots = worker.get("cpu_slots_available")
    required_slots = pool.get("max_cpu_slots_per_worker", 1)
    if not _nonnegative_int(cpu_slots):
        blockers.append("cpu_slot_telemetry_missing_or_invalid")
    elif not _positive_int(required_slots):
        blockers.append("invalid_policy:max_cpu_slots_per_worker")
    elif cpu_slots < required_slots:
        blockers.append("cpu_slots_insufficient")

    if worker.get("plugin_abi_compatible") is not True:
        blockers.append("plugin_abi_not_verified")
    if worker.get("kernel_sha256_verified") is not True:
        blockers.append("kernel_digest_not_verified")

    return {
        "worker_id": worker_id,
        "admitted": not blockers,
        "blockers": blockers,
    }


def plan_dispatch(
    workers: Sequence[Mapping[str, Any]],
    policy: Mapping[str, Any],
    current_running_jobs: int = 0,
) -> dict[str, Any]:
    """Return a bounded dispatch plan; never starts or contacts a worker."""
    if not isinstance(policy, Mapping):
        return {"assignments": [], "eligible": [], "reason": "invalid_policy"}
    if type(current_running_jobs) is not int or current_running_jobs < 0:
        return {"assignments": [], "eligible": [], "reason": "invalid_current_running_jobs"}
    if not isinstance(workers, Sequence) or isinstance(workers, (str, bytes)):
        return {"assignments": [], "eligible": [], "reason": "invalid_worker_list"}

    deployment = policy.get("deployment_state", {})
    control = policy.get("control_plane", {})
    if not isinstance(deployment, Mapping) or not isinstance(control, Mapping):
        return {"assignments": [], "eligible": [], "reason": "invalid_policy"}
    dispatch_enabled = deployment.get("dispatch_enabled", False)
    operator_approval = deployment.get("operator_approval", False)
    if type(dispatch_enabled) is not bool or type(operator_approval) is not bool:
        return {"assignments": [], "eligible": [], "reason": "invalid_policy_dispatch_flags"}
    if dispatch_enabled is not True:
        return {"assignments": [], "eligible": [], "reason": "dispatch_disabled"}
    if operator_approval is not True:
        return {"assignments": [], "eligible": [], "reason": "operator_approval_required"}

    initial_cap = control.get("max_parallel_workers_initial")
    active_cap = control.get("max_parallel_workers_active", initial_cap)
    absolute_cap = control.get("max_parallel_workers_absolute", initial_cap)
    if not all(_nonnegative_int(value) for value in (initial_cap, active_cap, absolute_cap)):
        return {"assignments": [], "eligible": [], "reason": "invalid_policy_parallel_cap"}
    if initial_cap > absolute_cap or active_cap > absolute_cap:
        return {"assignments": [], "eligible": [], "reason": "invalid_policy_parallel_cap"}

    cap = min(active_cap, absolute_cap)
    free_slots = max(0, cap - current_running_jobs)

    decisions = [evaluate_worker(worker, policy) for worker in workers]
    counts: dict[str, int] = {}
    for decision in decisions:
        worker_id = decision["worker_id"]
        counts[worker_id] = counts.get(worker_id, 0) + 1
    for decision in decisions:
        if counts[decision["worker_id"]] > 1:
            decision["admitted"] = False
            decision["blockers"].append("duplicate_worker_id")

    by_id = {
        str(worker.get("worker_id", "unidentified")).strip(): worker
        for worker in workers
        if isinstance(worker, Mapping) and isinstance(worker.get("worker_id"), str)
    }
    eligible = [decision for decision in decisions if decision["admitted"]]
    eligible.sort(
        key=lambda decision: (
            by_id[decision["worker_id"]]["load1_per_vcpu"],
            decision["worker_id"],
        )
    )
    assignments = [decision["worker_id"] for decision in eligible[:free_slots]]

    return {
        "assignments": assignments,
        "eligible": [decision["worker_id"] for decision in eligible],
        "decisions": decisions,
        "parallel_cap": cap,
        "current_running_jobs": current_running_jobs,
        "reason": "admission_complete",
    }


def _nonblank_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_fleet_topology(
    coordinator: Mapping[str, Any] | None,
    workers: Sequence[Mapping[str, Any]],
    policy: Mapping[str, Any],
) -> dict[str, Any]:
    """Validate the authenticated X48 + exact four-X24 topology.

    This is a pure fail-closed validator. Its attestation fields must be
    supplied by the trusted control plane, never copied from worker JSON.
    It does not contact hosts, verify signatures, or authorize execution.
    """
    blockers: list[str] = []
    if not isinstance(policy, Mapping):
        return {"verified": False, "blockers": ["invalid_policy:topology"]}

    topology = _section(policy, "topology", blockers)
    required_count = topology.get("required_worker_count")
    if not _positive_int(required_count):
        blockers.append("invalid_policy:required_worker_count")
        required_count = 0

    expected_ids = topology.get("required_worker_ids")
    roster_valid = (
        isinstance(expected_ids, list)
        and len(expected_ids) == required_count
        and all(_nonblank_string(item) and item == item.strip() for item in expected_ids)
        and len(set(expected_ids)) == len(expected_ids)
    )
    if not roster_valid:
        blockers.append("canonical_worker_roster_unverified")
        expected_set: set[str] = set()
    else:
        expected_set = set(expected_ids)

    if _policy_bool(topology, "roster_attestation_verified", False, blockers) is not True:
        blockers.append("worker_roster_attestation_not_verified")

    coordinator_id = topology.get("coordinator_id")
    if not _nonblank_string(coordinator_id) or coordinator_id != coordinator_id.strip():
        blockers.append("coordinator_identity_missing")
        coordinator_id = None
    coordinator_role = topology.get("coordinator_role", "x48-coordinator")
    worker_role = topology.get("worker_role", "x24-worker")
    worker_architecture = topology.get("worker_architecture", "aarch64")
    if not all(_nonblank_string(value) for value in (
        coordinator_role, worker_role, worker_architecture
    )):
        blockers.append("invalid_policy:topology_roles_or_architecture")

    def required_topology_gate(key: str) -> bool:
        if topology.get(key) is not True:
            blockers.append(f"topology_requirement_not_enabled:{key}")
            return False
        return True

    # These are hard safety invariants, not operator-tunable optimizations.
    require_same_worker_vpc = required_topology_gate("require_same_worker_vpc")
    require_coordinator_separate_vpc = required_topology_gate(
        "require_coordinator_separate_vpc"
    )
    require_x24_mesh_route = required_topology_gate("require_x24_mesh_route")
    require_x48_private_route = required_topology_gate("require_x48_private_route")
    require_no_public_nat = required_topology_gate(
        "require_public_nat_fallback_excluded"
    )

    if not isinstance(coordinator, Mapping):
        blockers.append("coordinator_record_missing")
        coordinator_record: Mapping[str, Any] = {}
    else:
        coordinator_record = coordinator

    if coordinator_id is not None and coordinator_record.get("worker_id") != coordinator_id:
        blockers.append("coordinator_identity_mismatch")
    if coordinator_record.get("role") != coordinator_role:
        blockers.append("coordinator_role_mismatch")
    for field, code in (
        ("registered", "coordinator_not_authenticated_registered"),
        ("identity_attestation_verified", "coordinator_identity_attestation_not_verified"),
        ("signed_heartbeat_verified", "coordinator_signed_heartbeat_not_verified"),
        ("private_application_handshake", "coordinator_private_application_handshake_not_verified"),
        ("x48_x24_private_route_verified", "x48_x24_private_route_not_verified"),
        ("transfer_cost_path_verified", "coordinator_transfer_cost_path_not_verified"),
    ):
        if coordinator_record.get(field) is not True:
            blockers.append(code)
    if require_no_public_nat and coordinator_record.get("public_nat_fallback_excluded") is not True:
        blockers.append("coordinator_public_nat_fallback_not_excluded")
    if coordinator_record.get("public_route_used") is not False:
        blockers.append("coordinator_public_route_not_excluded")

    coordinator_vpc = coordinator_record.get("vpc_id")
    if not _nonblank_string(coordinator_vpc):
        blockers.append("coordinator_vpc_identity_missing")

    if not isinstance(workers, Sequence) or isinstance(workers, (str, bytes)):
        blockers.append("invalid_worker_list")
        worker_records: list[Mapping[str, Any]] = []
    else:
        worker_records = [w for w in workers if isinstance(w, Mapping)]
        if len(workers) != required_count:
            blockers.append("worker_roster_incomplete")
        if len(worker_records) != len(workers):
            blockers.append("invalid_worker_record")

    seen: list[str] = []
    worker_vpcs: set[str] = set()
    for worker in worker_records:
        worker_id = worker.get("worker_id")
        if not _nonblank_string(worker_id) or worker_id != worker_id.strip():
            blockers.append("worker_identity_missing")
            continue
        seen.append(worker_id)
        if roster_valid and worker_id not in expected_set:
            blockers.append("unexpected_worker_identity")
        if worker.get("role") != worker_role:
            blockers.append("worker_role_mismatch")
        if worker.get("architecture") != worker_architecture:
            blockers.append("worker_architecture_mismatch")
        worker_vpc = worker.get("vpc_id")
        if not _nonblank_string(worker_vpc):
            blockers.append("worker_vpc_identity_missing")
        else:
            worker_vpcs.add(worker_vpc)
        if require_x24_mesh_route and worker.get("x24_mesh_route_verified") is not True:
            blockers.append("x24_mesh_route_not_verified")
        if require_x48_private_route and worker.get("x48_x24_private_route_verified") is not True:
            blockers.append("x48_x24_private_route_not_verified")
        if require_no_public_nat and worker.get("public_nat_fallback_excluded") is not True:
            blockers.append("public_nat_fallback_not_excluded")
        if worker.get("transfer_cost_path_verified") is not True:
            blockers.append("transfer_cost_path_not_verified")

    if len(seen) != len(set(seen)):
        blockers.append("duplicate_worker_id")
    if roster_valid and expected_set - set(seen):
        blockers.append("canonical_worker_identity_missing")
    if require_same_worker_vpc and len(worker_vpcs) > 1:
        blockers.append("x24_workers_not_in_same_vpc")
    if (
        require_coordinator_separate_vpc
        and _nonblank_string(coordinator_vpc)
        and coordinator_vpc in worker_vpcs
    ):
        blockers.append("coordinator_worker_vpc_not_separated")

    return {
        "verified": not blockers,
        "blockers": sorted(set(blockers)),
        "coordinator_id": coordinator_id,
        "coordinator_vpc_id": coordinator_vpc if _nonblank_string(coordinator_vpc) else None,
        "worker_ids": sorted(set(seen)),
        "worker_vpc_ids": sorted(worker_vpcs),
        "required_worker_count": required_count,
    }


def plan_fleet_dispatch(
    coordinator: Mapping[str, Any] | None,
    workers: Sequence[Mapping[str, Any]],
    policy: Mapping[str, Any],
    current_running_jobs: int = 0,
) -> dict[str, Any]:
    """Apply the topology gate before the existing bounded worker planner."""
    topology = validate_fleet_topology(coordinator, workers, policy)
    if not topology["verified"]:
        return {
            "assignments": [],
            "eligible": [],
            "decisions": [],
            "reason": "topology_blocked",
            "topology": topology,
        }
    plan = plan_dispatch(workers, policy, current_running_jobs=current_running_jobs)
    plan["topology"] = topology
    return plan
