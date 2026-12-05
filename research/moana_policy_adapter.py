"""Strict adapter from the installed Moana admission-policy v1 shape to planner v2."""
from __future__ import annotations

import math
from typing import Any, Mapping


def _bool_field(source: Mapping[str, Any], key: str) -> bool:
    value = source.get(key)
    if not isinstance(value, bool):
        raise ValueError(f"{key} must be a boolean")
    return value


def _finite_field(source: Mapping[str, Any], key: str) -> float:
    value = source.get(key)
    if (
        not isinstance(value, (int, float))
        or isinstance(value, bool)
        or not math.isfinite(value)
        or value < 0
    ):
        raise ValueError(f"{key} must be finite and nonnegative")
    return float(value)


def _integer_field(source: Mapping[str, Any], key: str) -> int:
    value = source.get(key)
    if not isinstance(value, int) or isinstance(value, bool) or value < 0:
        raise ValueError(f"{key} must be a nonnegative integer")
    return value


def _positive_integer_field(source: Mapping[str, Any], key: str) -> int:
    value = _integer_field(source, key)
    if value == 0:
        raise ValueError(f"{key} must be a positive integer")
    return value


def adapt_policy_v1_to_v2(
    source: Mapping[str, Any],
    *,
    operator_approval: bool = False,
    max_telemetry_age_seconds: float = 30.0,
    max_parallel_workers_initial: int = 1,
    max_parallel_workers_active: int = 1,
    max_parallel_workers_absolute: int = 4,
) -> dict[str, Any]:
    """Map the deployed v1 policy shape without granting any new authority.

    Operator approval and the telemetry-freshness window are explicit caller
    inputs because they are not fields in the v1 policy snapshot. The defaults
    are conservative: no operator approval and a 30-second freshness window.
    """
    version = source.get("policy_version")
    if not isinstance(version, int) or isinstance(version, bool) or version != 1:
        raise ValueError("policy_version must be integer 1")

    if not isinstance(operator_approval, bool):
        raise ValueError("operator_approval must be a boolean")
    if (
        not isinstance(max_telemetry_age_seconds, (int, float))
        or isinstance(max_telemetry_age_seconds, bool)
        or not math.isfinite(max_telemetry_age_seconds)
        or max_telemetry_age_seconds < 0
    ):
        raise ValueError("max_telemetry_age_seconds must be finite and nonnegative")

    caps = (
        max_parallel_workers_initial,
        max_parallel_workers_active,
        max_parallel_workers_absolute,
    )
    if any(not isinstance(x, int) or isinstance(x, bool) or x < 0 for x in caps):
        raise ValueError("parallel worker caps must be nonnegative integers")
    if max_parallel_workers_initial > max_parallel_workers_active:
        raise ValueError("initial parallel cap cannot exceed active cap")
    if max_parallel_workers_active > max_parallel_workers_absolute:
        raise ValueError("active parallel cap cannot exceed absolute cap")

    deployment = {
        "dispatch_enabled": _bool_field(source, "dispatch_authorized"),
        "worker_claim_authorized": _bool_field(source, "worker_claim_authorized"),
        "operator_approval": operator_approval,
    }
    admission = {
        "require_private_route": _bool_field(source, "require_private_route"),
        "require_private_application_handshake": True,
        "require_verified_transfer_cost_path": True,
        "require_same_vpc": _bool_field(source, "same_vpc_required"),
        "require_same_availability_zone": _bool_field(source, "same_az_required"),
        "max_load1_per_vcpu": _finite_field(source, "max_load_per_cpu"),
        "min_available_memory_gib": _finite_field(source, "min_memory_available_gib"),
        "require_cpu_pressure_telemetry": True,
        "max_cpu_psi_some_avg10_percent": _finite_field(source, "max_cpu_psi_some_avg10"),
        "require_io_pressure_telemetry": True,
        "max_io_psi_some_avg10_percent": _finite_field(source, "max_io_psi_some_avg10"),
        "require_scratch_mount": _bool_field(source, "require_scratch_mount"),
        "min_free_scratch_gib": _finite_field(source, "min_free_scratch_gib"),
        "require_fresh_telemetry": True,
        "max_telemetry_age_seconds": float(max_telemetry_age_seconds),
    }
    transport = {
        "allow_public_worker_hub_traffic": _bool_field(source, "public_route_allowed"),
        "allow_cross_vpc_sync": _bool_field(source, "allow_cross_vpc_sync"),
        "allow_cross_az_sync": _bool_field(source, "allow_cross_az_sync"),
        "allow_bulk_artifact_sync": _bool_field(source, "allow_bulk_artifact_sync"),
        "max_metadata_sync_bytes": _integer_field(source, "metadata_sync_max_bytes"),
    }
    worker_pool = {
        "require_authenticated_registration": True,
        "require_canonical_identity": True,
        "require_signed_heartbeat": True,
        "max_jobs_per_worker": _positive_integer_field(source, "max_jobs"),
        "max_cpu_slots_per_worker": _positive_integer_field(source, "cpu_slots"),
        "max_io_slots_per_worker": _positive_integer_field(source, "io_slots"),
    }
    control_plane = {
        "max_parallel_workers_initial": max_parallel_workers_initial,
        "max_parallel_workers_active": max_parallel_workers_active,
        "max_parallel_workers_absolute": max_parallel_workers_absolute,
    }
    return {
        "schema": "moana.policy.v2",
        "deployment_state": deployment,
        "admission": admission,
        "transport": transport,
        "worker_pool": worker_pool,
        "control_plane": control_plane,
    }
