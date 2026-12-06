"""Fail-closed admission and dispatch planning for the Moana research runtime.

This module evaluates worker readiness only. It does not contact hosts, launch
processes, transfer artifacts, or perform Git operations.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
from typing import Any, Mapping, Sequence

_SHA256 = re.compile(r"^[0-9a-f]{64}$")


def _finite_number(value: Any) -> bool:
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        return False
    try:
        return math.isfinite(value)
    except (OverflowError, TypeError):
        return False


def evaluate_worker(worker: Mapping[str, Any], policy: Mapping[str, Any]) -> dict[str, Any]:
    """Return an admission decision and explicit blockers for one worker."""
    blockers: list[str] = []
    admission = policy.get("admission", {})
    pool = policy.get("worker_pool", {})
    transport = policy.get("transport", {})
    deployment = policy.get("deployment_state", {})

    worker_id = worker.get("worker_id")
    if not isinstance(worker_id, str) or not worker_id.strip():
        blockers.append("worker_id_missing_or_invalid")

    if not deployment.get("dispatch_enabled", False):
        blockers.append("dispatch_disabled")
    if pool.get("require_authenticated_registration", True) and worker.get("registered") is not True:
        blockers.append("worker_not_authenticated_registered")

    # These fields must be populated only from a coordinator-verified
    # enrollment/heartbeat receipt; this pure planner does not verify signatures.
    if pool.get("require_pinned_worker_key", True):
        key_fingerprint = worker.get("worker_key_fingerprint_sha256")
        if not isinstance(key_fingerprint, str) or not _SHA256.fullmatch(key_fingerprint):
            blockers.append("worker_key_fingerprint_missing_or_invalid")
        if worker.get("worker_key_pinned") is not True:
            blockers.append("worker_key_not_pinned")
    if pool.get("reject_revoked_workers", True) and worker.get("revoked") is not False:
        blockers.append("worker_revocation_state_unverified_or_revoked")

    # The coordinator pins the exact worker_id -> role map. A verifier must
    # validate the signed role attestation and bind it to the pinned worker key
    # and this canonical map digest before the pure planner can admit the role.
    if pool.get("require_pinned_worker_role_map", True):
        role_map = pool.get("pinned_worker_roles")
        role_map_valid = (
            isinstance(role_map, Mapping)
            and bool(role_map)
            and all(
                isinstance(mapped_id, str)
                and bool(mapped_id.strip())
                and isinstance(mapped_role, str)
                and bool(mapped_role.strip())
                for mapped_id, mapped_role in role_map.items()
            )
        )
        if not role_map_valid:
            blockers.append("pinned_worker_role_map_missing_or_invalid")
        else:
            role_map_digest = hashlib.sha256(
                json.dumps(
                    dict(role_map), sort_keys=True, separators=(",", ":")
                ).encode("utf-8")
            ).hexdigest()
            role = worker.get("role")
            expected_role = role_map.get(worker_id)
            if not isinstance(expected_role, str) or not expected_role.strip():
                blockers.append("worker_id_not_in_pinned_role_map")
            if not isinstance(role, str) or not role.strip():
                blockers.append("worker_role_missing_or_invalid")
            elif isinstance(expected_role, str) and role != expected_role:
                blockers.append("worker_role_mismatch")

            if worker.get("role_attestation_signature_valid") is not True:
                blockers.append("worker_role_attestation_not_verified")
            if worker.get("role_attestation_worker_id") != worker_id:
                blockers.append("worker_role_attestation_identity_mismatch")
            if worker.get("role_attestation_role") != role:
                blockers.append("worker_role_attestation_role_mismatch")
            role_key = worker.get("role_attestation_key_fingerprint_sha256")
            worker_key = worker.get("worker_key_fingerprint_sha256")
            if not isinstance(role_key, str) or role_key != worker_key:
                blockers.append("worker_role_attestation_key_mismatch")
            if worker.get("role_map_digest_sha256") != role_map_digest:
                blockers.append("worker_role_map_digest_mismatch")

    if admission.get("require_signed_worker_heartbeat", True):
        if worker.get("heartbeat_signature_valid") is not True:
            blockers.append("worker_heartbeat_signature_not_verified")
        if worker.get("heartbeat_worker_id") != worker.get("worker_id"):
            blockers.append("worker_heartbeat_identity_mismatch")
        heartbeat_fingerprint = worker.get("heartbeat_key_fingerprint_sha256")
        key_fingerprint = worker.get("worker_key_fingerprint_sha256")
        if not isinstance(heartbeat_fingerprint, str) or heartbeat_fingerprint != key_fingerprint:
            blockers.append("worker_heartbeat_key_mismatch")
        heartbeat_age = worker.get("heartbeat_age_seconds")
        max_heartbeat_age = admission.get("max_worker_heartbeat_age_seconds", 60)
        if not _finite_number(heartbeat_age) or heartbeat_age < 0:
            blockers.append("worker_heartbeat_age_missing_or_invalid")
        elif not _finite_number(max_heartbeat_age) or max_heartbeat_age < 0:
            blockers.append("worker_heartbeat_age_policy_invalid")
        elif heartbeat_age > max_heartbeat_age:
            blockers.append("worker_heartbeat_stale")

    if admission.get("require_private_application_handshake", True) and worker.get("private_application_handshake") is not True:
        blockers.append("private_application_handshake_not_verified")
    if admission.get("require_verified_transfer_cost_path", True) and worker.get("transfer_cost_path_verified") is not True:
        blockers.append("transfer_cost_path_not_verified")
    if admission.get("require_same_availability_zone", False):
        hub_zone = transport.get("hub_availability_zone")
        worker_zone = worker.get("availability_zone")
        if not isinstance(hub_zone, str) or not hub_zone.strip():
            blockers.append("hub_availability_zone_missing")
        if not isinstance(worker_zone, str) or not worker_zone.strip():
            blockers.append("worker_availability_zone_missing")
        elif isinstance(hub_zone, str) and hub_zone.strip() and worker_zone != hub_zone:
            blockers.append("availability_zone_mismatch")
        if worker.get("same_availability_zone") is not True:
            blockers.append("availability_zone_policy_not_met")
    if not transport.get("allow_public_worker_hub_traffic", False) and worker.get("public_route_used") is not False:
        blockers.append("public_route_not_excluded")

    if transport.get("require_same_vpc_id", False):
        hub_vpc_id = transport.get("hub_vpc_id")
        worker_vpc_id = worker.get("vpc_id")
        if not isinstance(hub_vpc_id, str) or not hub_vpc_id.strip():
            blockers.append("hub_vpc_identity_missing")
        if not isinstance(worker_vpc_id, str) or not worker_vpc_id.strip():
            blockers.append("worker_vpc_identity_missing")
        elif isinstance(hub_vpc_id, str) and hub_vpc_id.strip() and worker_vpc_id != hub_vpc_id:
            blockers.append("vpc_id_mismatch")

    load = worker.get("load1_per_vcpu")
    max_load = admission.get("max_load1_per_vcpu")
    if load is None:
        blockers.append("load_average_telemetry_missing")
    elif not _finite_number(load) or load < 0:
        blockers.append("load_average_telemetry_invalid")
    elif not _finite_number(max_load) or max_load < 0:
        blockers.append("load_average_policy_invalid")
    elif load > max_load:
        blockers.append("load_average_per_vcpu_over_limit")

    memory = worker.get("available_memory_gib")
    min_memory = admission.get("min_available_memory_gib")
    if memory is None:
        blockers.append("available_memory_telemetry_missing")
    elif not _finite_number(memory) or memory < 0:
        blockers.append("available_memory_telemetry_invalid")
    elif not _finite_number(min_memory) or min_memory < 0:
        blockers.append("available_memory_policy_invalid")
    elif memory < min_memory:
        blockers.append("available_memory_below_minimum")

    if admission.get("require_cpu_pressure_telemetry", True):
        psi = worker.get("cpu_psi_some_avg10_percent")
        psi_limit = admission.get("max_cpu_psi_some_avg10_percent")
        if psi is None:
            blockers.append("cpu_pressure_telemetry_missing")
        elif not _finite_number(psi) or not 0 <= psi <= 100:
            blockers.append("cpu_pressure_telemetry_invalid")
        elif not _finite_number(psi_limit) or not 0 <= psi_limit <= 100:
            blockers.append("cpu_pressure_policy_invalid")
        elif psi > psi_limit:
            blockers.append("cpu_pressure_over_limit")

    active_jobs = worker.get("active_jobs")
    max_jobs = pool.get("max_jobs_per_worker", 1)
    if not isinstance(active_jobs, int) or isinstance(active_jobs, bool):
        blockers.append("active_job_count_missing")
    elif active_jobs < 0:
        blockers.append("active_job_count_invalid")
    elif not isinstance(max_jobs, int) or isinstance(max_jobs, bool) or max_jobs < 1:
        blockers.append("worker_job_slot_policy_invalid")
    elif active_jobs >= max_jobs:
        blockers.append("worker_job_slots_full")

    cpu_slots = worker.get("cpu_slots_available")
    required_slots = pool.get("max_cpu_slots_per_worker", 1)
    if not isinstance(cpu_slots, int) or isinstance(cpu_slots, bool):
        blockers.append("cpu_slot_telemetry_missing")
    elif cpu_slots < 0:
        blockers.append("cpu_slot_telemetry_invalid")
    elif not isinstance(required_slots, int) or isinstance(required_slots, bool) or required_slots < 1:
        blockers.append("cpu_slot_policy_invalid")
    elif cpu_slots < required_slots:
        blockers.append("cpu_slots_insufficient")

    if worker.get("plugin_abi_compatible") is not True:
        blockers.append("plugin_abi_not_verified")
    if admission.get("require_io_pressure_telemetry", True):
        io_psi = worker.get("io_psi_some_avg10_percent")
        io_psi_limit = admission.get("max_io_psi_some_avg10_percent", 10)
        if io_psi is None:
            blockers.append("io_pressure_telemetry_missing")
        elif not _finite_number(io_psi) or not 0 <= io_psi <= 100:
            blockers.append("io_pressure_telemetry_invalid")
        elif not _finite_number(io_psi_limit) or not 0 <= io_psi_limit <= 100:
            blockers.append("io_pressure_policy_invalid")
        elif io_psi > io_psi_limit:
            blockers.append("io_pressure_over_limit")

    if admission.get("require_io_full_pressure_telemetry", True):
        io_full = worker.get("io_psi_full_avg10_percent")
        io_full_limit = admission.get("max_io_psi_full_avg10_percent", 10)
        if io_full is None:
            blockers.append("io_full_pressure_telemetry_missing")
        elif not _finite_number(io_full) or not 0 <= io_full <= 100:
            blockers.append("io_full_pressure_telemetry_invalid")
        elif not _finite_number(io_full_limit) or not 0 <= io_full_limit <= 100:
            blockers.append("io_full_pressure_policy_invalid")
        elif io_full > io_full_limit:
            blockers.append("io_full_pressure_over_limit")

    if admission.get("require_workspace_capacity_telemetry", True):
        if worker.get("workspace_mount_ready") is not True:
            blockers.append("workspace_mount_not_verified")
        workspace_free = worker.get("workspace_free_gib")
        min_workspace = admission.get("min_workspace_free_gib", 32)
        if workspace_free is None:
            blockers.append("workspace_space_telemetry_missing")
        elif not _finite_number(workspace_free) or workspace_free < 0:
            blockers.append("workspace_space_telemetry_invalid")
        elif not _finite_number(min_workspace) or min_workspace < 0:
            blockers.append("workspace_space_policy_invalid")
        elif workspace_free < min_workspace:
            blockers.append("workspace_space_below_minimum")

    if worker.get("kernel_sha256_verified") is not True:
        blockers.append("kernel_digest_not_verified")

    if admission.get("require_scratch_mount", True):
        if worker.get("scratch_mount_ready") is not True:
            blockers.append("scratch_mount_not_verified")
        scratch_free = worker.get("scratch_free_gib")
        min_scratch = admission.get("min_scratch_free_gib", 32)
        if not _finite_number(scratch_free) or scratch_free < 0:
            blockers.append("scratch_space_telemetry_missing")
        elif not _finite_number(min_scratch) or min_scratch < 0:
            blockers.append("scratch_space_policy_invalid")
        elif scratch_free < min_scratch:
            blockers.append("scratch_space_below_minimum")
    if admission.get("require_worker_service_active", True) and worker.get("worker_service_active") is not True:
        blockers.append("worker_service_not_active")

    expected_suffix = pool.get("required_instance_type_suffix")
    if expected_suffix:
        instance_type = worker.get("instance_type")
        if not isinstance(instance_type, str) or not instance_type:
            blockers.append("instance_type_telemetry_missing")
        elif not instance_type.endswith(str(expected_suffix)):
            blockers.append("instance_type_mismatch")

    required_vcpus = pool.get("required_vcpu_count")
    if required_vcpus is not None:
        vcpu_count = worker.get("vcpu_count")
        if not isinstance(vcpu_count, int) or isinstance(vcpu_count, bool):
            blockers.append("vcpu_count_telemetry_missing")
        elif vcpu_count != required_vcpus:
            blockers.append("vcpu_count_mismatch")

    required_architecture = pool.get("required_architecture")
    if required_architecture:
        architecture = worker.get("architecture")
        if not isinstance(architecture, str) or not architecture:
            blockers.append("architecture_telemetry_missing")
        elif architecture.lower() != str(required_architecture).lower():
            blockers.append("architecture_mismatch")

    return {
        "worker_id": str(worker.get("worker_id", "unidentified")),
        "admitted": not blockers,
        "blockers": blockers,
    }


def plan_dispatch(
    workers: Sequence[Mapping[str, Any]],
    policy: Mapping[str, Any],
    current_running_jobs: int = 0,
    task_class: str = "compute",
) -> dict[str, Any]:
    """Return a bounded dispatch plan; never starts or contacts a worker."""
    control = policy.get("control_plane", {})
    deployment = policy.get("deployment_state", {})
    if not deployment.get("dispatch_enabled", False):
        return {"assignments": [], "eligible": [], "reason": "dispatch_disabled"}
    if not deployment.get("operator_approval", False):
        return {"assignments": [], "eligible": [], "reason": "operator_approval_required"}

    initial_cap = int(control.get("max_parallel_workers_initial", 0))
    active_cap = int(control.get("max_parallel_workers_active", initial_cap))
    absolute_cap = int(control.get("max_parallel_workers_absolute", initial_cap))
    cap = min(max(0, active_cap), max(0, absolute_cap))
    free_slots = max(0, cap - max(0, int(current_running_jobs)))

    decisions = [evaluate_worker(worker, policy) for worker in workers]
    by_id = {str(worker.get("worker_id", "unidentified")): worker for worker in workers}
    if len(by_id) != len(workers):
        return {
            "assignments": [],
            "eligible": [],
            "decisions": decisions,
            "reason": "duplicate_worker_ids",
        }

    pool = policy.get("worker_pool", {})
    task_role_requirements = pool.get("task_role_requirements", {})
    if not isinstance(task_class, str) or not task_class.strip() or not isinstance(task_role_requirements, Mapping):
        return {
            "assignments": [],
            "eligible": [],
            "decisions": decisions,
            "reason": "task_role_policy_invalid",
        }
    required_roles = task_role_requirements.get(task_class)
    if (
        not isinstance(required_roles, (list, tuple))
        or not required_roles
        or any(not isinstance(role, str) or not role.strip() for role in required_roles)
    ):
        return {
            "assignments": [],
            "eligible": [],
            "decisions": decisions,
            "reason": "task_role_not_supported",
        }
    pinned_roles = pool.get("pinned_worker_roles")
    if not isinstance(pinned_roles, Mapping) or not pinned_roles:
        return {
            "assignments": [],
            "eligible": [],
            "decisions": decisions,
            "reason": "pinned_worker_role_map_missing_or_invalid",
        }

    if pool.get("require_complete_role_roster", True):
        required_roster = pool.get("required_worker_roles")
        if (
            not isinstance(required_roster, (list, tuple))
            or not required_roster
            or any(not isinstance(role, str) or not role.strip() for role in required_roster)
            or len(set(required_roster)) != len(required_roster)
        ):
            return {
                "assignments": [],
                "eligible": [],
                "decisions": decisions,
                "reason": "required_worker_role_policy_invalid",
            }
        pinned_role_values = list(pinned_roles.values())
        if (
            any(not isinstance(role, str) or not role.strip() for role in pinned_role_values)
            or len(pinned_role_values) != len(required_roster)
            or set(pinned_role_values) != set(required_roster)
        ):
            return {
                "assignments": [],
                "eligible": [],
                "decisions": decisions,
                "reason": "pinned_role_roster_incomplete_or_duplicated",
            }

    if pool.get("require_exact_live_worker_roster", True):
        if any(
            not isinstance(worker_id, str) or not worker_id.strip()
            for worker_id in pinned_roles
        ):
            return {
                "assignments": [],
                "eligible": [],
                "decisions": decisions,
                "reason": "pinned_worker_ids_invalid",
            }
        expected_worker_ids = set(pinned_roles)
        observed_worker_ids = set(by_id)
        if expected_worker_ids != observed_worker_ids:
            return {
                "assignments": [],
                "eligible": [],
                "decisions": decisions,
                "reason": "live_worker_roster_incomplete_or_mismatch",
                "missing_worker_ids": sorted(expected_worker_ids - observed_worker_ids),
                "unexpected_worker_ids": sorted(observed_worker_ids - expected_worker_ids),
            }

    if not set(required_roles).issubset(
        {role for role in pinned_roles.values() if isinstance(role, str)}
    ):
        return {
            "assignments": [],
            "eligible": [],
            "decisions": decisions,
            "reason": "task_role_not_in_pinned_roster",
        }

    eligible = [
        d
        for d in decisions
        if d["admitted"] and by_id[d["worker_id"]].get("role") in required_roles
    ]
    eligible.sort(key=lambda d: float(by_id[d["worker_id"]]["load1_per_vcpu"]))
    assignments = [d["worker_id"] for d in eligible[:free_slots]]

    return {
        "assignments": assignments,
        "eligible": [d["worker_id"] for d in eligible],
        "decisions": decisions,
        "parallel_cap": cap,
        "current_running_jobs": max(0, int(current_running_jobs)),
        "reason": "admission_complete",
    }
