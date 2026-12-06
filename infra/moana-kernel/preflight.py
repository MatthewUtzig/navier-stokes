#!/usr/bin/env python3
"""Fail-closed Moana admission preflight for four exact m8gd.24xlarge workers.

Schema v2 is an admission-only checker. It never registers workers, claims
leases, transfers artifacts, dispatches jobs, or changes network policy.
"""
from __future__ import annotations

import argparse
import ipaddress
import json
import math
import os
import re
import sys
from pathlib import Path
from typing import Any


EXPECTED_SCHEMA_VERSION = 2
EXPECTED_WORKER_INSTANCE_TYPE = "m8gd.24xlarge"
EXPECTED_WORKER_CPU_CORES = 96
EXPECTED_TRANSFER_COST_CLASS = "same-vpc-same-az-private-ip"
ALLOWED_PATH_KINDS = ["same_vpc"]
EXPECTED_WORKER_ROLES = {
    "x24-1": "profile-pressure",
    "x24-2": "certificate-interval",
    "x24-3": "log-periodic-numerics",
    "x24-4": "independent-review",
}


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _number(value: Any) -> bool:
    """Accept finite, nonnegative numeric telemetry; bool is deliberately rejected."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(value) and value >= 0
    except OverflowError:
        return False


def _integer(value: Any, minimum: int = 0) -> bool:
    return type(value) is int and value >= minimum


def _private_ip(value: Any) -> bool:
    if not _nonempty(value):
        return False
    try:
        address = ipaddress.ip_address(value)
    except ValueError:
        return False
    return (
        address.is_private
        and not address.is_loopback
        and not address.is_link_local
        and not address.is_multicast
        and not address.is_reserved
        and not address.is_unspecified
    )


def _secret_reference(value: Any) -> bool:
    if not _nonempty(value) or not value.startswith(("secrets://", "vault://")):
        return False
    return not any(marker in value for marker in ("-----BEGIN", "ghp_", "AKIA", "Bearer "))


def _require_true(obj: dict[str, Any], key: str, label: str, errors: list[str]) -> None:
    if obj.get(key) is not True:
        errors.append(f"{label}.{key} must be true")


def _require_zero(obj: dict[str, Any], key: str, label: str, errors: list[str]) -> None:
    if type(obj.get(key)) is not int or obj.get(key) != 0:
        errors.append(f"{label}.{key} must be integer 0 before admission")


def _require_nonempty(obj: dict[str, Any], key: str, label: str, errors: list[str]) -> None:
    if not _nonempty(obj.get(key)):
        errors.append(f"{label}.{key} is not configured")


def _check_pressure(metrics: dict[str, Any], policy: dict[str, Any], label: str,
                    errors: list[str]) -> None:
    thresholds = (
        ("cpu_psi_avg10", "cpu_psi_avg10_max", "CPU PSI"),
        ("io_psi_avg10", "io_psi_avg10_max", "I/O PSI"),
        ("io_full_psi_avg10", "io_full_psi_avg10_max", "full I/O PSI"),
        ("load_per_cpu", "load_per_cpu_max", "load per CPU"),
    )
    for metric_key, policy_key, description in thresholds:
        value = metrics.get(metric_key)
        limit = policy.get(policy_key)
        if not _number(value):
            errors.append(f"{label}.{metric_key} is missing or invalid")
        elif not _number(limit) or value > limit:
            errors.append(f"{label} {description} exceeds admission threshold")

    d_state = metrics.get("d_state_count")
    d_state_max = policy.get("d_state_count_max")
    if not _integer(d_state) or not _integer(d_state_max) or d_state > d_state_max:
        errors.append(f"{label}.d_state_count is invalid or exceeds admission threshold")


def _check_scratch(metrics: dict[str, Any], policy: dict[str, Any], label: str,
                   errors: list[str]) -> None:
    _require_true(metrics, "scratch_mount_verified", label, errors)
    free_gib = metrics.get("scratch_free_gib")
    minimum = policy.get("scratch_free_gib_min")
    if not _number(free_gib) or not _number(minimum) or free_gib < minimum:
        errors.append(f"{label}.scratch_free_gib is below the required reserve")
    free_inodes = metrics.get("scratch_free_inodes")
    if not _integer(free_inodes, 1):
        errors.append(f"{label}.scratch_free_inodes must be a positive integer")


def validate_manifest(manifest: dict[str, Any], metrics: dict[str, Any]) -> list[str]:
    """Return all admission errors. This function has no dispatch side effects."""
    if not isinstance(manifest, dict):
        return ["manifest must be an object"]
    if not isinstance(metrics, dict):
        return ["coordinator metrics must be an object"]

    errors: list[str] = []
    if type(manifest.get("schema_version")) is not int or manifest.get("schema_version") != EXPECTED_SCHEMA_VERSION:
        errors.append(f"schema_version must be integer {EXPECTED_SCHEMA_VERSION}")

    authorization = manifest.get("authorization")
    if not isinstance(authorization, dict):
        errors.append("authorization object is missing")
        authorization = {}
    _require_true(authorization, "dispatch_authorized", "authorization", errors)
    _require_true(authorization, "worker_claim_authorized", "authorization", errors)
    _require_true(authorization, "policy_signature_verified", "authorization", errors)
    receipt = authorization.get("policy_receipt_ref")
    if not _nonempty(receipt) or not receipt.startswith("moana-policy://"):
        errors.append("authorization.policy_receipt_ref must reference a Moana policy receipt")

    coordinator = manifest.get("coordinator")
    if not isinstance(coordinator, dict):
        errors.append("coordinator object is missing")
        coordinator = {}
    _require_true(coordinator, "identity_registered", "coordinator", errors)
    _require_true(coordinator, "authenticated", "coordinator", errors)
    for key in ("vpc_id", "az_id", "private_ip", "route_table_id", "scratch_path"):
        _require_nonempty(coordinator, key, "coordinator", errors)
    if not _private_ip(coordinator.get("private_ip")):
        errors.append("coordinator.private_ip must be a non-loopback private address")
    if not _integer(coordinator.get("cpu_cores"), 192):
        errors.append("coordinator.cpu_cores must be an integer of at least 192")
    if type(coordinator.get("max_jobs")) is not int or coordinator.get("max_jobs") != 1:
        errors.append("coordinator.max_jobs must remain integer 1")
    if type(coordinator.get("cpu_slots")) is not int or coordinator.get("cpu_slots") != 1:
        errors.append("coordinator.cpu_slots must remain integer 1")
    _require_zero(coordinator, "active_jobs", "coordinator", errors)
    _require_zero(coordinator, "queued_jobs", "coordinator", errors)

    network_policy = manifest.get("network_policy")
    if not isinstance(network_policy, dict):
        errors.append("network_policy object is missing")
        network_policy = {}
    if network_policy.get("allow_public_egress") is not False:
        errors.append("network_policy.allow_public_egress must be false")
    if network_policy.get("allowed_path_kinds") != ALLOWED_PATH_KINDS:
        errors.append("network_policy.allowed_path_kinds must be exactly ['same_vpc']")
    for key in ("require_same_vpc", "require_same_az", "require_route_target_local"):
        _require_true(network_policy, key, "network_policy", errors)
    if network_policy.get("transfer_cost_class") != EXPECTED_TRANSFER_COST_CLASS:
        errors.append("network_policy.transfer_cost_class must be same-vpc-same-az-private-ip")

    policy = manifest.get("resource_policy")
    if not isinstance(policy, dict):
        errors.append("resource_policy object is missing")
        policy = {}

    required_integer_policy = {
        "min_ready_workers": 4,
        "max_parallel_workers": 1,
        "per_job_cpu_slots": 1,
        "per_job_io_slots": 1,
        "per_job_memory_gib": 8,
        "coordinator_max_jobs": 1,
        "coordinator_cpu_slots": 1,
        "coordinator_min_cpu_cores": 192,
        "worker_cpu_cores": EXPECTED_WORKER_CPU_CORES,
        "heartbeat_ttl_seconds": 60,
        "telemetry_ttl_seconds": 60,
        "telemetry_samples_required": 3,
        "d_state_count_max": 2,
        "scratch_free_gib_min": 32,
    }
    for key, expected in required_integer_policy.items():
        if type(policy.get(key)) is not int or policy.get(key) != expected:
            errors.append(f"resource_policy.{key} must equal integer {expected}")
    if policy.get("worker_instance_type") != EXPECTED_WORKER_INSTANCE_TYPE:
        errors.append(f"resource_policy.worker_instance_type must be {EXPECTED_WORKER_INSTANCE_TYPE}")

    required_numeric_policy = {
        "cpu_psi_avg10_max": 10.0,
        "io_psi_avg10_max": 10.0,
        "io_full_psi_avg10_max": 5.0,
        "load_per_cpu_max": 0.75,
        "coordinator_memory_reserve_gib": 16.0,
    }
    for key, expected in required_numeric_policy.items():
        value = policy.get(key)
        if not _number(value) or float(value) != expected:
            errors.append(f"resource_policy.{key} must equal {expected}")

    # The coordinator's local snapshot is checked independently of worker telemetry.
    for key in (
        "cpu_psi_avg10", "io_psi_avg10", "io_full_psi_avg10",
        "memory_available_gib", "load_per_cpu", "d_state_count",
        "scratch_free_gib", "scratch_free_inodes",
    ):
        if not _number(metrics.get(key)):
            errors.append(f"coordinator metric {key} is missing or invalid")
    if type(metrics.get("logical_cpus")) is not int or metrics.get("logical_cpus") != coordinator.get("cpu_cores"):
        errors.append("coordinator logical_cpus must match the authenticated cpu_cores")
    _check_pressure(metrics, policy, "coordinator", errors)
    _check_scratch(metrics, policy, "coordinator", errors)

    memory = metrics.get("memory_available_gib")
    per_job_memory = policy.get("per_job_memory_gib")
    max_jobs = policy.get("coordinator_max_jobs")
    reserve = policy.get("coordinator_memory_reserve_gib")
    if all(_number(v) for v in (memory, per_job_memory, max_jobs, reserve)):
        required_memory = float(per_job_memory) * float(max_jobs) + float(reserve)
        if memory < required_memory:
            errors.append("coordinator available memory is below reserve plus active-job budget")

    workers = manifest.get("workers")
    if not isinstance(workers, list) or len(workers) != 4:
        errors.append("workers must contain exactly four m8gd.24xlarge entries")
        workers = workers if isinstance(workers, list) else []

    names: set[str] = set()
    worker_ids: set[str] = set()
    instance_ids: set[str] = set()
    private_ips: set[str] = set()
    ready_count = 0
    coordinator_vpc = coordinator.get("vpc_id")
    coordinator_az = coordinator.get("az_id")
    heartbeat_ttl = policy.get("heartbeat_ttl_seconds")
    telemetry_ttl = policy.get("telemetry_ttl_seconds")
    sample_minimum = policy.get("telemetry_samples_required")
    per_job_memory = policy.get("per_job_memory_gib")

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
        expected_role = EXPECTED_WORKER_ROLES.get(name) if _nonempty(name) else None
        if expected_role is None or worker.get("role") != expected_role:
            errors.append(f"{label}: role must match the canonical four-worker assignment")

        for key, seen, description in (
            ("worker_id", worker_ids, "worker_id"),
            ("instance_id", instance_ids, "instance_id"),
        ):
            value = worker.get(key)
            if not _nonempty(value) or value in seen:
                errors.append(f"{label}: {description} must be registered, nonempty, and unique")
            else:
                seen.add(value)

        if worker.get("instance_type") != EXPECTED_WORKER_INSTANCE_TYPE:
            errors.append(f"{label}: instance_type must be exactly {EXPECTED_WORKER_INSTANCE_TYPE}")
        if type(worker.get("cpu_cores")) is not int or worker.get("cpu_cores") != EXPECTED_WORKER_CPU_CORES:
            errors.append(f"{label}: cpu_cores must be exactly {EXPECTED_WORKER_CPU_CORES}")
        if worker.get("status") != "ready":
            errors.append(f"{label}: status must be ready")
        _require_true(worker, "identity_registered", label, errors)
        _require_true(worker, "authenticated", label, errors)

        if not _private_ip(worker.get("private_ip")):
            errors.append(f"{label}: private_ip must be a non-loopback private address")
        elif worker.get("private_ip") in private_ips:
            errors.append(f"{label}: private_ip must be unique")
        else:
            private_ips.add(worker.get("private_ip"))

        worker_vpc = worker.get("vpc_id")
        worker_az = worker.get("az_id")
        if not _nonempty(worker_vpc) or worker_vpc != coordinator_vpc:
            errors.append(f"{label}: worker must be in the coordinator's exact VPC")
        if not _nonempty(worker_az) or worker_az != coordinator_az:
            errors.append(f"{label}: worker must be in the coordinator's exact AZ ID")

        path = worker.get("network_path")
        if not isinstance(path, dict):
            errors.append(f"{label}: network_path object is missing")
            path = {}
        if path.get("kind") != "same_vpc":
            errors.append(f"{label}: only same_vpc paths are authorized")
        _require_true(path, "private_route_verified", label + ".network_path", errors)
        _require_true(path, "route_target_verified", label + ".network_path", errors)
        _require_true(path, "same_az_verified", label + ".network_path", errors)
        if path.get("route_target_type") != "local":
            errors.append(f"{label}: route target must be the VPC local route")
        _require_nonempty(path, "route_table_id", label + ".network_path", errors)
        if path.get("public_egress") is not False:
            errors.append(f"{label}: public egress must be false")
        if path.get("transfer_cost_class") != EXPECTED_TRANSFER_COST_CLASS:
            errors.append(f"{label}: transfer cost class is not verified same-VPC/same-AZ")

        if not _secret_reference(worker.get("auth_ref")):
            errors.append(f"{label}: auth_ref must be a secrets:// or vault:// reference")
        heartbeat = worker.get("heartbeat_age_seconds")
        if not _number(heartbeat) or not _number(heartbeat_ttl) or heartbeat > heartbeat_ttl:
            errors.append(f"{label}: heartbeat is missing, invalid, or stale")
        _require_true(worker, "heartbeat_signature_verified", label, errors)

        sample_count = worker.get("telemetry_sample_count")
        telemetry_age = worker.get("telemetry_age_seconds")
        if not _integer(sample_count) or not _integer(sample_minimum) or sample_count < sample_minimum:
            errors.append(f"{label}: at least {sample_minimum} fresh telemetry samples are required")
        if not _number(telemetry_age) or not _number(telemetry_ttl) or telemetry_age > telemetry_ttl:
            errors.append(f"{label}: telemetry snapshot is stale or invalid")
        _require_true(worker, "telemetry_signature_verified", label, errors)

        if not _number(worker.get("free_memory_gib")) or not _number(per_job_memory) or worker["free_memory_gib"] < per_job_memory:
            errors.append(f"{label}: free memory is below the per-job memory budget")
        _check_pressure(worker, policy, label, errors)
        _check_scratch(worker, policy, label, errors)
        _require_zero(worker, "active_jobs", label, errors)
        _require_zero(worker, "queued_jobs", label, errors)

        if len(errors) == before:
            ready_count += 1

    min_ready = policy.get("min_ready_workers")
    max_parallel = policy.get("max_parallel_workers")
    if _integer(min_ready) and ready_count < min_ready:
        errors.append(f"only {ready_count} workers are ready; {min_ready} are required")
    if _integer(max_parallel) and max_parallel > ready_count:
        errors.append("max_parallel_workers exceeds the ready-worker count")

    return errors


def _read_avg10(path: Path, line_name: str) -> float:
    for line in path.read_text().splitlines():
        if line.startswith(line_name + " "):
            match = re.search(r"avg10=([0-9.]+)", line)
            if match:
                return float(match.group(1))
    raise ValueError(f"could not read {line_name} avg10 from {path}")


def _count_d_state_processes(proc_root: Path = Path("/proc")) -> int:
    count = 0
    for stat_path in proc_root.glob("[0-9]*/stat"):
        try:
            tail = stat_path.read_text().rsplit(")", 1)[1].strip().split()
            if tail and tail[0] == "D":
                count += 1
        except (OSError, IndexError):
            continue
    return count


def load_local_metrics(scratch_path: Path = Path("/mnt/voltmp")) -> dict[str, Any]:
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

    logical_cpus = os.cpu_count() or 0
    if logical_cpus <= 0:
        raise ValueError("could not determine logical CPU count")
    load_per_cpu = os.getloadavg()[0] / logical_cpus

    scratch_mount_verified = os.path.ismount(str(scratch_path))
    scratch_free_gib = 0.0
    scratch_free_inodes = 0
    if scratch_path.exists():
        stat = os.statvfs(scratch_path)
        scratch_free_gib = stat.f_bavail * stat.f_frsize / (1024.0 ** 3)
        scratch_free_inodes = stat.f_favail

    return {
        "cpu_psi_avg10": cpu,
        "io_psi_avg10": io_some,
        "io_full_psi_avg10": io_full,
        "memory_available_gib": mem_available_kib / (1024.0 * 1024.0),
        "logical_cpus": logical_cpus,
        "load_per_cpu": load_per_cpu,
        "d_state_count": _count_d_state_processes(),
        "scratch_mount_verified": scratch_mount_verified,
        "scratch_free_gib": scratch_free_gib,
        "scratch_free_inodes": scratch_free_inodes,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path(__file__).with_name("workers.template.json"),
    )
    parser.add_argument("--metrics-json", type=Path)
    parser.add_argument("--scratch-path", type=Path)
    args = parser.parse_args()

    try:
        manifest = json.loads(args.manifest.read_text())
        if args.metrics_json:
            metrics = json.loads(args.metrics_json.read_text())
        else:
            configured_scratch = manifest.get("coordinator", {}).get("scratch_path")
            scratch_path = args.scratch_path or (
                Path(configured_scratch) if _nonempty(configured_scratch) else Path("/mnt/voltmp")
            )
            metrics = load_local_metrics(scratch_path)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Moana Kernel preflight: BLOCKED ({exc})")
        print("No worker claim, artifact transfer, or job dispatch was attempted.")
        return 2

    errors = validate_manifest(manifest, metrics)
    if errors:
        print("Moana Kernel preflight: BLOCKED")
        for error in errors:
            print(f"- {error}")
        print("Admission only: no worker claim, artifact transfer, or job dispatch was attempted.")
        return 2

    print("Moana Kernel preflight: READY (admission check only)")
    print("Four authenticated m8gd.24xlarge workers passed same-VPC, same-AZ, local-route checks.")
    print("No worker claim, artifact transfer, or job dispatch was performed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
