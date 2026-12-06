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
import re
import sys
from pathlib import Path
from typing import Any


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _number(value: Any) -> bool:
    """Accept only finite, nonnegative numeric telemetry and policy values."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(value) and value >= 0
    except OverflowError:
        # Very large Python integers cannot be represented as finite floats.
        return False


_RFC1918_NETWORKS = (
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
)

EXPECTED_X24_INSTANCE_TYPES = frozenset({"m8gd.24xlarge", "r8gd.24xlarge"})
EXPECTED_X24_CPU_CORES = 96


def _private_ip(value: Any) -> bool:
    """Accept only RFC1918 IPv4 addresses suitable for the configured VPC."""
    if not _nonempty(value):
        return False
    try:
        address = ipaddress.ip_address(value)
    except ValueError:
        return False
    return address.version == 4 and any(address in network for network in _RFC1918_NETWORKS)


def validate_manifest(manifest: dict[str, Any], metrics: dict[str, float]) -> list[str]:
    errors: list[str] = []
    if not isinstance(manifest, dict):
        return ["manifest must be an object"]
    if not isinstance(metrics, dict):
        return ["coordinator metrics must be an object"]
    coordinator = manifest.get("coordinator")
    network_policy = manifest.get("network_policy")
    policy = manifest.get("resource_policy")
    workers = manifest.get("workers")

    if type(manifest.get("schema_version")) is not int or manifest.get("schema_version") != 1:
        errors.append("schema_version must be integer 1")
    if not isinstance(coordinator, dict):
        errors.append("coordinator object is missing")
        coordinator = {}
    if not _nonempty(coordinator.get("vpc_id")):
        errors.append("coordinator.vpc_id is not configured")
    if not _private_ip(coordinator.get("private_ip")):
        errors.append("coordinator.private_ip must be a private address")
    if coordinator.get("compute_role") != "x48":
        errors.append("coordinator.compute_role must be x48")
    if coordinator.get("architecture") != "aarch64":
        errors.append("coordinator.architecture must be aarch64")
    if not _nonempty(coordinator.get("region")):
        errors.append("coordinator.region is not configured")
    if type(coordinator.get("max_jobs")) is not int or coordinator.get("max_jobs") != 1:
        errors.append("coordinator.max_jobs must remain integer 1")
    if type(coordinator.get("cpu_slots")) is not int or coordinator.get("cpu_slots") != 1:
        errors.append("coordinator.cpu_slots must remain integer 1")

    if not isinstance(network_policy, dict):
        errors.append("network_policy object is missing")
        network_policy = {}
    if network_policy.get("allow_public_egress") is not False:
        errors.append("network_policy.allow_public_egress must be false")
    allowed_raw = network_policy.get("allowed_path_kinds", [])
    allowed_kinds = set(allowed_raw) if isinstance(allowed_raw, list) and all(
        isinstance(item, str) for item in allowed_raw
    ) else set()
    if allowed_kinds != {"same_vpc", "vpc_peering", "transit_gateway"}:
        errors.append("network_policy must list exactly the supported private path kinds")
    if network_policy.get("require_private_route_verified") is not True:
        errors.append("private route verification must be required")
    if network_policy.get("require_same_region") is not True:
        errors.append("network_policy.require_same_region must be true")
    if network_policy.get("require_transfer_cost_attestation") is not True:
        errors.append("network_policy.require_transfer_cost_attestation must be true")
    if network_policy.get("required_architecture") != "aarch64":
        errors.append("network_policy.required_architecture must be aarch64")
    if network_policy.get("artifact_sync_mode") != "github-branch":
        errors.append("network_policy.artifact_sync_mode must be github-branch")
    if type(network_policy.get("cross_vpc_payload_bytes")) is not int or network_policy.get("cross_vpc_payload_bytes") != 0:
        errors.append("network_policy.cross_vpc_payload_bytes must be integer 0")
    if network_policy.get("allow_direct_cross_vpc_payload") is not False:
        errors.append("network_policy.allow_direct_cross_vpc_payload must be false")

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
        "worker_exact_cpu_cores": EXPECTED_X24_CPU_CORES,
    }
    for key, expected in required_policy.items():
        if type(policy.get(key)) is not int or policy.get(key) != expected:
            errors.append(f"resource_policy.{key} must equal integer {expected}")
    allowed_worker_types = policy.get("allowed_worker_instance_types")
    if (
        not isinstance(allowed_worker_types, list)
        or len(allowed_worker_types) != len(EXPECTED_X24_INSTANCE_TYPES)
        or any(not _nonempty(value) for value in allowed_worker_types)
        or set(allowed_worker_types) != EXPECTED_X24_INSTANCE_TYPES
    ):
        errors.append(
            "resource_policy.allowed_worker_instance_types must list exactly "
            "m8gd.24xlarge and r8gd.24xlarge"
        )

    ttl = policy.get("heartbeat_ttl_seconds")
    if not _number(ttl) or ttl <= 0:
        errors.append("resource_policy.heartbeat_ttl_seconds must be positive")
        ttl = 0
    cpu_limit = policy.get("cpu_psi_avg10_max")
    io_limit = policy.get("io_psi_avg10_max")
    io_full_limit = policy.get("io_full_psi_avg10_max")
    d_state_limit = policy.get("d_state_processes_max")
    reserve = policy.get("coordinator_memory_reserve_gib", 16)
    for key, value in (
        ("cpu_psi_avg10_max", cpu_limit),
        ("io_psi_avg10_max", io_limit),
        ("io_full_psi_avg10_max", io_full_limit),
        ("coordinator_memory_reserve_gib", reserve),
    ):
        if not _number(value) or value < 0:
            errors.append(f"resource_policy.{key} must be a nonnegative number")
    for key, value in (
        ("cpu_psi_avg10_max", cpu_limit),
        ("io_psi_avg10_max", io_limit),
        ("io_full_psi_avg10_max", io_full_limit),
    ):
        if _number(value) and value > 100:
            errors.append(f"resource_policy.{key} must not exceed 100 percent")
    if type(d_state_limit) is not int or d_state_limit < 0:
        errors.append("resource_policy.d_state_processes_max must be a nonnegative integer")

    for key in ("cpu_psi_avg10", "io_psi_avg10", "io_full_psi_avg10", "memory_available_gib"):
        if not _number(metrics.get(key)):
            errors.append(f"coordinator metric {key} is missing or invalid")
    for key in ("cpu_psi_avg10", "io_psi_avg10", "io_full_psi_avg10"):
        if _number(metrics.get(key)) and metrics[key] > 100:
            errors.append(f"coordinator metric {key} exceeds 100 percent")
    coordinator_d_state = metrics.get("d_state_processes")
    if type(coordinator_d_state) is not int or coordinator_d_state < 0:
        errors.append("coordinator metric d_state_processes is missing or invalid")
    elif type(d_state_limit) is int and coordinator_d_state > d_state_limit:
        errors.append("coordinator D-state process count exceeds admission threshold")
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

        if worker.get("compute_role") != "x24":
            errors.append(f"{label}: compute_role must be x24")
        if worker.get("architecture") != network_policy.get("required_architecture"):
            errors.append(f"{label}: architecture must match the required aarch64 worker architecture")
        instance_type = worker.get("instance_type")
        if not _nonempty(instance_type) or instance_type not in EXPECTED_X24_INSTANCE_TYPES:
            errors.append(f"{label}: instance_type must be m8gd.24xlarge or r8gd.24xlarge")
        if not _nonempty(worker.get("region")) or worker.get("region") != coordinator.get("region"):
            errors.append(f"{label}: region must be configured and match the coordinator region")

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
        if kind == "unverified_cross_vpc":
            errors.append(f"{label}: cross-VPC route is unverified")
        elif not isinstance(kind, str) or kind not in {"same_vpc", "vpc_peering", "transit_gateway"}:
            errors.append(f"{label}: network path must be same_vpc, vpc_peering, or transit_gateway")
        if path.get("private_route_verified") is not True:
            errors.append(f"{label}: private route has not been verified")
        if path.get("public_egress") is not False:
            errors.append(f"{label}: public egress must be false")
        if path.get("source_vpc_id") != coordinator_vpc:
            errors.append(f"{label}: route source_vpc_id must match the coordinator VPC")
        if path.get("destination_vpc_id") != worker_vpc:
            errors.append(f"{label}: route destination_vpc_id must match the worker VPC")
        if (
            path.get("region") != coordinator.get("region")
            or path.get("region") != worker.get("region")
        ):
            errors.append(f"{label}: route region must match both endpoints")
        if kind == "same_vpc" and _nonempty(worker_vpc) and _nonempty(coordinator_vpc):
            if worker_vpc != coordinator_vpc:
                errors.append(f"{label}: same_vpc worker VPC differs from coordinator VPC")
        if isinstance(kind, str) and kind in {"vpc_peering", "transit_gateway"}:
            if worker_vpc == coordinator_vpc:
                errors.append(f"{label}: cross-VPC path requires distinct endpoint VPCs")
            if not _nonempty(path.get("route_id")):
                errors.append(f"{label}: private peering/transit route_id is required")

        expected_billing_class = (
            {
                "same_vpc": "same_vpc_reviewed",
                "vpc_peering": "vpc_peering_metered",
                "transit_gateway": "transit_gateway_metered",
            }.get(kind)
            if isinstance(kind, str)
            else None
        )
        transfer = path.get("transfer_cost_attestation")
        if not isinstance(transfer, dict):
            errors.append(f"{label}: transfer_cost_attestation object is required")
        else:
            if not _nonempty(transfer.get("attestation_id")):
                errors.append(f"{label}: transfer-cost attestation_id is required")
            if expected_billing_class is not None and transfer.get("billing_class") != expected_billing_class:
                errors.append(f"{label}: transfer-cost billing_class does not match the private route kind")
            for field in ("estimated_gib", "estimated_cost_usd", "approved_budget_usd", "verified_age_seconds"):
                if not _number(transfer.get(field)):
                    errors.append(f"{label}: transfer-cost {field} is missing or invalid")
            estimated_cost = transfer.get("estimated_cost_usd")
            approved_budget = transfer.get("approved_budget_usd")
            if _number(estimated_cost) and _number(approved_budget) and estimated_cost > approved_budget:
                errors.append(f"{label}: estimated transfer cost exceeds the approved budget")
            verified_age = transfer.get("verified_age_seconds")
            if _number(verified_age) and verified_age > ttl:
                errors.append(f"{label}: transfer-cost attestation is stale")

        auth_ref = worker.get("auth_ref")
        if not _nonempty(auth_ref) or not auth_ref.startswith(("secrets://", "vault://")):
            errors.append(f"{label}: auth_ref must be a secrets:// or vault:// reference")
        elif any(marker in auth_ref for marker in ("-----BEGIN", "ghp_", "AKIA", "Bearer ")):
            errors.append(f"{label}: auth_ref appears to contain a secret; store only a reference")

        heartbeat = worker.get("heartbeat_age_seconds")
        if not _number(heartbeat) or heartbeat < 0 or heartbeat > ttl:
            errors.append(f"{label}: heartbeat is missing, invalid, or stale")

        if type(worker.get("cpu_cores")) is not int or worker["cpu_cores"] != EXPECTED_X24_CPU_CORES:
            errors.append(f"{label}: worker must expose exactly {EXPECTED_X24_CPU_CORES} integer CPU cores")
        per_job_memory = policy.get("per_job_memory_gib", 8)
        if not _number(per_job_memory):
            per_job_memory = 8
        if not _number(worker.get("free_memory_gib")) or worker["free_memory_gib"] < per_job_memory:
            errors.append(f"{label}: free memory is below the per-job memory budget")
        if (
            not _number(cpu_limit)
            or not _number(worker.get("cpu_psi_avg10"))
            or worker["cpu_psi_avg10"] > 100
            or worker["cpu_psi_avg10"] > cpu_limit
        ):
            errors.append(f"{label}: CPU PSI is missing, out of range, or exceeds admission threshold")
        if (
            not _number(io_limit)
            or not _number(worker.get("io_psi_avg10"))
            or worker["io_psi_avg10"] > 100
            or worker["io_psi_avg10"] > io_limit
        ):
            errors.append(f"{label}: I/O PSI is missing, out of range, or exceeds admission threshold")
        if (
            not _number(io_full_limit)
            or not _number(worker.get("io_full_psi_avg10"))
            or worker["io_full_psi_avg10"] > 100
            or worker["io_full_psi_avg10"] > io_full_limit
        ):
            errors.append(f"{label}: full I/O PSI is missing, out of range, or exceeds admission threshold")

        worker_d_state = worker.get("d_state_processes")
        if type(worker_d_state) is not int or worker_d_state < 0:
            errors.append(f"{label}: D-state process count is missing or invalid")
        elif type(d_state_limit) is int and worker_d_state > d_state_limit:
            errors.append(f"{label}: D-state process count exceeds admission threshold")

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


def _count_d_state_processes(proc_root: Path = Path("/proc")) -> int | None:
    """Return a complete D-state count, or None if procfs cannot be read fully."""
    try:
        entries = list(proc_root.iterdir())
    except OSError:
        return None
    count = 0
    for entry in entries:
        if not entry.name.isdigit():
            continue
        try:
            stat = (entry / "stat").read_text()
        except FileNotFoundError:
            # The process exited after the directory snapshot; it is no longer
            # part of the live D-state count.
            continue
        except OSError:
            # Permission/I/O errors make the process table incomplete.
            return None
        close = stat.rfind(")")
        if close < 0:
            return None
        fields_after_comm = stat[close + 1 :].split()
        if not fields_after_comm:
            return None
        if fields_after_comm[0] == "D":
            count += 1
    return count


def load_local_metrics() -> dict[str, float | int]:
    cpu = _read_avg10(Path("/proc/pressure/cpu"), "some")
    io_some = _read_avg10(Path("/proc/pressure/io"), "some")
    io_full = _read_avg10(Path("/proc/pressure/io"), "full")
    d_state = _count_d_state_processes(Path("/proc"))
    if d_state is None:
        raise ValueError("could not obtain a complete D-state process count from /proc")
    mem_available_kib = None
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            mem_available_kib = float(line.split()[1])
            break
    if mem_available_kib is None:
        raise ValueError("MemAvailable missing from /proc/meminfo")
    return {
        "cpu_psi_avg10": cpu,
        "io_psi_avg10": io_some,
        "io_full_psi_avg10": io_full,
        "d_state_processes": d_state,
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
