"""Fail-closed admission and dispatch planning for the Moana research runtime.

This module evaluates a signed worker snapshot against policy v2. It is a pure
function: it does not contact hosts, launch processes, transfer artifacts, or
perform Git operations.
"""
from __future__ import annotations

import math
from typing import Any, Mapping, Sequence


POLICY_SCHEMA = "moana.policy.v2"


def _finite_nonnegative(value: Any) -> bool:
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
        and value >= 0
    )


def _positive_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


def _nonnegative_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def evaluate_worker(worker: Mapping[str, Any], policy: Mapping[str, Any]) -> dict[str, Any]:
    """Return an admission decision and explicit blockers for one worker."""
    blockers: list[str] = []
    admission = policy.get("admission", {})
    pool = policy.get("worker_pool", {})
    transport = policy.get("transport", {})
    deployment = policy.get("deployment_state", {})

    if policy.get("schema") != POLICY_SCHEMA:
        blockers.append("unsupported_policy_schema")
    if deployment.get("dispatch_enabled") is not True:
        blockers.append("dispatch_disabled")
    if deployment.get("worker_claim_authorized") is not True:
        blockers.append("worker_claim_not_authorized")
    if deployment.get("operator_approval") is not True:
        blockers.append("operator_approval_required")

    worker_id = worker.get("worker_id")
    canonical_id = worker.get("canonical_worker_id")
    reported_id = worker.get("reported_worker_id")
    if pool.get("require_canonical_identity", True):
        if (
            not isinstance(canonical_id, str)
            or not canonical_id
            or worker_id != canonical_id
            or reported_id != canonical_id
        ):
            blockers.append("canonical_worker_identity_mismatch")

    if pool.get("require_authenticated_registration", True) and worker.get("registered") is not True:
        blockers.append("worker_not_authenticated_registered")
    if pool.get("require_signed_heartbeat", True) and worker.get("signed_heartbeat_valid") is not True:
        blockers.append("signed_heartbeat_not_verified")
    if worker.get("worker_config_sha256_verified") is not True:
        blockers.append("worker_config_digest_not_verified")
    if worker.get("runtime_release_sha256_verified") is not True:
        blockers.append("runtime_release_digest_not_verified")

    if admission.get("require_private_route", True) and worker.get("private_route_verified") is not True:
        blockers.append("private_route_not_verified")
    if admission.get("require_private_application_handshake", True) and worker.get("private_application_handshake") is not True:
        blockers.append("private_application_handshake_not_verified")
    if admission.get("require_verified_transfer_cost_path", True) and worker.get("transfer_cost_path_verified") is not True:
        blockers.append("transfer_cost_path_not_verified")
    if admission.get("require_same_vpc", True) and worker.get("same_vpc") is not True:
        blockers.append("vpc_policy_not_met")
    if admission.get("require_same_availability_zone", True) and worker.get("same_availability_zone") is not True:
        blockers.append("availability_zone_policy_not_met")

    if not transport.get("allow_public_worker_hub_traffic", False) and worker.get("public_route_used") is not False:
        blockers.append("public_route_not_excluded")
    if not transport.get("allow_cross_vpc_sync", False) and worker.get("cross_vpc_sync_used") is not False:
        blockers.append("cross_vpc_sync_not_excluded")
    if not transport.get("allow_cross_az_sync", False) and worker.get("cross_az_sync_used") is not False:
        blockers.append("cross_az_sync_not_excluded")
    if not transport.get("allow_bulk_artifact_sync", False) and worker.get("bulk_artifact_sync_used") is not False:
        blockers.append("bulk_artifact_sync_not_excluded")

    metadata_limit = transport.get("max_metadata_sync_bytes")
    if metadata_limit is not None:
        metadata_bytes = worker.get("metadata_sync_bytes")
        if not _nonnegative_int(metadata_bytes):
            blockers.append("metadata_sync_telemetry_missing")
        elif not _nonnegative_int(metadata_limit):
            blockers.append("metadata_sync_policy_invalid")
        elif metadata_bytes > metadata_limit:
            blockers.append("metadata_sync_over_limit")

    load = worker.get("load1_per_vcpu")
    max_load = admission.get("max_load1_per_vcpu")
    if not _finite_nonnegative(load):
        blockers.append("load_average_telemetry_missing")
    elif not _finite_nonnegative(max_load):
        blockers.append("load_average_policy_missing")
    elif load > max_load:
        blockers.append("load_average_per_vcpu_over_limit")

    memory = worker.get("available_memory_gib")
    min_memory = admission.get("min_available_memory_gib")
    if not _finite_nonnegative(memory):
        blockers.append("available_memory_telemetry_missing")
    elif not _finite_nonnegative(min_memory):
        blockers.append("available_memory_policy_missing")
    elif memory < min_memory:
        blockers.append("available_memory_below_minimum")

    if admission.get("require_cpu_pressure_telemetry", True):
        psi = worker.get("cpu_psi_some_avg10_percent")
        psi_limit = admission.get("max_cpu_psi_some_avg10_percent")
        if not _finite_nonnegative(psi):
            blockers.append("cpu_pressure_telemetry_missing")
        elif not _finite_nonnegative(psi_limit):
            blockers.append("cpu_pressure_policy_missing")
        elif psi > psi_limit:
            blockers.append("cpu_pressure_over_limit")

    if admission.get("require_io_pressure_telemetry", True):
        psi = worker.get("io_psi_some_avg10_percent")
        psi_limit = admission.get("max_io_psi_some_avg10_percent")
        if not _finite_nonnegative(psi):
            blockers.append("io_pressure_telemetry_missing")
        elif not _finite_nonnegative(psi_limit):
            blockers.append("io_pressure_policy_missing")
        elif psi > psi_limit:
            blockers.append("io_pressure_over_limit")

    if admission.get("require_scratch_mount", True) and worker.get("scratch_mount_verified") is not True:
        blockers.append("scratch_mount_not_verified")
    free_scratch = worker.get("free_scratch_gib")
    min_scratch = admission.get("min_free_scratch_gib")
    if not _finite_nonnegative(free_scratch):
        blockers.append("free_scratch_telemetry_missing")
    elif not _finite_nonnegative(min_scratch):
        blockers.append("free_scratch_policy_missing")
    elif free_scratch < min_scratch:
        blockers.append("free_scratch_below_minimum")

    if admission.get("require_fresh_telemetry", True):
        age = worker.get("telemetry_age_seconds")
        max_age = admission.get("max_telemetry_age_seconds")
        if not _finite_nonnegative(age):
            blockers.append("telemetry_age_missing_or_invalid")
        elif not _finite_nonnegative(max_age):
            blockers.append("telemetry_freshness_policy_missing")
        elif age > max_age:
            blockers.append("telemetry_stale")

    max_d_state = admission.get("max_d_state_processes")
    if max_d_state is not None:
        d_state = worker.get("d_state_processes")
        if not _nonnegative_int(d_state):
            blockers.append("d_state_telemetry_missing")
        elif not _nonnegative_int(max_d_state):
            blockers.append("d_state_policy_invalid")
        elif d_state > max_d_state:
            blockers.append("d_state_processes_over_limit")

    active_jobs = worker.get("active_jobs")
    max_jobs = pool.get("max_jobs_per_worker", 1)
    if not _nonnegative_int(active_jobs):
        blockers.append("active_job_count_missing")
    elif not _positive_int(max_jobs):
        blockers.append("worker_job_limit_invalid")
    elif active_jobs >= max_jobs:
        blockers.append("worker_job_slots_full")

    cpu_slots = worker.get("cpu_slots_available")
    required_cpu_slots = pool.get("max_cpu_slots_per_worker", 1)
    if not _nonnegative_int(cpu_slots):
        blockers.append("cpu_slot_telemetry_missing")
    elif not _positive_int(required_cpu_slots):
        blockers.append("cpu_slot_policy_invalid")
    elif cpu_slots < required_cpu_slots:
        blockers.append("cpu_slots_insufficient")

    io_slots = worker.get("io_slots_available")
    required_io_slots = pool.get("max_io_slots_per_worker", 1)
    if not _nonnegative_int(io_slots):
        blockers.append("io_slot_telemetry_missing")
    elif not _positive_int(required_io_slots):
        blockers.append("io_slot_policy_invalid")
    elif io_slots < required_io_slots:
        blockers.append("io_slots_insufficient")

    if worker.get("plugin_abi_compatible") is not True:
        blockers.append("plugin_abi_not_verified")
    if worker.get("kernel_sha256_verified") is not True:
        blockers.append("kernel_digest_not_verified")

    return {
        "worker_id": str(worker_id if isinstance(worker_id, str) and worker_id else "unidentified"),
        "admitted": not blockers,
        "blockers": blockers,
    }


def plan_dispatch(
    workers: Sequence[Mapping[str, Any]],
    policy: Mapping[str, Any],
    current_running_jobs: int = 0,
) -> dict[str, Any]:
    """Return a bounded dispatch plan; never starts or contacts a worker."""
    if policy.get("schema") != POLICY_SCHEMA:
        return {"assignments": [], "eligible": [], "reason": "unsupported_policy_schema"}

    deployment = policy.get("deployment_state", {})
    if deployment.get("dispatch_enabled") is not True:
        return {"assignments": [], "eligible": [], "reason": "dispatch_disabled"}
    if deployment.get("worker_claim_authorized") is not True:
        return {"assignments": [], "eligible": [], "reason": "worker_claim_not_authorized"}
    if deployment.get("operator_approval") is not True:
        return {"assignments": [], "eligible": [], "reason": "operator_approval_required"}

    if not _nonnegative_int(current_running_jobs):
        return {"assignments": [], "eligible": [], "reason": "invalid_running_job_count"}

    control = policy.get("control_plane", {})
    initial_cap = control.get("max_parallel_workers_initial", 0)
    active_cap = control.get("max_parallel_workers_active", initial_cap)
    absolute_cap = control.get("max_parallel_workers_absolute", initial_cap)
    if not all(_nonnegative_int(x) for x in (initial_cap, active_cap, absolute_cap)):
        return {"assignments": [], "eligible": [], "reason": "invalid_parallel_cap_policy"}

    cap = min(active_cap, absolute_cap)
    if current_running_jobs == 0 or current_running_jobs < initial_cap:
        cap = min(cap, initial_cap)
    free_slots = max(0, cap - current_running_jobs)

    decisions = [evaluate_worker(worker, policy) for worker in workers]
    ids = [d["worker_id"] for d in decisions]
    if len(ids) != len(set(ids)):
        return {
            "assignments": [],
            "eligible": [],
            "decisions": decisions,
            "parallel_cap": cap,
            "current_running_jobs": current_running_jobs,
            "reason": "duplicate_worker_identity",
        }

    by_id = {d["worker_id"]: worker for d, worker in zip(decisions, workers)}
    eligible = [d for d in decisions if d["admitted"]]
    eligible.sort(key=lambda d: float(by_id[d["worker_id"]]["load1_per_vcpu"]))
    assignments = [d["worker_id"] for d in eligible[:free_slots]]

    return {
        "assignments": assignments,
        "eligible": [d["worker_id"] for d in eligible],
        "decisions": decisions,
        "parallel_cap": cap,
        "current_running_jobs": current_running_jobs,
        "reason": "admission_complete",
    }
