"""Fail-closed Moana worker-enrollment v0.93 admission gate.

This module validates structure and policy only. Cryptographic signature,
cloud identity, private route, and lease authenticity MUST be supplied by
trusted control-plane verifier callbacks. Receipt booleans and hashes are
not accepted as proof by themselves. No network or process side effects.
"""
from __future__ import annotations

import base64
import binascii
from dataclasses import dataclass
from datetime import datetime, timezone
from math import isfinite
from typing import Any, Callable, Mapping


Verifier = Callable[..., bool]


@dataclass(frozen=True)
class AdmissionPolicy:
    min_scratch_free_bytes: int
    max_io_psi_some_avg10: float
    max_io_psi_full_avg10: float
    max_cpu_busy_pct_5m: float
    max_d_state_processes: int
    max_load_per_cpu: float
    require_same_az: bool
    allow_cross_az_data_transfer: bool
    allowed_tracker_endpoints: tuple[str, ...]
    min_available_memory_bytes: int = 32 * 1024**3
    max_root_used_percent: float = 85.0
    max_cpu_psi_some_avg10: float = 5.0
    max_telemetry_age_seconds: float = 15.0

    @classmethod
    def x48_four_x24(cls, allowed_tracker_endpoints: tuple[str, ...]) -> "AdmissionPolicy":
        """Conservative X48 coordinator policy for four disabled-by-default X24 slots."""
        return cls(
            min_scratch_free_bytes=128 * 1024**3,
            max_io_psi_some_avg10=5.0,
            max_io_psi_full_avg10=5.0,
            max_cpu_busy_pct_5m=85.0,
            max_d_state_processes=0,
            max_load_per_cpu=0.5,
            require_same_az=True,
            allow_cross_az_data_transfer=False,
            allowed_tracker_endpoints=allowed_tracker_endpoints,
            min_available_memory_bytes=32 * 1024**3,
            max_root_used_percent=85.0,
            max_cpu_psi_some_avg10=5.0,
            max_telemetry_age_seconds=15.0,
        )


@dataclass(frozen=True)
class AdmissionResult:
    admitted: bool
    dispatchable: bool
    coordinator: bool
    reasons: tuple[str, ...]


def _is_sha256(value: Any) -> bool:
    if not isinstance(value, str) or len(value) != 64:
        return False
    return all(ch in "0123456789abcdef" for ch in value)


def _utc(value: Any) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        return None
    return parsed.astimezone(timezone.utc)


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _finite_number(value: Any) -> bool:
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        return False
    try:
        return isfinite(value)
    except (OverflowError, TypeError):
        return False


def validate_enrollment_receipt(
    receipt: Mapping[str, Any],
    pinned_roster: Mapping[str, Any],
    policy: AdmissionPolicy,
    *,
    verify_receipt_signature: Verifier | None = None,
    verify_provider_identity: Verifier | None = None,
    verify_private_route: Verifier | None = None,
    verify_lease: Verifier | None = None,
    now: datetime | None = None,
) -> AdmissionResult:
    """Return admission reasons; missing trusted verifiers always fail closed."""
    reasons: list[str] = []
    now_utc = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)

    if not isinstance(receipt, Mapping):
        return AdmissionResult(False, False, False, ("receipt_not_object",))
    if receipt.get("schema_version") != "moana.worker-enrollment.v93":
        reasons.append("schema_version_mismatch")

    worker = receipt.get("worker")
    binding = receipt.get("role_binding")
    identity = receipt.get("provider_identity")
    network = receipt.get("network")
    health = receipt.get("health")
    lease = receipt.get("lease")
    signature = receipt.get("signature")
    sections = {
        "worker": worker,
        "role_binding": binding,
        "provider_identity": identity,
        "network": network,
        "health": health,
        "lease": lease,
        "signature": signature,
    }
    for name, value in sections.items():
        if not isinstance(value, Mapping):
            reasons.append(f"missing_or_invalid_section:{name}")
    if reasons:
        return AdmissionResult(False, False, False, tuple(sorted(set(reasons))))

    allowed_top = {
        "schema_version", "worker", "role_binding", "provider_identity",
        "network", "health", "lease", "signature",
    }
    allowed_section_keys = {
        "worker": {"worker_id", "role", "architecture", "hostname"},
        "role_binding": {"roster_sha256", "role_certificate_sha256", "not_before", "not_after"},
        "provider_identity": {"provider", "instance_id", "region", "availability_zone_id",
                              "vpc_id", "subnet_id", "private_ip", "metadata_document_sha256"},
        "network": {"route_mode", "route_table_id", "route_target_id", "route_receipt_sha256",
                    "private_route_verified", "same_az_as_coordinator",
                    "cross_az_data_transfer_approved"},
        "health": {
            "scratch_free_bytes", "memory_total_bytes", "memory_available_bytes", "root_used_percent",
            "cpu_psi_some_avg10", "io_psi_some_avg10", "io_psi_full_avg10",
            "cpu_busy_pct_5m", "d_state_processes", "load_1m", "cpu_count",
            "telemetry_captured_at",
        },
        "lease": {"tracker_endpoint", "tracker_reachable", "lease_id", "lease_expires_at",
                  "lease_signature_sha256"},
        "signature": {"algorithm", "key_id", "signature_base64", "signed_payload_sha256"},
    }
    if set(receipt) - allowed_top:
        reasons.append("unexpected_fields:receipt")
    for name, allowed in allowed_section_keys.items():
        if set(sections[name]) - allowed:
            reasons.append(f"unexpected_fields:{name}")

    worker_id = worker.get("worker_id")
    role = worker.get("role")
    architecture = worker.get("architecture")
    if not _nonempty(worker_id):
        reasons.append("worker_id_missing")
    if not isinstance(role, str) or role not in {"x48-coordinator", "x24-compute", "x24-observer", "control-plane"}:
        reasons.append("worker_role_invalid")
    if not isinstance(architecture, str) or architecture not in {"aarch64", "x86_64"}:
        reasons.append("worker_architecture_invalid")
    if not _nonempty(worker.get("hostname")):
        reasons.append("worker_hostname_missing")

    workers = pinned_roster.get("workers")
    roster_entry = (
        workers.get(worker_id)
        if isinstance(workers, Mapping) and _nonempty(worker_id)
        else None
    )
    if not isinstance(roster_entry, Mapping):
        reasons.append("worker_not_in_pinned_roster")
        roster_entry = {}
    if worker.get("role") != roster_entry.get("role"):
        reasons.append("pinned_role_mismatch")
    if worker.get("architecture") != roster_entry.get("architecture"):
        reasons.append("pinned_architecture_mismatch")

    roster_hash = pinned_roster.get("roster_sha256")
    if not _is_sha256(roster_hash) or binding.get("roster_sha256") != roster_hash:
        reasons.append("pinned_roster_hash_mismatch")
    role_hash = roster_entry.get("role_certificate_sha256")
    if (not _is_sha256(role_hash)
            or binding.get("role_certificate_sha256") != role_hash):
        reasons.append("role_certificate_mismatch")
    not_before = _utc(binding.get("not_before"))
    not_after = _utc(binding.get("not_after"))
    if not_before is None or not_after is None or not_before > now_utc or not_after <= now_utc:
        reasons.append("role_certificate_outside_validity")

    if identity.get("provider") != "aws":
        reasons.append("provider_not_aws")
    if identity.get("instance_id") != roster_entry.get("provider_instance_id"):
        reasons.append("provider_instance_id_mismatch")
    for field in ("region", "availability_zone_id"):
        if identity.get(field) != roster_entry.get(field):
            reasons.append(f"provider_{field}_mismatch")
    for field in ("instance_id", "region", "availability_zone_id",
                  "vpc_id", "subnet_id", "private_ip"):
        if not _nonempty(identity.get(field)):
            reasons.append(f"provider_identity_field_missing:{field}")
    if not _is_sha256(identity.get("metadata_document_sha256")):
        reasons.append("provider_metadata_hash_invalid")

    coordinator = pinned_roster.get("coordinator")
    coordinator_az = (
        coordinator.get("availability_zone_id")
        if isinstance(coordinator, Mapping) else None
    )
    same_az = identity.get("availability_zone_id") == coordinator_az
    if network.get("same_az_as_coordinator") is not same_az:
        reasons.append("same_az_claim_mismatch")
    if network.get("route_mode") not in {"same-vpc", "vpc-peering", "transit-gateway"}:
        reasons.append("route_mode_not_private")
    if not _nonempty(network.get("route_table_id")) or not _nonempty(network.get("route_target_id")):
        reasons.append("route_metadata_missing")
    if not _is_sha256(network.get("route_receipt_sha256")):
        reasons.append("route_receipt_hash_invalid")
    if network.get("private_route_verified") is not True:
        reasons.append("private_route_not_verified")
    if not same_az:
        if policy.require_same_az:
            reasons.append("same_az_required")
        if not policy.allow_cross_az_data_transfer:
            reasons.append("cross_az_transfer_not_approved")
        if network.get("cross_az_data_transfer_approved") is not True:
            reasons.append("cross_az_receipt_not_approved")

    scratch = health.get("scratch_free_bytes")
    memory_total = health.get("memory_total_bytes")
    memory_available = health.get("memory_available_bytes")
    root_used = health.get("root_used_percent")
    cpu_psi = health.get("cpu_psi_some_avg10")
    io_some = health.get("io_psi_some_avg10")
    io_full = health.get("io_psi_full_avg10")
    cpu_busy = health.get("cpu_busy_pct_5m")
    d_state = health.get("d_state_processes")
    load_1m = health.get("load_1m")
    cpu_count = health.get("cpu_count")
    telemetry_at = _utc(health.get("telemetry_captured_at"))

    if not isinstance(scratch, int) or isinstance(scratch, bool) or scratch < policy.min_scratch_free_bytes:
        reasons.append("scratch_below_admission_floor")
    if (not isinstance(memory_total, int) or isinstance(memory_total, bool)
            or memory_total < 1):
        reasons.append("memory_total_invalid")
    if (not isinstance(memory_available, int) or isinstance(memory_available, bool)
            or memory_available < policy.min_available_memory_bytes):
        reasons.append("memory_below_admission_floor")
    elif isinstance(memory_total, int) and not isinstance(memory_total, bool) and memory_available > memory_total:
        reasons.append("memory_available_exceeds_total")
    if (not _finite_number(root_used) or root_used < 0 or root_used > 100
            or root_used > policy.max_root_used_percent):
        reasons.append("root_usage_above_limit")
    if (not _finite_number(cpu_psi) or cpu_psi < 0 or cpu_psi > 100
            or cpu_psi > policy.max_cpu_psi_some_avg10):
        reasons.append("cpu_psi_above_limit")
    if (not _finite_number(io_some) or io_some < 0 or io_some > 100
            or io_some > policy.max_io_psi_some_avg10):
        reasons.append("io_psi_some_above_limit")
    if (not _finite_number(io_full) or io_full < 0 or io_full > 100
            or io_full > policy.max_io_psi_full_avg10):
        reasons.append("io_psi_full_above_limit")
    if (not _finite_number(cpu_busy) or cpu_busy < 0 or cpu_busy > 100
            or cpu_busy > policy.max_cpu_busy_pct_5m):
        reasons.append("cpu_busy_above_limit")
    if (not isinstance(d_state, int) or isinstance(d_state, bool)
            or d_state < 0 or d_state > policy.max_d_state_processes):
        reasons.append("d_state_processes_above_limit")
    if (not _finite_number(load_1m) or load_1m < 0
            or not isinstance(cpu_count, int) or isinstance(cpu_count, bool)
            or cpu_count < 1 or load_1m / cpu_count > policy.max_load_per_cpu):
        reasons.append("load_per_cpu_above_limit")
    if telemetry_at is None:
        reasons.append("telemetry_timestamp_invalid")
    else:
        telemetry_age = (now_utc - telemetry_at).total_seconds()
        if telemetry_age < 0:
            reasons.append("telemetry_from_future")
        elif telemetry_age > policy.max_telemetry_age_seconds:
            reasons.append("telemetry_stale")

    tracker = lease.get("tracker_endpoint")
    if tracker not in policy.allowed_tracker_endpoints:
        reasons.append("tracker_endpoint_not_allowlisted")
    if lease.get("tracker_reachable") is not True:
        reasons.append("tracker_not_reachable")
    if not _nonempty(lease.get("lease_id")):
        reasons.append("lease_id_missing")
    expires = _utc(lease.get("lease_expires_at"))
    if expires is None or expires <= now_utc:
        reasons.append("lease_expired_or_invalid")
    if not _is_sha256(lease.get("lease_signature_sha256")):
        reasons.append("lease_signature_hash_invalid")

    if signature.get("algorithm") != "ed25519" or not _nonempty(signature.get("key_id")):
        reasons.append("signature_metadata_invalid")
    if not _is_sha256(signature.get("signed_payload_sha256")):
        reasons.append("signed_payload_hash_invalid")
    encoded = signature.get("signature_base64")
    try:
        decoded = base64.b64decode(encoded, validate=True)
        if len(decoded) != 64:
            reasons.append("signature_length_invalid")
    except (binascii.Error, TypeError, ValueError):
        reasons.append("signature_encoding_invalid")

    verifiers = (
        ("receipt_signature", verify_receipt_signature, (receipt, pinned_roster)),
        ("provider_identity", verify_provider_identity, (identity, roster_entry)),
        ("private_route", verify_private_route, (network, identity, pinned_roster)),
        ("lease", verify_lease, (lease, worker_id, pinned_roster)),
    )
    for name, verifier, args in verifiers:
        if not callable(verifier):
            reasons.append(f"trusted_verifier_missing:{name}")
            continue
        try:
            if verifier(*args) is not True:
                reasons.append(f"trusted_verification_failed:{name}")
        except Exception:
            reasons.append(f"trusted_verification_error:{name}")

    reasons = sorted(set(reasons))
    admitted = not reasons
    return AdmissionResult(
        admitted=admitted,
        dispatchable=admitted and role == "x24-compute",
        coordinator=admitted and role == "x48-coordinator",
        reasons=tuple(reasons),
    )
