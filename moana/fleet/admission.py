#!/usr/bin/env python3
"""Fail-closed admission checks for the Moana X48 + four-X24 fleet.

This module validates an attested manifest. It does not probe the network,
launch jobs, or silently fall back to public IPs.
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
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(float(value))
        and 0 <= float(value) <= 100
    )


def _private_vpc_ipv4(value: Any) -> bool:
    if not _nonempty(value):
        return False
    try:
        address = ipaddress.ip_address(value)
    except ValueError:
        return False
    return address.version == 4 and any(address in network for network in RFC1918)


def _age_ok(value: Any, ttl: int) -> bool:
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(float(value))
        and 0 <= float(value) <= ttl
    )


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
    return reasons


def evaluate_manifest(manifest: dict[str, Any], minimum_workers: int = 1) -> dict[str, Any]:
    if manifest.get("schema_version") != 1:
        raise ValueError("unsupported schema_version")
    hub = manifest.get("hub")
    policy = manifest.get("policy")
    workers = manifest.get("workers")
    if not isinstance(hub, dict) or not isinstance(policy, dict) or not isinstance(workers, list):
        raise ValueError("manifest must contain hub, policy, and workers objects")
    max_workers = int(policy.get("max_workers", 0))
    if max_workers < 1 or max_workers > 4:
        raise ValueError("max_workers must be between 1 and 4")
    if len(workers) > max_workers:
        raise ValueError("worker roster exceeds max_workers")
    if minimum_workers < 1 or minimum_workers > max_workers:
        raise ValueError("minimum_workers must be between 1 and max_workers")

    slots = [worker.get("slot") for worker in workers if isinstance(worker, dict)]
    if len(slots) != len(workers) or len(set(slots)) != len(slots):
        raise ValueError("worker slots must be unique objects")

    hub_reasons = _hub_reasons(hub, policy)
    admitted: list[str] = []
    denied: dict[str, list[str]] = {}
    for worker in workers:
        slot = str(worker["slot"])
        reasons = list(hub_reasons)
        if not hub_reasons:
            reasons.extend(_worker_reasons(worker, hub, policy))
        else:
            reasons.append("hub_not_admitted")
        if reasons:
            denied[slot] = sorted(set(reasons))
        else:
            admitted.append(slot)

    return {
        "ready": not hub_reasons,
        "hub_denied_reasons": hub_reasons,
        "admitted_workers": admitted,
        "denied_workers": denied,
        "admitted_count": len(admitted),
        "minimum_workers": minimum_workers,
        "minimum_workers_met": len(admitted) >= minimum_workers,
        "dispatch_permitted": len(admitted) >= minimum_workers and not hub_reasons,
        "dispatch_note": "preflight only; a separate scheduler must acquire a lease before launching work",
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
    return 0 if report["minimum_workers_met"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
