"""Fail-closed validation for X48 <-> X24 VPC-private research handoffs.

This validates a signed-off manifest's structure and policy receipts. It does
not itself prove a VPC route, authenticate a worker, or dispatch a task; the
coordinator must supply trusted policy SHA and fresh route/resource receipts.
"""
from datetime import datetime, timedelta, timezone
from ipaddress import ip_address, ip_network
from pathlib import PurePosixPath
import math
import re


WORKER_ROLES = {
    "x24-01": ("conditional-compute", "compute"),
    "x24-02": ("observer", "observe"),
    "x24-i8g": ("repository-observer", "repository-observe"),
    "x24-original": ("control-plane-witness", "witness"),
}

_SHA40 = re.compile(r"^[0-9a-f]{40}$")
_SHA64 = re.compile(r"^[0-9a-f]{64}$")
_TASK = re.compile(r"^NS-[0-9]+$")
_BRANCH = re.compile(r"^research/NS-[0-9]+-[a-z0-9-]+$")


class AdmissionError(ValueError):
    """A handoff manifest fails a fail-closed admission check."""


def _need(mapping, key, kind, where):
    if not isinstance(mapping, dict) or key not in mapping:
        raise AdmissionError(f"missing {where}.{key}")
    value = mapping[key]
    numeric_kind = kind in (int, float) or (
        isinstance(kind, tuple) and any(item in (int, float) for item in kind)
    )
    if not isinstance(value, kind) or (isinstance(value, bool) and numeric_kind):
        raise AdmissionError(f"invalid {where}.{key}")
    return value


def _number(mapping, key, where, *, minimum=0):
    value = _need(mapping, key, (int, float), where)
    try:
        finite = math.isfinite(value)
    except (OverflowError, TypeError, ValueError):
        finite = False
    if not finite:
        raise AdmissionError(f"{where}.{key} must be finite")
    if value < minimum:
        raise AdmissionError(f"{where}.{key} below minimum")
    return value


def _integer(mapping, key, where, *, minimum=0):
    value = _need(mapping, key, int, where)
    if value < minimum:
        raise AdmissionError(f"{where}.{key} below minimum")
    return value


def _utc_timestamp(value, where):
    if not isinstance(value, str):
        raise AdmissionError(f"invalid {where}")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise AdmissionError(f"invalid {where}") from exc
    if parsed.tzinfo is None or parsed.utcoffset() != timedelta(0):
        raise AdmissionError(f"{where} must be UTC with an explicit offset")
    return parsed


def _private_vpc_ip(value, where):
    if not isinstance(value, str):
        raise AdmissionError(f"invalid {where}")
    try:
        address = ip_address(value)
    except ValueError as exc:
        raise AdmissionError(f"invalid {where}") from exc
    if not address.is_private or address.is_loopback or address.is_link_local:
        raise AdmissionError(f"{where} must be a private VPC address")
    return address


def validate_manifest(manifest, *, now, expected_policy_sha256, expected_vpc_cidrs):
    """Validate a worker handoff; raise AdmissionError on any failed gate."""
    if not isinstance(now, datetime) or now.tzinfo is None or now.utcoffset() != timedelta(0):
        raise AdmissionError("now must be an aware UTC datetime")
    if not isinstance(expected_policy_sha256, str) or not _SHA64.fullmatch(expected_policy_sha256):
        raise AdmissionError("invalid trusted policy SHA-256")
    if not isinstance(expected_vpc_cidrs, (list, tuple)) or not expected_vpc_cidrs:
        raise AdmissionError("trusted VPC CIDR allowlist is required")
    try:
        vpc_networks = tuple(
            ip_network(cidr, strict=False)
            for cidr in expected_vpc_cidrs
        )
    except ValueError as exc:
        raise AdmissionError("invalid trusted VPC CIDR allowlist") from exc
    if not isinstance(manifest, dict):
        raise AdmissionError("manifest must be an object")

    if _need(manifest, "schema_version", str, "manifest") != "1":
        raise AdmissionError("unsupported schema_version")
    task_id = _need(manifest, "task_id", str, "manifest")
    if not _TASK.fullmatch(task_id):
        raise AdmissionError("invalid task_id")
    branch = _need(manifest, "branch", str, "manifest")
    if not _BRANCH.fullmatch(branch) or not branch.startswith(f"research/{task_id}-"):
        raise AdmissionError("branch must be an isolated task branch")
    base_sha = _need(manifest, "base_sha", str, "manifest")
    if not _SHA40.fullmatch(base_sha):
        raise AdmissionError("invalid base_sha")

    worker_id = _need(manifest, "worker_id", str, "manifest")
    if worker_id not in WORKER_ROLES:
        raise AdmissionError("worker is not in the pinned X24 role map")
    expected_role, expected_action = WORKER_ROLES[worker_id]
    if _need(manifest, "role", str, "manifest") != expected_role:
        raise AdmissionError("worker role does not match pinned role map")
    if _need(manifest, "action", str, "manifest") != expected_action:
        raise AdmissionError("requested action is not authorized for this worker")

    if _need(manifest, "publication_owner", str, "manifest") != "x48":
        raise AdmissionError("X48 must remain the sole publication owner")
    if _need(manifest, "worker_git_push_allowed", bool, "manifest") is not False:
        raise AdmissionError("workers may not publish Git branches directly")
    if _need(manifest, "public_egress_allowed", bool, "manifest") is not False:
        raise AdmissionError("public egress is prohibited for worker handoffs")

    transport = _need(manifest, "transport", dict, "manifest")
    if _need(transport, "mode", str, "transport") != "vpc-private":
        raise AdmissionError("transport must be VPC-private")
    direction = _need(transport, "direction", str, "transport")
    source_id = _need(transport, "source_id", str, "transport")
    destination_id = _need(transport, "destination_id", str, "transport")
    if direction == "x48-to-worker":
        endpoints_match = source_id == "x48" and destination_id == worker_id
    elif direction == "worker-to-x48":
        endpoints_match = source_id == worker_id and destination_id == "x48"
    else:
        endpoints_match = False
    if not endpoints_match:
        raise AdmissionError("transport endpoints do not match X48 and the pinned worker")
    source_ip = _private_vpc_ip(_need(transport, "source_ip", str, "transport"), "transport.source_ip")
    destination_ip = _private_vpc_ip(_need(transport, "destination_ip", str, "transport"), "transport.destination_ip")
    if source_ip == destination_ip:
        raise AdmissionError("source and destination IPs must differ")
    if not any(source_ip in network for network in vpc_networks):
        raise AdmissionError("source IP is outside the trusted VPC CIDRs")
    if not any(destination_ip in network for network in vpc_networks):
        raise AdmissionError("destination IP is outside the trusted VPC CIDRs")
    if _need(transport, "route_verified", bool, "transport") is not True:
        raise AdmissionError("private route has not been verified")

    artifact = _need(manifest, "artifact", dict, "manifest")
    digest = _need(artifact, "sha256", str, "artifact")
    if not _SHA64.fullmatch(digest):
        raise AdmissionError("invalid artifact SHA-256")
    relative_path = _need(artifact, "relative_path", str, "artifact")
    path = PurePosixPath(relative_path)
    if path.is_absolute() or not path.parts or any(part in ("", ".", "..") for part in path.parts):
        raise AdmissionError("artifact path must be a safe relative path")

    lease_epoch = _integer(manifest, "lease_epoch", "manifest", minimum=1)
    expires_at = _utc_timestamp(_need(manifest, "lease_expires_at", str, "manifest"), "lease_expires_at")
    if expires_at <= now:
        raise AdmissionError("lease has expired")

    admission = _need(manifest, "admission", dict, "manifest")
    if _need(admission, "open", bool, "admission") is not True:
        raise AdmissionError("Moana admission is closed")
    if _integer(admission, "epoch", "admission", minimum=1) != lease_epoch:
        raise AdmissionError("admission and lease epochs differ")
    if _need(admission, "coordinator_id", str, "admission") != "x48":
        raise AdmissionError("X48 must be the task coordinator")

    policy = _need(manifest, "resource_policy", dict, "manifest")
    policy_sha = _need(policy, "sha256", str, "resource_policy")
    if not _SHA64.fullmatch(policy_sha) or policy_sha != expected_policy_sha256:
        raise AdmissionError("resource policy SHA does not match X48's trusted policy")
    cpu_max = _number(policy, "cpu_psi_avg10_max_pct", "resource_policy")
    io_max = _number(policy, "io_psi_avg10_max_pct", "resource_policy")
    if cpu_max > 100 or io_max > 100:
        raise AdmissionError("PSI policy limits cannot exceed 100 percent")
    root_min = _integer(policy, "root_free_min_bytes", "resource_policy")
    scratch_min = _integer(policy, "scratch_free_min_bytes", "resource_policy")
    shm_min = _integer(policy, "shm_free_min_bytes", "resource_policy")
    max_leases = _integer(policy, "max_active_leases", "resource_policy", minimum=1)
    max_snapshot_age = _integer(policy, "max_snapshot_age_seconds", "resource_policy", minimum=1)

    snapshot = _need(manifest, "resource_snapshot", dict, "manifest")
    sampled_at = _utc_timestamp(_need(snapshot, "sampled_at", str, "resource_snapshot"), "resource_snapshot.sampled_at")
    age = (now - sampled_at).total_seconds()
    if age < 0 or age > max_snapshot_age:
        raise AdmissionError("resource snapshot is stale or from the future")
    cpu = _number(snapshot, "cpu_psi_avg10_pct", "resource_snapshot")
    io = _number(snapshot, "io_psi_avg10_pct", "resource_snapshot")
    if cpu > 100 or io > 100:
        raise AdmissionError("PSI snapshot values cannot exceed 100 percent")
    root_free = _integer(snapshot, "root_free_bytes", "resource_snapshot")
    scratch_free = _integer(snapshot, "scratch_free_bytes", "resource_snapshot")
    shm_free = _integer(snapshot, "shm_free_bytes", "resource_snapshot")
    active_leases = _integer(snapshot, "active_leases", "resource_snapshot")
    if cpu > cpu_max:
        raise AdmissionError("CPU pressure exceeds policy")
    if io > io_max:
        raise AdmissionError("I/O pressure exceeds policy")
    if root_free < root_min:
        raise AdmissionError("root free space below policy")
    if scratch_free < scratch_min:
        raise AdmissionError("scratch free space below policy")
    if shm_free < shm_min:
        raise AdmissionError("shared-memory free space below policy")
    if active_leases >= max_leases:
        raise AdmissionError("active lease limit reached")

    return {
        "task_id": task_id,
        "worker_id": worker_id,
        "role": expected_role,
        "action": expected_action,
        "base_sha": base_sha,
        "artifact_sha256": digest,
        "lease_epoch": lease_epoch,
        "publication_owner": "x48",
        "transport": "vpc-private",
        "admitted": True,
    }
