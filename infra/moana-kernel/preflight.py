#!/usr/bin/env python3
"""Fail-closed admission preflight for a four-x24 Moana worker manifest.

This tool validates identity, private routing, resource policy, heartbeat, and
pressure metrics. It never submits jobs or executes worker code.
"""
from __future__ import annotations

import argparse
import ipaddress
import json
import math
import os
import re
import shutil
import sys
from pathlib import Path
from typing import Any


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _private_ip(value: Any) -> bool:
    if not _nonempty(value):
        return False
    try:
        return ipaddress.ip_address(value).is_private
    except ValueError:
        return False


def validate_manifest(manifest: dict[str, Any], metrics: dict[str, float]) -> list[str]:
    errors: list[str] = []
    coordinator = manifest.get("coordinator")
    network_policy = manifest.get("network_policy")
    policy = manifest.get("resource_policy")
    workers = manifest.get("workers")

    if manifest.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if not isinstance(coordinator, dict):
        errors.append("coordinator object is missing")
        coordinator = {}
    if not _nonempty(coordinator.get("vpc_id")):
        errors.append("coordinator.vpc_id is not configured")
    if not _private_ip(coordinator.get("private_ip")):
        errors.append("coordinator.private_ip must be a private address")
    if coordinator.get("max_jobs") != 1:
        errors.append("coordinator.max_jobs must remain 1")
    if coordinator.get("cpu_slots") != 1:
        errors.append("coordinator.cpu_slots must remain 1")

    if not isinstance(network_policy, dict):
        errors.append("network_policy object is missing")
        network_policy = {}
    if network_policy.get("allow_public_egress") is not False:
        errors.append("network_policy.allow_public_egress must be false")
    allowed_raw = network_policy.get("allowed_path_kinds", [])
    allowed_kinds = set(allowed_raw) if isinstance(allowed_raw, list) and all(
        isinstance(item, str) for item in allowed_raw
    ) else set()
    if not {"same_vpc", "vpc_peering", "transit_gateway"}.issubset(allowed_kinds):
        errors.append("network_policy must explicitly allow only supported private path kinds")
    if network_policy.get("require_private_route_verified") is not True:
        errors.append("private route verification must be required")

    if not isinstance(policy, dict):
        errors.append("resource_policy object is missing")
        policy = {}

    required_policy = {
        "min_ready_workers": 4,
        "max_parallel_workers": 2,
        "per_job_cpu_slots": 2,
        "per_job_io_slots": 1,
        "per_job_memory_gib": 8,
        "coordinator_max_jobs": 1,
        "coordinator_cpu_slots": 1,
        "worker_min_cpu_cores": 24,
    }
    for key, expected in required_policy.items():
        if policy.get(key) != expected:
            errors.append(f"resource_policy.{key} must equal {expected}")

    ttl = policy.get("heartbeat_ttl_seconds")
    if not _number(ttl) or ttl <= 0:
        errors.append("resource_policy.heartbeat_ttl_seconds must be positive")
        ttl = 0
    cpu_limit = policy.get("cpu_psi_avg10_max")
    io_limit = policy.get("io_psi_avg10_max")
    io_full_limit = policy.get("io_full_psi_avg10_max")
    reserve = policy.get("coordinator_memory_reserve_gib", 16)
    load_limit = policy.get("load1_per_cpu_max", 0.75)
    root_free_min = policy.get("root_free_gib_min", 10)
    for key, value in (
        ("cpu_psi_avg10_max", cpu_limit),
        ("io_psi_avg10_max", io_limit),
        ("io_full_psi_avg10_max", io_full_limit),
        ("coordinator_memory_reserve_gib", reserve),
        ("load1_per_cpu_max", load_limit),
        ("root_free_gib_min", root_free_min),
    ):
        if not _number(value) or value < 0:
            errors.append(f"resource_policy.{key} must be a nonnegative number")

    for key in ("cpu_psi_avg10", "io_psi_avg10", "io_full_psi_avg10", "memory_available_gib"):
        if not _number(metrics.get(key)):
            errors.append(f"coordinator metric {key} is missing or invalid")
    if _number(cpu_limit) and _number(metrics.get("cpu_psi_avg10")) and metrics["cpu_psi_avg10"] > cpu_limit:
        errors.append("coordinator CPU PSI exceeds admission threshold")
    if _number(io_limit) and _number(metrics.get("io_psi_avg10")) and metrics["io_psi_avg10"] > io_limit:
        errors.append("coordinator I/O PSI exceeds admission threshold")
    if _number(io_full_limit) and _number(metrics.get("io_full_psi_avg10")) and metrics["io_full_psi_avg10"] > io_full_limit:
        errors.append("coordinator full I/O PSI exceeds admission threshold")
    per_job_memory_for_calc = policy.get("per_job_memory_gib", 8)
    coordinator_jobs_for_calc = policy.get("coordinator_max_jobs", 1)
    if not _number(per_job_memory_for_calc):
        per_job_memory_for_calc = 8
    if not _number(coordinator_jobs_for_calc):
        coordinator_jobs_for_calc = 1
    required_memory = (
        float(per_job_memory_for_calc) * float(coordinator_jobs_for_calc) + float(reserve)
        if _number(reserve) else 0.0
    )
    if _number(metrics.get("memory_available_gib")) and metrics["memory_available_gib"] < required_memory:
        errors.append("coordinator available memory is below reserve plus active-job budget")
    coordinator_load = metrics.get("load1")
    coordinator_cores = metrics.get("cpu_cores")
    if not _number(coordinator_load) or coordinator_load < 0 or not _number(coordinator_cores) or coordinator_cores < 1:
        errors.append("coordinator load1 or cpu_cores is missing or invalid")
    elif _number(load_limit) and coordinator_load / coordinator_cores > load_limit:
        errors.append("coordinator normalized load exceeds admission threshold")
    if not _number(metrics.get("root_free_gib")):
        errors.append("coordinator root_free_gib is missing or invalid")
    elif _number(root_free_min) and metrics["root_free_gib"] < root_free_min:
        errors.append("coordinator root filesystem free space is below admission reserve")

    if not isinstance(workers, list) or len(workers) != 4:
        errors.append("workers must contain exactly four x24 entries")
        workers = workers if isinstance(workers, list) else []

    names: set[str] = set()
    worker_ids: set[str] = set()
    private_ips: set[str] = set()
    ready_count = 0
    coordinator_vpc = coordinator.get("vpc_id")

    for index, worker in enumerate(workers):
        label = worker.get("name") if isinstance(worker, dict) else None
        label = label if _nonempty(label) else f"workers[{index}]"
        before = len(errors)
        if not isinstance(worker, dict):
            errors.append(f"{label}: entry must be an object")
            continue

        name = worker.get("name")
        if not _nonempty(name) or name in names:
            errors.append(f"{label}: name must be nonempty and unique")
        else:
            names.add(name)

        worker_id = worker.get("worker_id")
        if not _nonempty(worker_id) or worker_id in worker_ids:
            errors.append(f"{label}: worker_id must be registered and unique")
        else:
            worker_ids.add(worker_id)

        if worker.get("status") != "ready":
            errors.append(f"{label}: status must be ready")
        if not _private_ip(worker.get("private_ip")):
            errors.append(f"{label}: private_ip must be a private address")
        elif worker.get("private_ip") in private_ips:
            errors.append(f"{label}: private_ip must be unique")
        else:
            private_ips.add(worker.get("private_ip"))

        worker_vpc = worker.get("vpc_id")
        if not _nonempty(worker_vpc):
            errors.append(f"{label}: vpc_id is not configured")

        path = worker.get("network_path")
        if not isinstance(path, dict):
            errors.append(f"{label}: network_path object is missing")
            path = {}
        kind = path.get("kind")
        if not isinstance(kind, str) or kind not in {"same_vpc", "vpc_peering", "transit_gateway"}:
            errors.append(f"{label}: network path must be same_vpc, vpc_peering, or transit_gateway")
        if path.get("private_route_verified") is not True:
            errors.append(f"{label}: private route has not been verified")
        if path.get("public_egress") is not False:
            errors.append(f"{label}: public egress must be false")
        if kind == "same_vpc" and _nonempty(worker_vpc) and _nonempty(coordinator_vpc):
            if worker_vpc != coordinator_vpc:
                errors.append(f"{label}: same_vpc worker VPC differs from coordinator VPC")
        if isinstance(kind, str) and kind in {"vpc_peering", "transit_gateway"} and not _nonempty(path.get("route_id")):
            errors.append(f"{label}: private peering/transit route_id is required")

        auth_ref = worker.get("auth_ref")
        if not _nonempty(auth_ref) or not auth_ref.startswith(("secrets://", "vault://")):
            errors.append(f"{label}: auth_ref must be a secrets:// or vault:// reference")
        elif any(marker in auth_ref for marker in ("-----BEGIN", "ghp_", "AKIA", "Bearer ")):
            errors.append(f"{label}: auth_ref appears to contain a secret; store only a reference")

        heartbeat = worker.get("heartbeat_age_seconds")
        if not _number(heartbeat) or heartbeat < 0 or heartbeat > ttl:
            errors.append(f"{label}: heartbeat is missing, invalid, or stale")

        min_cpu = policy.get("worker_min_cpu_cores", 24)
        if not _number(min_cpu):
            min_cpu = 24
        if not _number(worker.get("cpu_cores")) or worker["cpu_cores"] < min_cpu:
            errors.append(f"{label}: worker must expose at least {min_cpu} CPU cores")
        per_job_memory = policy.get("per_job_memory_gib", 8)
        if not _number(per_job_memory):
            per_job_memory = 8
        if not _number(worker.get("free_memory_gib")) or worker["free_memory_gib"] < per_job_memory:
            errors.append(f"{label}: free memory is below the per-job memory budget")
        worker_load = worker.get("load1")
        worker_cores = worker.get("cpu_cores")
        if not _number(worker_load) or worker_load < 0 or not _number(worker_cores) or worker_cores < 1:
            errors.append(f"{label}: load1 or cpu_cores is missing or invalid")
        elif _number(load_limit) and worker_load / worker_cores > load_limit:
            errors.append(f"{label}: normalized load exceeds admission threshold")
        if not _number(worker.get("root_free_gib")):
            errors.append(f"{label}: root_free_gib is missing or invalid")
        elif _number(root_free_min) and worker["root_free_gib"] < root_free_min:
            errors.append(f"{label}: root filesystem free space is below admission reserve")
        if not _number(cpu_limit) or not _number(worker.get("cpu_psi_avg10")) or worker["cpu_psi_avg10"] > cpu_limit:
            errors.append(f"{label}: CPU PSI is missing or exceeds admission threshold")
        if not _number(io_limit) or not _number(worker.get("io_psi_avg10")) or worker["io_psi_avg10"] > io_limit:
            errors.append(f"{label}: I/O PSI is missing or exceeds admission threshold")

        if len(errors) == before:
            ready_count += 1

    min_ready = policy.get("min_ready_workers", 4)
    max_parallel = policy.get("max_parallel_workers", 2)
    if _number(min_ready) and ready_count < min_ready:
        errors.append(f"only {ready_count} workers are ready; {min_ready} are required")
    if _number(max_parallel) and max_parallel > ready_count:
        errors.append("max_parallel_workers exceeds the ready-worker count")

    return errors


def _read_avg10(path: Path, line_name: str) -> float:
    for line in path.read_text().splitlines():
        if line.startswith(line_name + " "):
            match = re.search(r"avg10=([0-9.]+)", line)
            if match:
                return float(match.group(1))
    raise ValueError(f"could not read {line_name} avg10 from {path}")


def load_local_metrics() -> dict[str, float]:
    cpu = _read_avg10(Path("/proc/pressure/cpu"), "some")
    io_some = _read_avg10(Path("/proc/pressure/io"), "some")
    io_full = _read_avg10(Path("/proc/pressure/io"), "full")
    mem_available_kib = None
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            mem_available_kib = float(line.split()[1])
            break
    if mem_available_kib is None:
        raise ValueError("MemAvailable missing from /proc/meminfo")
    load1 = os.getloadavg()[0]
    cpu_cores = os.cpu_count() or 0
    root_free_gib = shutil.disk_usage("/").free / (1024.0 ** 3)
    return {
        "load1": load1,
        "cpu_cores": cpu_cores,
        "root_free_gib": root_free_gib,
        "cpu_psi_avg10": cpu,
        "io_psi_avg10": io_some,
        "io_full_psi_avg10": io_full,
        "memory_available_gib": mem_available_kib / (1024.0 * 1024.0),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path(__file__).with_name("workers.template.json"),
    )
    parser.add_argument("--metrics-json", type=Path)
    args = parser.parse_args()

    try:
        manifest = json.loads(args.manifest.read_text())
        metrics = json.loads(args.metrics_json.read_text()) if args.metrics_json else load_local_metrics()
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Moana Kernal preflight: BLOCKED ({exc})")
        print("No work was dispatched.")
        return 2

    errors = validate_manifest(manifest, metrics)
    if errors:
        print("Moana Kernal preflight: BLOCKED")
        for error in errors:
            print(f"- {error}")
        print("No work was dispatched; this command is an admission check only.")
        return 2

    print("Moana Kernal preflight: READY")
    print("Four authenticated x24 workers passed private-network and resource admission.")
    print("This command does not dispatch work.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
