"""Fail-closed admission and dispatch planning for Moana research workers.

This module is a pure policy evaluator. It never contacts machines, launches
jobs, or treats self-reported fields as verified. Callers must pass normalized
worker records produced by trusted registration, identity, heartbeat, route,
scratch, ABI, kernel, telemetry, and canonical roster-attestation verifiers.
Evidence digests are integrity checks, not signatures; trust in their
attestations remains with the host control plane.
"""
from dataclasses import asdict, dataclass
import hashlib
import json
import math
import re
from typing import Any, Dict, Iterable, List, Mapping, Sequence


_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_EXPECTED_WORKERS = 4
_ROSTER_FIELDS = (
    "role",
    "instance_id",
    "instance_type",
    "architecture",
    "vpc_id",
    "availability_zone",
    "region",
)
_MAX_PARALLEL_JOBS = 2
_MAX_COORDINATOR_JOBS = 1
_MAX_COORDINATOR_CPU_SLOTS = 1
_MAX_COORDINATOR_MEMORY_GIB = 8.0


@dataclass(frozen=True)
class AdmissionDecision:
    worker_id: str
    admitted: bool
    reasons: tuple


def _finite_number(value):
    # Admission telemetry and policy limits must be typed JSON numbers.
    # Numeric strings are rejected to avoid accepting malformed/untrusted
    # receipts through implicit coercion; bool is an int subclass in Python.
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return number if math.isfinite(number) else None


def _nonnegative_integer(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, int) and value >= 0:
        return value
    if isinstance(value, float) and math.isfinite(value) and value >= 0 and value.is_integer():
        return int(value)
    return None


def _valid_sha256(value):
    return isinstance(value, str) and bool(_SHA256.fullmatch(value.lower()))


def canonical_worker_roster_sha256(roster: Mapping[str, Any]):
    """Hash a canonical four-worker identity map, rejecting ambiguous records."""
    if not isinstance(roster, Mapping) or not roster:
        return None
    worker_ids = list(roster.keys())
    if any(not isinstance(worker_id, str) or not worker_id.strip() for worker_id in worker_ids):
        return None

    canonical = {}
    for worker_id in sorted(worker_ids):
        entry = roster.get(worker_id)
        if not isinstance(entry, Mapping) or set(entry.keys()) != set(_ROSTER_FIELDS):
            return None
        normalized = {}
        for field in _ROSTER_FIELDS:
            value = entry.get(field)
            if not isinstance(value, str) or not value.strip() or value != value.strip():
                return None
            normalized[field] = value
        canonical[worker_id] = normalized

    try:
        payload = json.dumps(canonical, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    except (TypeError, ValueError):
        return None
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _validate_worker_roster(policy: Mapping[str, Any]):
    """Require a trusted, revision-pinned roster whose digest matches its contents."""
    required_ids = policy.get("required_worker_ids")
    if (
        not isinstance(required_ids, (list, tuple))
        or len(required_ids) != _EXPECTED_WORKERS
        or any(not isinstance(item, str) or not item.strip() for item in required_ids)
        or len(set(required_ids)) != _EXPECTED_WORKERS
    ):
        return None, None, "worker_roster_does_not_match_pinned_ids"

    roster = policy.get("worker_roster")
    if not isinstance(roster, Mapping) or set(roster.keys()) != set(required_ids):
        return None, None, "worker_roster_does_not_match_pinned_ids"

    revision = policy.get("worker_roster_revision")
    if not isinstance(revision, str) or not revision.strip() or revision != revision.strip():
        return None, None, "worker_roster_revision_missing"
    if policy.get("worker_roster_attested") is not True:
        return None, None, "worker_roster_not_attested"
    if not _valid_sha256(policy.get("worker_roster_attestation_sha256")):
        return None, None, "worker_roster_attestation_hash_missing"

    computed = canonical_worker_roster_sha256(roster)
    if computed is None:
        return None, None, "worker_roster_malformed"
    declared = policy.get("worker_roster_sha256")
    if not _valid_sha256(declared) or declared.lower() != computed:
        return None, None, "worker_roster_hash_mismatch"
    return roster, computed, None


def _append_required_flag(worker, field, expected, reasons):
    if worker.get(field) is not expected:
        reasons.append("required_flag_not_verified:" + field)


def _append_required_text(worker, field, reason, reasons, *, absolute_path=False):
    value = worker.get(field)
    if (
        not isinstance(value, str)
        or not value.strip()
        or value != value.strip()
        or (absolute_path and not value.startswith("/"))
    ):
        reasons.append(reason)


def _append_required_sha256(worker, field, reason, reasons):
    if not _valid_sha256(worker.get(field)):
        reasons.append(reason)


def _check_metric(worker, policy, metric, limit_key, comparison, reasons):
    value = _finite_number(worker.get(metric))
    limit = _finite_number(policy.get(limit_key))
    if value is None:
        reasons.append("missing_or_invalid_metric:" + metric)
        return
    if limit is None:
        reasons.append("missing_or_invalid_policy_limit:" + limit_key)
        return
    if limit < 0 or (metric.endswith("_pct") and limit > 100):
        reasons.append("invalid_policy_limit:" + limit_key)
        return
    if value < 0:
        reasons.append("negative_metric:" + metric)
        return
    if metric.endswith("_pct") and value > 100:
        reasons.append("out_of_range:" + metric)
        return
    if comparison == "max" and value > limit:
        reasons.append("limit_exceeded:" + metric)
    elif comparison == "min" and value < limit:
        reasons.append("below_minimum:" + metric)



def _check_nonnegative_integer_minimum(record, policy, metric, limit_key, reasons):
    """Check byte counters without converting them through floating point."""
    value = _nonnegative_integer(record.get(metric))
    limit = _nonnegative_integer(policy.get(limit_key))
    if value is None:
        reasons.append("missing_or_invalid_metric:" + metric)
        return
    if limit is None:
        reasons.append("missing_or_invalid_policy_limit:" + limit_key)
        return
    if value < limit:
        reasons.append("below_minimum:" + metric)


def _validate_regional_s3_mailbox(worker, policy, coordinator, reasons):
    """Validate an explicitly approved regional S3 gateway mailbox path.

    This is not direct worker-to-coordinator synchronization. Both sides use
    separately attested regional gateway endpoints; no NAT, IGW, public route,
    or direct EC2 path is accepted. Cost treatment must be independently
    attested rather than inferred from the endpoint type.
    """
    if policy.get("allow_regional_s3_gateway_mailbox") is not True:
        reasons.append("regional_s3_gateway_mailbox_not_authorized")
    if policy.get("require_same_vpc") is True:
        reasons.append("regional_mailbox_conflicts_with_same_vpc_only_policy")
    if policy.get("allow_cross_vpc_private_sync") is True:
        reasons.append("direct_cross_vpc_sync_must_remain_disabled_for_mailbox")

    region = policy.get("mailbox_region")
    if not isinstance(region, str) or not region.strip():
        reasons.append("mailbox_region_policy_missing")
    else:
        if worker.get("region") != region:
            reasons.append("worker_mailbox_region_mismatch")
        if coordinator.get("region") != region:
            reasons.append("coordinator_mailbox_region_mismatch")
        if worker.get("mailbox_region") != region:
            reasons.append("worker_mailbox_region_attestation_mismatch")

    bucket = policy.get("mailbox_bucket_arn")
    if (
        not isinstance(bucket, str)
        or not bucket.startswith("arn:")
        or ":s3:::" not in bucket
        or "*" in bucket
    ):
        reasons.append("mailbox_bucket_policy_missing_or_invalid")
    elif worker.get("mailbox_bucket_arn") != bucket:
        reasons.append("mailbox_bucket_arn_mismatch")

    endpoint_id = worker.get("s3_gateway_endpoint_id")
    if not isinstance(endpoint_id, str) or not endpoint_id.startswith("vpce-"):
        reasons.append("s3_gateway_endpoint_id_missing_or_invalid")
    if worker.get("s3_gateway_endpoint_state") != "available":
        reasons.append("s3_gateway_endpoint_not_available")

    route_table = worker.get("route_table_id")
    endpoint_route_table = worker.get("s3_gateway_route_table_id")
    if not isinstance(route_table, str) or not route_table.startswith("rtb-"):
        reasons.append("worker_route_table_id_missing_or_invalid")
    if endpoint_route_table != route_table:
        reasons.append("s3_gateway_route_table_association_mismatch")
    if worker.get("s3_gateway_route_table_association_verified") is not True:
        reasons.append("s3_gateway_route_table_association_not_verified")

    digest_pairs = (
        ("s3_gateway_endpoint_policy_sha256", "mailbox_endpoint_policy_sha256"),
        ("s3_bucket_policy_sha256", "mailbox_bucket_policy_sha256"),
        ("s3_kms_key_policy_sha256", "mailbox_kms_key_policy_sha256"),
    )
    for worker_field, policy_field in digest_pairs:
        expected = policy.get(policy_field)
        observed = worker.get(worker_field)
        if not _valid_sha256(expected):
            reasons.append("mailbox_policy_digest_missing:" + policy_field)
        elif not _valid_sha256(observed) or observed.lower() != expected.lower():
            reasons.append("mailbox_policy_digest_mismatch:" + worker_field)

    for field, expected, reason in (
        ("mailbox_access_verified", True, "mailbox_access_not_verified"),
        ("mailbox_transfer_cost_path_verified", True, "mailbox_transfer_cost_path_not_verified"),
        ("mailbox_public_route_used", False, "mailbox_public_route_not_excluded"),
        ("mailbox_nat_or_igw_used", False, "mailbox_nat_or_igw_path_not_excluded"),
        ("direct_worker_hub_sync_used", False, "direct_worker_hub_sync_not_excluded"),
    ):
        if worker.get(field) is not expected:
            reasons.append(reason)

    object_prefix = policy.get("mailbox_object_prefix")
    object_key = worker.get("mailbox_object_key")
    if (
        not isinstance(object_prefix, str)
        or not object_prefix
        or not object_prefix.endswith("/")
        or object_prefix.startswith("/")
        or "\\" in object_prefix
        or any(part in ("", ".", "..") for part in object_prefix.rstrip("/").split("/"))
        or "://" in object_prefix
    ):
        reasons.append("mailbox_object_prefix_policy_missing_or_invalid")
    elif (
        not isinstance(object_key, str)
        or not object_key.startswith(object_prefix)
        or object_key.startswith("/")
        or "\\" in object_key
        or any(part in ("", ".", "..") for part in object_key.split("/"))
        or "://" in object_key
    ):
        reasons.append("mailbox_object_key_outside_pinned_prefix")
    _append_required_sha256(
        worker,
        "mailbox_object_sha256",
        "mailbox_object_sha256_missing_or_invalid",
        reasons,
    )

    object_bytes = _nonnegative_integer(worker.get("mailbox_object_bytes"))
    max_object_bytes = _nonnegative_integer(policy.get("max_mailbox_object_bytes"))
    if object_bytes is None:
        reasons.append("mailbox_object_size_missing_or_invalid")
    elif max_object_bytes is None or max_object_bytes < 1:
        reasons.append("mailbox_object_size_policy_missing_or_invalid")
    elif object_bytes > max_object_bytes:
        reasons.append("mailbox_object_size_over_limit")


def evaluate_worker(worker: Mapping[str, Any], policy: Mapping[str, Any]) -> AdmissionDecision:
    """Evaluate one normalized worker receipt. Missing evidence always fails closed."""
    if not isinstance(worker, Mapping) or not isinstance(policy, Mapping):
        return AdmissionDecision("unidentified", False, ("invalid_worker_or_policy_record",))

    reasons = []
    worker_id = worker.get("worker_id")
    if not isinstance(worker_id, str) or not worker_id.strip():
        worker_id = "unidentified"
        reasons.append("missing_worker_id")

    roster, roster_hash, roster_error = _validate_worker_roster(policy)
    if roster_error:
        reasons.append(roster_error)
    else:
        expected_identity = roster.get(worker_id)
        if not isinstance(expected_identity, Mapping):
            reasons.append("worker_not_in_pinned_roster")
        else:
            for field in _ROSTER_FIELDS:
                if worker.get(field) != expected_identity.get(field):
                    reasons.append("worker_identity_mismatch:" + field)
            if worker.get("worker_roster_revision") != policy.get("worker_roster_revision"):
                reasons.append("worker_roster_revision_mismatch")
            if worker.get("worker_roster_sha256") != roster_hash:
                reasons.append("worker_roster_hash_mismatch")

    if worker.get("status") != "ready":
        reasons.append("worker_not_ready")

    required_role = policy.get("required_worker_role", "x24-compute")
    if worker.get("role") != required_role:
        reasons.append("wrong_worker_role")

    # The signed roster binds an endpoint to an identity, but a mistaken or
    # stale roster must not silently turn a smaller instance or another CPU
    # architecture into one of the four requested X24 Graviton workers.
    required_architecture = policy.get("required_worker_architecture")
    if not isinstance(required_architecture, str) or not required_architecture.strip():
        reasons.append("required_worker_architecture_missing_or_invalid")
    elif worker.get("architecture") != required_architecture:
        reasons.append("worker_architecture_not_allowed")

    required_instance_suffix = policy.get("required_worker_instance_type_suffix")
    if (
        not isinstance(required_instance_suffix, str)
        or not re.fullmatch(r"\.[1-9][0-9]*xlarge", required_instance_suffix)
    ):
        reasons.append("required_worker_instance_type_suffix_missing_or_invalid")
    else:
        instance_type = worker.get("instance_type")
        if not isinstance(instance_type, str) or not instance_type.endswith(required_instance_suffix):
            reasons.append("worker_instance_type_size_not_allowed")

    for field in ("instance_id", "vpc_id", "availability_zone", "region"):
        value = worker.get(field)
        if not isinstance(value, str) or not value.strip():
            reasons.append("missing_identity_field:" + field)

    _append_required_flag(worker, "identity_attested", True, reasons)
    _append_required_flag(worker, "private_application_handshake", True, reasons)
    _append_required_flag(worker, "private_route_verified", True, reasons)
    _append_required_flag(worker, "no_nat_or_igw_data_path", True, reasons)
    _append_required_flag(worker, "transfer_cost_path_verified", True, reasons)
    _append_required_flag(worker, "public_route_used", False, reasons)

    for field in ("identity_attestation_sha256", "route_evidence_sha256", "telemetry_snapshot_sha256"):
        if not _valid_sha256(worker.get(field)):
            reasons.append("missing_or_invalid_evidence_hash:" + field)

    # These fields are normalized attestations from trusted host-side verifiers.
    # This function checks their presence, integrity metadata, freshness and
    # consistency; it does not perform cryptographic signature verification.
    if worker.get("registration_attested") is not True:
        reasons.append("registration_attested_missing")
    _append_required_sha256(
        worker,
        "registration_attestation_sha256",
        "missing_or_invalid_registration_attestation_sha256",
        reasons,
    )

    if worker.get("signed_heartbeat_verified") is not True:
        reasons.append("signed_heartbeat_verified_missing")
    _append_required_sha256(
        worker,
        "signed_heartbeat_sha256",
        "missing_or_invalid_signed_heartbeat_sha256",
        reasons,
    )
    heartbeat_age = _finite_number(worker.get("heartbeat_age_seconds"))
    heartbeat_limit = _finite_number(policy.get("max_heartbeat_age_seconds"))
    if heartbeat_age is None or heartbeat_age < 0:
        reasons.append("missing_or_invalid_heartbeat_age")
    elif heartbeat_limit is None or heartbeat_limit <= 0:
        reasons.append("missing_or_invalid_policy_limit:max_heartbeat_age_seconds")
    elif heartbeat_age > heartbeat_limit:
        reasons.append("stale_signed_heartbeat")

    if worker.get("persistent_scratch_verified") is not True:
        reasons.append("persistent_scratch_verified_missing")
    _append_required_text(worker, "scratch_volume_id", "missing_scratch_volume_id", reasons)
    _append_required_text(
        worker,
        "scratch_mountpoint",
        "missing_scratch_mountpoint",
        reasons,
        absolute_path=True,
    )
    _append_required_text(
        worker,
        "scratch_filesystem_uuid",
        "missing_scratch_filesystem_uuid",
        reasons,
    )
    _append_required_sha256(
        worker,
        "scratch_mount_evidence_sha256",
        "missing_or_invalid_scratch_mount_evidence_sha256",
        reasons,
    )

    required_plugin_abi = policy.get("required_plugin_abi")
    if not isinstance(required_plugin_abi, str) or not required_plugin_abi.strip():
        reasons.append("required_plugin_abi_missing")
    else:
        if worker.get("plugin_abi") != required_plugin_abi:
            reasons.append("plugin_abi_mismatch")
    _append_required_flag(worker, "plugin_abi_verified", True, reasons)
    _append_required_sha256(
        worker,
        "plugin_abi_sha256",
        "missing_or_invalid_plugin_abi_sha256",
        reasons,
    )

    required_kernel_digest = policy.get("required_kernel_digest_sha256")
    if not _valid_sha256(required_kernel_digest):
        reasons.append("required_kernel_digest_missing")
    _append_required_flag(worker, "kernel_digest_verified", True, reasons)
    worker_kernel_digest = worker.get("kernel_digest_sha256")
    if not _valid_sha256(worker_kernel_digest):
        reasons.append("missing_or_invalid_kernel_digest_sha256")
    elif _valid_sha256(required_kernel_digest) and worker_kernel_digest.lower() != required_kernel_digest.lower():
        reasons.append("kernel_digest_mismatch")

    network_path_kind = worker.get("network_path_kind")
    allowed_paths = policy.get("allowed_network_path_kinds", ["same_vpc"])
    if not isinstance(allowed_paths, (list, tuple)) or network_path_kind not in allowed_paths:
        reasons.append("network_path_kind_not_allowed")

    coordinator = policy.get("coordinator")
    if not isinstance(coordinator, Mapping):
        coordinator = {}
        reasons.append("missing_coordinator_identity")

    coordinator_vpc = coordinator.get("vpc_id")
    worker_vpc = worker.get("vpc_id")
    same_vpc = (
        isinstance(coordinator_vpc, str) and bool(coordinator_vpc.strip())
        and isinstance(worker_vpc, str) and bool(worker_vpc.strip())
        and coordinator_vpc == worker_vpc
    )
    require_same_vpc = policy.get("require_same_vpc", True)
    allow_cross_vpc = policy.get("allow_cross_vpc_private_sync", False)
    if not isinstance(require_same_vpc, bool) or not isinstance(allow_cross_vpc, bool):
        reasons.append("invalid_vpc_policy_flags")
    elif require_same_vpc and allow_cross_vpc:
        reasons.append("conflicting_vpc_policy_flags")
    if allow_cross_vpc is True:
        reasons.append("direct_cross_vpc_sync_policy_forbidden")

    if network_path_kind == "same_vpc":
        if not same_vpc:
            reasons.append("cross_vpc_sync_disabled_or_vpc_identity_missing")
        if policy.get("require_same_availability_zone") is not True:
            reasons.append("same_availability_zone_requirement_not_enabled")
        else:
            coordinator_az = coordinator.get("availability_zone")
            worker_az = worker.get("availability_zone")
            if not isinstance(coordinator_az, str) or not coordinator_az.strip():
                reasons.append("missing_coordinator_availability_zone")
            elif not isinstance(worker_az, str) or not worker_az.strip():
                reasons.append("missing_worker_availability_zone")
            elif coordinator_az != worker_az:
                reasons.append("cross_availability_zone_path_not_allowed")
    elif network_path_kind == "regional_s3_gateway_mailbox":
        _validate_regional_s3_mailbox(worker, policy, coordinator, reasons)
    elif network_path_kind in ("vpc_peering", "transit_gateway"):
        reasons.append("direct_cross_vpc_ec2_sync_prohibited")
    else:
        reasons.append("unsupported_network_path_kind")

    metric_limits = (
        ("load1_per_vcpu", "max_load1_per_vcpu", "max"),
        ("cpu_psi_some_avg10_pct", "max_cpu_psi_some_avg10_pct", "max"),
        ("io_psi_some_avg10_pct", "max_io_psi_some_avg10_pct", "max"),
        ("io_psi_full_avg10_pct", "max_io_psi_full_avg10_pct", "max"),
        ("memory_available_gib", "min_available_memory_gib", "min"),
        ("scratch_free_gib", "min_scratch_free_gib", "min"),
        ("root_disk_used_pct", "max_root_disk_used_pct", "max"),
        ("home_disk_used_pct", "max_home_disk_used_pct", "max"),
        ("telemetry_age_seconds", "max_telemetry_age_seconds", "max"),
    )
    for metric, limit_key, comparison in metric_limits:
        _check_metric(worker, policy, metric, limit_key, comparison, reasons)
    _check_nonnegative_integer_minimum(
        worker, policy, "shm_free_bytes", "min_shm_free_bytes", reasons
    )

    d_state = _nonnegative_integer(worker.get("d_state_processes"))
    max_d_state = _nonnegative_integer(policy.get("max_d_state_processes"))
    if d_state is None:
        reasons.append("missing_or_invalid_metric:d_state_processes")
    elif max_d_state is None:
        reasons.append("missing_or_invalid_policy_limit:max_d_state_processes")
    elif d_state > max_d_state:
        reasons.append("limit_exceeded:d_state_processes")

    cpu_slots = _nonnegative_integer(worker.get("cpu_slots_available"))
    active_jobs = _nonnegative_integer(worker.get("active_jobs"))
    max_cpu_slots = _nonnegative_integer(policy.get("max_cpu_slots_per_worker"))
    max_jobs = _nonnegative_integer(policy.get("max_jobs_per_worker"))

    if cpu_slots is None:
        reasons.append("missing_or_invalid_metric:cpu_slots_available")
    elif max_cpu_slots is None or max_cpu_slots < 1:
        reasons.append("invalid_policy_limit:max_cpu_slots_per_worker")
    elif cpu_slots < max_cpu_slots:
        reasons.append("insufficient_cpu_slots")

    if active_jobs is None:
        reasons.append("missing_or_invalid_metric:active_jobs")
    elif max_jobs is None or max_jobs < 1:
        reasons.append("invalid_policy_limit:max_jobs_per_worker")
    elif active_jobs >= max_jobs:
        reasons.append("worker_job_limit_reached")

    if max_cpu_slots is not None and max_cpu_slots > 2:
        reasons.append("worker_cpu_slot_policy_exceeds_cap")
    if max_jobs is not None and max_jobs > 1:
        reasons.append("worker_job_policy_exceeds_cap")

    return AdmissionDecision(worker_id, not reasons, tuple(sorted(set(reasons))))


def _plan_result(allowed, reason, assignments, decisions):
    decision_rows = [asdict(decision) for decision in decisions]
    return {
        "dispatch_allowed": bool(allowed),
        "reason": reason,
        "assignments": assignments,
        "decisions": decision_rows,
        "worker_decisions": decision_rows,
    }


def plan_dispatch(
    workers: Sequence[Mapping[str, Any]],
    tasks: Sequence[Mapping[str, Any]],
    policy: Mapping[str, Any],
    current_running_jobs: int = 0,
) -> Dict[str, Any]:
    """Plan at most two jobs, only after all four registered x24 workers pass."""
    if not isinstance(policy, Mapping):
        return _plan_result(False, "invalid_policy", [], [])

    if policy.get("dispatch_enabled") is not True:
        return _plan_result(False, "dispatch_disabled", [], [])
    if policy.get("operator_approval") is not True:
        return _plan_result(False, "operator_approval_required", [], [])

    coordinator = policy.get("coordinator")
    if not isinstance(coordinator, Mapping) or coordinator.get("role") != "x48-coordinator":
        return _plan_result(False, "coordinator_role_not_verified", [], [])
    for field in ("instance_id", "vpc_id", "availability_zone", "region"):
        value = coordinator.get(field)
        if not isinstance(value, str) or not value.strip():
            return _plan_result(False, "coordinator_identity_incomplete", [], [])
    if coordinator.get("identity_attested") is not True:
        return _plan_result(False, "coordinator_identity_not_attested", [], [])
    if not _valid_sha256(coordinator.get("identity_attestation_sha256")):
        return _plan_result(False, "coordinator_attestation_hash_missing", [], [])

    coordinator_jobs = _nonnegative_integer(coordinator.get("max_jobs"))
    coordinator_slots = _nonnegative_integer(coordinator.get("cpu_slots"))
    coordinator_memory = _finite_number(coordinator.get("memory_budget_gib"))
    if coordinator_jobs is None or coordinator_jobs != _MAX_COORDINATOR_JOBS:
        return _plan_result(False, "coordinator_job_budget_exceeded", [], [])
    if coordinator_slots is None or coordinator_slots != _MAX_COORDINATOR_CPU_SLOTS:
        return _plan_result(False, "coordinator_cpu_budget_exceeded", [], [])
    if coordinator_memory is None or coordinator_memory <= 0 or coordinator_memory > _MAX_COORDINATOR_MEMORY_GIB:
        return _plan_result(False, "coordinator_memory_budget_exceeded", [], [])

    coordinator_metric_limits = (
        ("load1_per_vcpu", "max_coordinator_load1_per_vcpu", "max"),
        ("cpu_psi_some_avg10_pct", "max_coordinator_cpu_psi_some_avg10_pct", "max"),
        ("io_psi_some_avg10_pct", "max_coordinator_io_psi_some_avg10_pct", "max"),
        ("io_psi_full_avg10_pct", "max_coordinator_io_psi_full_avg10_pct", "max"),
        ("memory_available_gib", "min_coordinator_memory_available_gib", "min"),
        ("scratch_free_gib", "min_coordinator_scratch_free_gib", "min"),
        ("root_disk_used_pct", "max_coordinator_root_disk_used_pct", "max"),
        ("home_disk_used_pct", "max_coordinator_home_disk_used_pct", "max"),
        ("telemetry_age_seconds", "max_coordinator_telemetry_age_seconds", "max"),
    )
    coordinator_reasons = []
    for metric, limit_key, comparison in coordinator_metric_limits:
        _check_metric(coordinator, policy, metric, limit_key, comparison, coordinator_reasons)
    _check_nonnegative_integer_minimum(
        coordinator, policy, "shm_free_bytes", "min_coordinator_shm_free_bytes",
        coordinator_reasons,
    )
    coordinator_d_state = _nonnegative_integer(coordinator.get("d_state_processes"))
    max_coordinator_d_state = _nonnegative_integer(policy.get("max_coordinator_d_state_processes"))
    if coordinator_d_state is None or max_coordinator_d_state is None:
        coordinator_reasons.append("missing_or_invalid_coordinator_d_state")
    elif coordinator_d_state > max_coordinator_d_state:
        coordinator_reasons.append("coordinator_d_state_limit_exceeded")
    coordinator_active_jobs = _nonnegative_integer(coordinator.get("active_jobs"))
    coordinator_cpu_available = _nonnegative_integer(coordinator.get("cpu_slots_available"))
    if coordinator_active_jobs is None or coordinator_active_jobs >= 1:
        coordinator_reasons.append("coordinator_has_active_compute_job")
    if coordinator_cpu_available is None or coordinator_cpu_available < 1:
        coordinator_reasons.append("coordinator_control_slot_unavailable")
    if not _valid_sha256(coordinator.get("telemetry_snapshot_sha256")):
        coordinator_reasons.append("coordinator_telemetry_hash_missing")
    if coordinator_reasons:
        return _plan_result(False, "coordinator_resource_envelope_not_admitted", [], [])

    required_count = _nonnegative_integer(policy.get("required_worker_count"))
    min_ready = _nonnegative_integer(policy.get("min_ready_workers"))
    if required_count != _EXPECTED_WORKERS or min_ready != _EXPECTED_WORKERS:
        return _plan_result(False, "policy_must_require_all_four_x24_workers", [], [])

    _, _, roster_error = _validate_worker_roster(policy)
    if roster_error:
        return _plan_result(False, roster_error, [], [])

    if not isinstance(workers, (list, tuple)) or len(workers) != required_count:
        return _plan_result(False, "worker_roster_incomplete", [], [])

    worker_ids = [w.get("worker_id") if isinstance(w, Mapping) else None for w in workers]
    if any(not isinstance(worker_id, str) or not worker_id.strip() for worker_id in worker_ids):
        return _plan_result(False, "worker_roster_has_missing_identity", [], [])
    if len(set(worker_ids)) != required_count:
        return _plan_result(False, "worker_roster_has_duplicate_identity", [], [])

    required_ids = policy.get("required_worker_ids")
    if required_ids is not None:
        if (
            not isinstance(required_ids, (list, tuple))
            or any(not isinstance(item, str) or not item.strip() for item in required_ids)
            or len(set(required_ids)) != required_count
            or set(required_ids) != set(worker_ids)
        ):
            return _plan_result(False, "worker_roster_does_not_match_pinned_ids", [], [])

    decisions = [evaluate_worker(worker, policy) for worker in workers]
    if not all(decision.admitted for decision in decisions):
        return _plan_result(False, "worker_pool_not_fully_admitted", [], decisions)

    max_parallel = _nonnegative_integer(policy.get("max_parallel_jobs"))
    if max_parallel is None or max_parallel < 1 or max_parallel > _MAX_PARALLEL_JOBS:
        return _plan_result(False, "parallel_job_policy_exceeds_cap", [], decisions)

    running = _nonnegative_integer(current_running_jobs)
    if running is None:
        return _plan_result(False, "invalid_current_running_jobs", [], decisions)
    available_slots = max_parallel - running
    if available_slots <= 0:
        return _plan_result(False, "max_parallel_jobs_reached", [], decisions)

    if not isinstance(tasks, (list, tuple)) or not tasks:
        return _plan_result(False, "no_tasks", [], decisions)

    max_cpu_slots = _nonnegative_integer(policy.get("max_cpu_slots_per_worker"))
    validated_tasks = []
    seen_task_ids = set()
    for task in tasks:
        if not isinstance(task, Mapping):
            return _plan_result(False, "invalid_task_record", [], decisions)
        task_id = task.get("task_id")
        if not isinstance(task_id, str) or not task_id.strip():
            return _plan_result(False, "task_missing_task_id", [], decisions)
        if task_id in seen_task_ids:
            return _plan_result(False, "duplicate_task_id", [], decisions)
        seen_task_ids.add(task_id)
        requested_slots = _nonnegative_integer(task.get("cpu_slots", max_cpu_slots))
        if requested_slots is None or requested_slots < 1:
            return _plan_result(False, "task_has_invalid_cpu_slot_request", [], decisions)
        if max_cpu_slots is None or requested_slots > max_cpu_slots:
            return _plan_result(False, "task_cpu_request_exceeds_worker_budget", [], decisions)
        validated_tasks.append((task_id, requested_slots))

    eligible_workers = sorted(workers, key=lambda worker: worker["worker_id"])
    assignments = []
    for (task_id, requested_slots), worker in zip(validated_tasks, eligible_workers[:available_slots]):
        assignments.append(
            {
                "task_id": task_id,
                "worker_id": worker["worker_id"],
                "cpu_slots": requested_slots,
            }
        )

    if not assignments:
        return _plan_result(False, "no_assignable_tasks", [], decisions)
    return _plan_result(True, "admitted", assignments, decisions)
