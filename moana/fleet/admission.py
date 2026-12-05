#!/usr/bin/env python3
"""Fail-closed schema and telemetry preflight for the Moana fleet.

A manifest is self-reported input. This module never authenticates a worker,
verifies a private route, acquires a lease, or authorizes/launches jobs.
"""

from __future__ import annotations

import argparse
import ipaddress
import json
import math
import sys
from pathlib import Path
from typing import Any

RFC1918 = (
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
)


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _percent(value: Any) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        numeric = float(value)
    except (OverflowError, TypeError, ValueError):
        return False
    return math.isfinite(numeric) and 0 <= numeric <= 100


def _finite_nonnegative(value: Any) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        numeric = float(value)
    except (OverflowError, TypeError, ValueError):
        return False
    return math.isfinite(numeric) and numeric >= 0


def _private_vpc_ipv4(value: Any) -> bool:
    if not _nonempty(value):
        return False
    try:
        address = ipaddress.ip_address(value)
    except ValueError:
        return False
    return address.version == 4 and any(address in network for network in RFC1918)


def _age_ok(value: Any, ttl: int) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        numeric = float(value)
    except (OverflowError, TypeError, ValueError):
        return False
    return math.isfinite(numeric) and 0 <= numeric <= ttl


def _sha256_digest(value: Any) -> bool:
    if not isinstance(value, str) or len(value) != 64:
        return False
    return all(character in "0123456789abcdefABCDEF" for character in value)


def _zero_cost(value: Any) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        numeric = float(value)
    except (OverflowError, TypeError, ValueError):
        return False
    return math.isfinite(numeric) and numeric == 0.0


def _resource_reasons(label: str, record: dict[str, Any], policy: dict[str, Any]) -> list[str]:
    reasons: list[str] = []
    for field, limit_key in (
        ("cpu_psi_some_avg10_pct", "cpu_psi_some_avg10_pct_max"),
        ("io_psi_some_avg10_pct", "io_psi_some_avg10_pct_max"),
        ("io_psi_full_avg10_pct", "io_psi_full_avg10_pct_max"),
        ("root_disk_used_pct", "root_disk_used_pct_max"),
    ):
        value = record.get(field)
        if not _percent(value) or float(value) > float(policy[limit_key]):
            reasons.append(f"{label}_{field}_exceeded_or_unknown")

    d_state = record.get("d_state_processes")
    if type(d_state) is not int or d_state < 0 or d_state > policy["d_state_processes_max"]:
        reasons.append(f"{label}_d_state_processes_exceeded_or_unknown")

    scratch = record.get("scratch_free_gib")
    if not _finite_nonnegative(scratch) or float(scratch) < float(policy["scratch_free_gib_min"]):
        reasons.append(f"{label}_scratch_free_gib_below_minimum_or_unknown")
    return reasons


def _route_attestation_reasons(worker: dict[str, Any]) -> list[str]:
    """Check only the self-reported receipt shape; never authenticate it here."""
    reasons: list[str] = []
    attestation = worker.get("route_attestation")
    if not isinstance(attestation, dict):
        return ["private_route_attestation_missing_or_invalid"]

    if not _sha256_digest(attestation.get("receipt_sha256")):
        reasons.append("private_route_receipt_hash_missing_or_invalid")
    required_true = (
        "same_vpc",
        "same_region",
        "same_az",
        "direct_private_ip",
        "bidirectional",
    )
    for field in required_true:
        if attestation.get(field) is not True:
            reasons.append(f"private_route_{field}_not_verified")
    required_false = (
        "nat_gateway",
        "internet_gateway",
        "cross_vpc",
        "cross_az",
        "cross_region",
        "public_ip_fallback",
    )
    for field in required_false:
        if attestation.get(field) is not False:
            reasons.append(f"private_route_{field}_forbidden")
    if not _zero_cost(attestation.get("estimated_egress_usd_per_gb")):
        reasons.append("private_route_nonzero_or_unknown_egress_cost")
    return reasons


def _hub_reasons(hub: dict[str, Any], policy: dict[str, Any]) -> list[str]:
    reasons: list[str] = []
    if hub.get("status") != "online":
        reasons.append("hub_not_online")
    if not _nonempty(hub.get("device_id")):
        reasons.append("hub_device_id_missing")
    if policy.get("require_private_vpc", True) and not _private_vpc_ipv4(hub.get("private_ip")):
        reasons.append("hub_private_vpc_ip_missing_or_invalid")
    if not _nonempty(hub.get("vpc_id")):
        reasons.append("hub_vpc_id_missing")
    if policy.get("require_same_az_private_path", True):
        if not _nonempty(hub.get("region")):
            reasons.append("hub_region_missing")
        if not _nonempty(hub.get("availability_zone")):
            reasons.append("hub_availability_zone_missing")
    cpu = hub.get("cpu_busy_pct")
    if not _percent(cpu) or float(cpu) > float(policy["hub_cpu_busy_pct_max"]):
        reasons.append("hub_cpu_budget_exceeded_or_unknown")
    memory = hub.get("memory_available_pct")
    if not _percent(memory) or float(memory) < float(policy["memory_available_pct_min"]):
        reasons.append("hub_memory_reserve_insufficient_or_unknown")
    if not _age_ok(hub.get("heartbeat_age_sec"), int(policy["heartbeat_ttl_sec"])):
        reasons.append("hub_heartbeat_stale_or_unknown")
    if policy.get("require_clean_workspace", True) and hub.get("workspace_clean") is not True:
        reasons.append("hub_workspace_not_clean")
    if not _nonempty(hub.get("git_main_sha")):
        reasons.append("hub_git_main_sha_missing")
    reasons.extend(_resource_reasons("hub", hub, policy))
    return reasons


def _worker_reasons(
    worker: dict[str, Any], hub: dict[str, Any], policy: dict[str, Any]
) -> list[str]:
    reasons: list[str] = []
    if worker.get("status") != "online":
        reasons.append("worker_not_online")
    if not _nonempty(worker.get("device_id")):
        reasons.append("worker_device_id_missing")
    if policy.get("require_private_vpc", True) and not _private_vpc_ipv4(worker.get("private_ip")):
        reasons.append("worker_private_vpc_ip_missing_or_invalid")
    if policy.get("require_same_vpc", True) and worker.get("vpc_id") != hub.get("vpc_id"):
        reasons.append("worker_vpc_mismatch")
    if policy.get("require_same_az_private_path", True):
        if not _nonempty(worker.get("region")) or worker.get("region") != hub.get("region"):
            reasons.append("worker_region_mismatch")
        if not _nonempty(worker.get("availability_zone")) or worker.get("availability_zone") != hub.get("availability_zone"):
            reasons.append("worker_availability_zone_mismatch")
        reasons.extend(_route_attestation_reasons(worker))
    if worker.get("route_verified") is not True:
        reasons.append("private_vpc_route_not_verified")
    if worker.get("network_path") != "vpc-private":
        reasons.append("network_path_not_private_vpc")
    if worker.get("public_ip_fallback_used") is not False:
        reasons.append("public_ip_fallback_forbidden")
    cpu = worker.get("cpu_busy_pct")
    if not _percent(cpu) or float(cpu) > float(policy["worker_cpu_busy_pct_max"]):
        reasons.append("worker_cpu_budget_exceeded_or_unknown")
    memory = worker.get("memory_available_pct")
    if not _percent(memory) or float(memory) < float(policy["memory_available_pct_min"]):
        reasons.append("worker_memory_reserve_insufficient_or_unknown")
    if not _age_ok(worker.get("heartbeat_age_sec"), int(policy["heartbeat_ttl_sec"])):
        reasons.append("worker_heartbeat_stale_or_unknown")
    active_jobs = worker.get("active_jobs")
    if (
        not isinstance(active_jobs, int)
        or isinstance(active_jobs, bool)
        or active_jobs < 0
        or active_jobs >= int(policy["max_parallel_jobs_per_worker"])
    ):
        reasons.append("worker_job_slot_unavailable")
    if policy.get("require_clean_workspace", True) and worker.get("workspace_clean") is not True:
        reasons.append("worker_workspace_not_clean")
    if not _nonempty(worker.get("branch")):
        reasons.append("worker_branch_missing")
    if policy.get("require_git_base_match", True):
        if worker.get("git_base_sha") != hub.get("git_main_sha"):
            reasons.append("worker_git_base_mismatch")
    reasons.extend(_resource_reasons("worker", worker, policy))
    return reasons


def _validate_policy(policy: dict[str, Any], minimum_workers: int) -> int:
    """Validate exact JSON types and conservative resource/security bounds."""
    if type(minimum_workers) is not int:
        raise ValueError("minimum_workers must be an integer, not a boolean or coercible value")

    max_workers = policy.get("max_workers")
    if type(max_workers) is not int or not 1 <= max_workers <= 4:
        raise ValueError("max_workers must be an integer between 1 and 4")
    if not 1 <= minimum_workers <= max_workers:
        raise ValueError("minimum_workers must be between 1 and max_workers")

    integer_bounds = {
        "max_parallel_jobs_per_worker": (1, 1),
        "heartbeat_ttl_sec": (1, 60),
        "max_task_runtime_sec": (1, 3600),
    }
    for key, (minimum, maximum) in integer_bounds.items():
        value = policy.get(key)
        if type(value) is not int or not minimum <= value <= maximum:
            raise ValueError(f"{key} must be an integer between {minimum} and {maximum}")

    percent_bounds = {
        "hub_cpu_busy_pct_max": (0, 75),
        "worker_cpu_busy_pct_max": (0, 70),
        "cpu_psi_some_avg10_pct_max": (0, 5),
        "io_psi_some_avg10_pct_max": (0, 5),
        "io_psi_full_avg10_pct_max": (0, 5),
        "root_disk_used_pct_max": (0, 85),
        "memory_available_pct_min": (20, 100),
        "cpu_quota_pct": (1, 60),
        "memory_limit_pct": (1, 70),
    }
    for key, (minimum, maximum) in percent_bounds.items():
        value = policy.get(key)
        if not _percent(value) or not minimum <= float(value) <= maximum:
            raise ValueError(f"{key} must be a finite percentage in [{minimum}, {maximum}]")

    d_state_limit = policy.get("d_state_processes_max")
    if type(d_state_limit) is not int or d_state_limit != 0:
        raise ValueError("d_state_processes_max must remain integer 0")
    scratch_min = policy.get("scratch_free_gib_min")
    if not _finite_nonnegative(scratch_min) or float(scratch_min) < 32:
        raise ValueError("scratch_free_gib_min must be finite and at least 32 GiB")

    required_flags = {
        "require_private_vpc": True,
        "require_same_vpc": True,
        "require_clean_workspace": True,
        "require_git_base_match": True,
        "require_same_az_private_path": True,
        "allow_public_ip_fallback": False,
    }
    for key, expected in required_flags.items():
        value = policy.get(key)
        if type(value) is not bool or value is not expected:
            raise ValueError(f"{key} must be exactly {expected}")

    return max_workers


def evaluate_manifest(manifest: dict[str, Any], minimum_workers: int = 1) -> dict[str, Any]:
    if not isinstance(manifest, dict) or type(manifest.get("schema_version")) is not int or manifest.get("schema_version") != 1:
        raise ValueError("schema_version must be integer 1")
    hub = manifest.get("hub")
    policy = manifest.get("policy")
    workers = manifest.get("workers")
    if not isinstance(hub, dict) or not isinstance(policy, dict) or not isinstance(workers, list):
        raise ValueError("manifest must contain hub, policy, and workers objects")
    max_workers = _validate_policy(policy, minimum_workers)
    if len(workers) > max_workers:
        raise ValueError("worker roster exceeds max_workers")

    slots = [worker.get("slot") for worker in workers if isinstance(worker, dict)]
    if len(slots) != len(workers) or any(not _nonempty(slot) for slot in slots):
        raise ValueError("worker slots must be nonempty strings")
    if len(set(slots)) != len(slots):
        raise ValueError("worker slots must be unique")

    hub_reasons = _hub_reasons(hub, policy)
    preflight_eligible: list[str] = []
    denied: dict[str, list[str]] = {}
    seen_device_ids = {hub["device_id"]} if _nonempty(hub.get("device_id")) else set()
    seen_private_ips = {hub["private_ip"]} if _private_vpc_ipv4(hub.get("private_ip")) else set()
    for worker in workers:
        slot = str(worker["slot"])
        reasons = list(hub_reasons)
        if not hub_reasons:
            reasons.extend(_worker_reasons(worker, hub, policy))
            device_id = worker.get("device_id")
            if _nonempty(device_id):
                if device_id in seen_device_ids:
                    reasons.append("worker_device_identity_duplicate")
                else:
                    seen_device_ids.add(device_id)
            private_ip = worker.get("private_ip")
            if _private_vpc_ipv4(private_ip):
                if private_ip in seen_private_ips:
                    reasons.append("worker_private_ip_duplicate")
                else:
                    seen_private_ips.add(private_ip)
        else:
            reasons.append("hub_not_admitted")
        if reasons:
            denied[slot] = sorted(set(reasons))
        else:
            preflight_eligible.append(slot)

    preflight_passed = len(preflight_eligible) >= minimum_workers and not hub_reasons
    return {
        "ready": not hub_reasons,
        "preflight_passed": preflight_passed,
        "hub_denied_reasons": hub_reasons,
        "preflight_eligible_workers": preflight_eligible,
        "preflight_eligible_count": len(preflight_eligible),
        "denied_workers": denied,
        # Compatibility fields deliberately describe actual admission, which
        # this preflight-only module never performs.
        "admitted_workers": [],
        "admitted_count": 0,
        "minimum_workers": minimum_workers,
        "minimum_workers_met": preflight_passed,
        # A manifest is self-reported input. This module has no authenticated
        # control-plane context, signed lease, or operator-approval token, so
        # it is categorically incapable of authorizing execution.
        "dispatch_permitted": False,
        "dispatch_authority": "none",
        "dispatch_blockers": [
            "trusted_control_plane_authentication_required",
            "private_route_and_transfer_cost_attestation_required",
            "fenced_worker_lease_required",
            "operator_approval_required",
            "scheduler_dispatch_not_implemented",
        ],
        "dispatch_note": "schema and telemetry preflight only; this result never authorizes dispatch",
        "status": "preflight_ready_dispatch_blocked" if preflight_passed else "preflight_blocked_dispatch_blocked",
    }


def load_manifest(path: str | Path) -> dict[str, Any]:
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest",
        default=str(Path(__file__).with_name("fleet.example.json")),
    )
    parser.add_argument("--minimum-workers", type=int, default=1)
    parser.add_argument("--require-all", action="store_true")
    args = parser.parse_args(argv)
    try:
        manifest = load_manifest(args.manifest)
        minimum = int(manifest["policy"]["max_workers"]) if args.require_all else args.minimum_workers
        report = evaluate_manifest(manifest, minimum_workers=minimum)
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        print(json.dumps({"error": str(exc), "dispatch_permitted": False}, indent=2))
        return 2
    print(json.dumps(report, indent=2, sort_keys=True))
    # Exit zero means only that the requested preflight threshold passed.
    # dispatch_permitted remains false for every manifest.
    return 0 if report["preflight_passed"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
