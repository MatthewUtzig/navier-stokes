#!/usr/bin/env python3
"""Read-only advisory resource governor for the Moana X48/X24 research pool.

This tool samples local host pressure and evaluates worker snapshots. It never
starts, stops, or dispatches a process; signed Moana leases remain mandatory.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import shutil
import socket
import sys
import time
from pathlib import Path
from typing import Any

from preflight import _count_d_state_processes, _read_avg10, validate_manifest


def _finite_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _read_cpu_totals(path: Path) -> tuple[int, int]:
    """Return aggregate /proc/stat total and idle ticks (guest ticks excluded)."""
    fields = path.read_text().splitlines()[0].split()
    if not fields or fields[0] != "cpu" or len(fields) < 8:
        raise ValueError(f"invalid aggregate CPU line in {path}")
    values = [int(value) for value in fields[1:9]]
    total = sum(values)
    idle = values[3] + values[4]
    if total < 0 or idle < 0 or idle > total:
        raise ValueError(f"invalid aggregate CPU counters in {path}")
    return total, idle


def cpu_utilization_from_totals(before: tuple[int, int], after: tuple[int, int]) -> float:
    total_delta = after[0] - before[0]
    idle_delta = after[1] - before[1]
    if total_delta <= 0 or idle_delta < 0 or idle_delta > total_delta:
        raise ValueError("CPU counters did not advance monotonically")
    return 100.0 * (total_delta - idle_delta) / total_delta


def _memory_available_gib(path: Path) -> float:
    for line in path.read_text().splitlines():
        if line.startswith("MemAvailable:"):
            fields = line.split()
            if len(fields) < 2:
                break
            value = float(fields[1]) / (1024.0 * 1024.0)
            if math.isfinite(value) and value >= 0:
                return value
            break
    raise ValueError(f"MemAvailable missing or invalid in {path}")


def _mount_type_for(path: Path, mounts_path: Path) -> str:
    """Return the exact mount type for path from procfs; fail closed if absent."""
    target = str(path.resolve(strict=True))
    mount_type = None
    for line in mounts_path.read_text().splitlines():
        fields = line.split()
        if len(fields) >= 3 and fields[1].replace("\\040", " ") == target:
            mount_type = fields[2]
    if mount_type is None:
        raise ValueError(f"mount entry for {target} is missing from {mounts_path}")
    return mount_type


def collect_local_snapshot(
    scratch_path: Path,
    data_path: Path,
    sample_interval_s: float = 1.0,
    proc_root: Path = Path("/proc"),
    sleep=time.sleep,
) -> dict[str, Any]:
    """Collect a bounded, read-only local snapshot; no network calls or file writes."""
    if not _finite_number(sample_interval_s) or not 0.2 <= sample_interval_s <= 5.0:
        raise ValueError("sample interval must be finite and between 0.2 and 5 seconds")
    scratch_path = scratch_path.resolve(strict=True)
    data_path = data_path.resolve(strict=True)
    if not scratch_path.is_dir() or not data_path.is_dir():
        raise ValueError("scratch and data paths must be existing directories")
    cpu_cores = os.cpu_count()
    if type(cpu_cores) is not int or cpu_cores < 1:
        raise ValueError("could not determine a positive CPU count")

    before = _read_cpu_totals(proc_root / "stat")
    sleep(sample_interval_s)
    after = _read_cpu_totals(proc_root / "stat")
    cpu_utilization_pct = cpu_utilization_from_totals(before, after)
    load1 = float((proc_root / "loadavg").read_text().split()[0])
    if not math.isfinite(load1) or load1 < 0:
        raise ValueError("load average is invalid")
    memory_available_gib = _memory_available_gib(proc_root / "meminfo")
    d_state_processes = _count_d_state_processes(proc_root)
    if d_state_processes is None:
        raise ValueError("could not obtain a complete D-state process count")
    scratch_usage = shutil.disk_usage(scratch_path)
    data_usage = shutil.disk_usage(data_path)
    home_usage = shutil.disk_usage(Path.home())
    tmp_usage = shutil.disk_usage(Path("/tmp"))
    root_path = Path("/")
    shm_path = Path("/dev/shm")
    shm_mount_type = _mount_type_for(shm_path, proc_root / "mounts")
    if shm_mount_type != "tmpfs":
        raise ValueError(f"/dev/shm must be a tmpfs mount, found {shm_mount_type!r}")
    root_usage = shutil.disk_usage(root_path)
    shm_usage = shutil.disk_usage(shm_path)
    for label, usage in (("root", root_usage), ("shared memory", shm_usage)):
        if usage.total <= 0 or usage.free < 0 or usage.free > usage.total:
            raise ValueError(f"{label} filesystem usage is invalid")
    root_device = os.stat(root_path).st_dev
    scratch_device = os.stat(scratch_path).st_dev
    data_device = os.stat(data_path).st_dev
    shm_device = os.stat(shm_path).st_dev

    return {
        "captured_at_epoch": time.time(),
        "hostname": socket.gethostname(),
        "cpu_cores": cpu_cores,
        "cpu_utilization_pct": round(cpu_utilization_pct, 3),
        "load1": round(load1, 3),
        "load1_per_core": round(load1 / cpu_cores, 5),
        "cpu_psi_avg10": _read_avg10(proc_root / "pressure/cpu", "some"),
        "io_psi_avg10": _read_avg10(proc_root / "pressure/io", "some"),
        "io_full_psi_avg10": _read_avg10(proc_root / "pressure/io", "full"),
        "memory_available_gib": round(memory_available_gib, 3),
        "root_free_bytes": root_usage.free,
        "root_total_bytes": root_usage.total,
        "root_free_gib": round(root_usage.free / (1024 ** 3), 3),
        "root_total_gib": round(root_usage.total / (1024 ** 3), 3),
        "scratch_free_gib": round(scratch_usage.free / (1024 ** 3), 3),
        "scratch_total_gib": round(scratch_usage.total / (1024 ** 3), 3),
        "data_free_gib": round(data_usage.free / (1024 ** 3), 3),
        "home_free_gib": round(home_usage.free / (1024 ** 3), 3),
        "tmp_free_gib": round(tmp_usage.free / (1024 ** 3), 3),
        "shm_free_bytes": shm_usage.free,
        "shm_total_bytes": shm_usage.total,
        "shm_free_gib": round(shm_usage.free / (1024 ** 3), 3),
        "shm_total_gib": round(shm_usage.total / (1024 ** 3), 3),
        "shm_free_pct": round(100.0 * shm_usage.free / shm_usage.total, 3),
        "shm_mount_type": shm_mount_type,
        "shm_is_tmpfs": shm_mount_type == "tmpfs",
        "scratch_is_separate_device": scratch_device != data_device and scratch_device != root_device,
        "shm_is_separate_device": shm_device != root_device,
        "d_state_processes": d_state_processes,
    }


def _policy_number(policy: dict[str, Any], key: str, default: float) -> float:
    value = policy.get(key, default)
    if not _finite_number(value) or value < 0:
        raise ValueError(f"resource policy {key} must be a finite nonnegative number")
    return float(value)


def _policy_integer(policy: dict[str, Any], key: str, default: int) -> int:
    value = policy.get(key, default)
    if type(value) is not int or value < 0:
        raise ValueError(f"resource policy {key} must be a nonnegative integer")
    return value


def assess_snapshot(
    snapshot: dict[str, Any],
    policy: dict[str, Any],
    label: str = "worker",
    expected_cores: int | None = None,
) -> dict[str, Any]:
    """Fail-closed resource assessment for one coordinator or worker snapshot."""
    reasons: list[str] = []
    warnings: list[str] = []
    if not isinstance(snapshot, dict):
        return {"eligible": False, "reasons": [f"{label}: snapshot is not an object"], "warnings": []}

    def metric(name: str) -> float | None:
        value = snapshot.get(name)
        if not _finite_number(value) or value < 0:
            reasons.append(f"{label}: missing or invalid {name}")
            return None
        return float(value)

    def integer_metric(name: str) -> int | None:
        value = snapshot.get(name)
        if type(value) is not int or value < 0:
            reasons.append(f"{label}: missing or invalid {name}")
            return None
        return value

    cpu_cores = snapshot.get("cpu_cores")
    if type(cpu_cores) is not int or cpu_cores < 1:
        reasons.append(f"{label}: cpu_cores must be a positive integer")
        cpu_cores = 0
    elif expected_cores is not None and cpu_cores != expected_cores:
        reasons.append(f"{label}: snapshot CPU count {cpu_cores} does not match manifest {expected_cores}")

    cpu_util = metric("cpu_utilization_pct")
    load_per_core = metric("load1_per_core")
    memory_gib = metric("memory_available_gib")
    root_free_bytes = integer_metric("root_free_bytes")
    root_total_bytes = integer_metric("root_total_bytes")
    scratch_gib = metric("scratch_free_gib")
    data_gib = metric("data_free_gib")
    home_gib = metric("home_free_gib")
    tmp_gib = metric("tmp_free_gib")
    shm_free_bytes = integer_metric("shm_free_bytes")
    shm_total_bytes = integer_metric("shm_total_bytes")
    shm_free_pct = metric("shm_free_pct")
    cpu_psi = metric("cpu_psi_avg10")
    io_psi = metric("io_psi_avg10")
    io_full_psi = metric("io_full_psi_avg10")

    max_cpu_util = _policy_number(policy, "max_cpu_utilization_pct", 70.0)
    max_load_per_core = _policy_number(policy, "max_load1_per_core", 0.75)
    min_memory = _policy_number(policy, "min_free_memory_gib", 32.0)
    per_job_memory = _policy_number(policy, "per_job_memory_gib", 8.0)
    min_root = _policy_number(policy, "min_free_root_gib", 64.0)
    min_shm_pct = _policy_number(policy, "min_free_shm_pct", 10.0)
    if min_root <= 0:
        raise ValueError("resource policy min_free_root_gib must be positive")
    if not 0 < min_shm_pct <= 100:
        raise ValueError("resource policy min_free_shm_pct must be in (0, 100]")
    min_scratch = _policy_number(policy, "min_free_scratch_gib", 100.0)
    per_job_scratch = _policy_number(policy, "per_job_scratch_gib", 8.0)
    min_data = _policy_number(policy, "min_free_data_gib", 1.0)
    min_home = _policy_number(policy, "min_free_home_gib", 10.0)
    min_tmp = _policy_number(policy, "min_free_tmp_gib", 10.0)
    if min_home <= 0:
        raise ValueError("resource policy min_free_home_gib must be positive")
    if min_tmp <= 0:
        raise ValueError("resource policy min_free_tmp_gib must be positive")
    reserve_cores = _policy_integer(policy, "cpu_reserve_cores", 8)
    per_job_cpu_slots = _policy_integer(policy, "per_job_cpu_slots", 2)

    if cpu_util is not None:
        if cpu_util > 100.0:
            reasons.append(f"{label}: CPU utilization exceeds 100%")
        elif cpu_util > max_cpu_util:
            reasons.append(f"{label}: CPU utilization {cpu_util:.1f}% exceeds {max_cpu_util:.1f}% cap")
    if load_per_core is not None and load_per_core > max_load_per_core:
        reasons.append(f"{label}: load/core {load_per_core:.3f} exceeds {max_load_per_core:.3f}")
    if memory_gib is not None and memory_gib < min_memory + per_job_memory:
        reasons.append(f"{label}: available memory {memory_gib:.1f} GiB is below reserve plus job budget")
    root_floor_bytes = min_root * (1024 ** 3)
    if root_total_bytes is not None and root_free_bytes is not None:
        if root_total_bytes < root_floor_bytes:
            reasons.append(f"{label}: root capacity {root_total_bytes / (1024 ** 3):.1f} GiB is below the {min_root:.1f} GiB admission floor")
        elif root_free_bytes > root_total_bytes:
            reasons.append(f"{label}: root free space exceeds reported capacity")
        elif root_free_bytes < root_floor_bytes:
            reasons.append(f"{label}: root free space {root_free_bytes / (1024 ** 3):.1f} GiB is below the {min_root:.1f} GiB reserve")
    if shm_free_bytes is not None and shm_total_bytes is not None:
        if shm_total_bytes <= 0:
            reasons.append(f"{label}: shared-memory capacity must be positive")
        elif shm_free_bytes > shm_total_bytes:
            reasons.append(f"{label}: shared-memory free space exceeds reported capacity")
        else:
            measured_shm_pct = 100.0 * shm_free_bytes / shm_total_bytes
            if shm_free_pct is not None and abs(shm_free_pct - measured_shm_pct) > 0.001:
                reasons.append(f"{label}: shared-memory percentage is inconsistent with exact byte-capacity fields")
            if measured_shm_pct < min_shm_pct:
                reasons.append(f"{label}: shared-memory free {measured_shm_pct:.2f}% is below the {min_shm_pct:.2f}% reserve")
    if shm_free_pct is not None and shm_free_pct > 100.0:
        reasons.append(f"{label}: shared-memory free percentage exceeds 100%")
    require_separate_shm_device = policy.get("require_separate_shm_device", True)
    if type(require_separate_shm_device) is not bool:
        raise ValueError("resource policy require_separate_shm_device must be boolean")
    if require_separate_shm_device and snapshot.get("shm_is_separate_device") is not True:
        reasons.append(f"{label}: shared memory must be on a device separate from root")
    require_shm_tmpfs = policy.get("require_shm_tmpfs", True)
    if type(require_shm_tmpfs) is not bool:
        raise ValueError("resource policy require_shm_tmpfs must be boolean")
    if require_shm_tmpfs and (
        snapshot.get("shm_is_tmpfs") is not True or snapshot.get("shm_mount_type") != "tmpfs"
    ):
        reasons.append(f"{label}: shared-memory path must be verified as tmpfs")
    if scratch_gib is not None and scratch_gib < min_scratch + per_job_scratch:
        reasons.append(f"{label}: scratch {scratch_gib:.1f} GiB is below reserve plus job budget")
    if data_gib is not None and data_gib < min_data:
        reasons.append(f"{label}: data-volume free space {data_gib:.1f} GiB is below minimum")
    if home_gib is not None and home_gib < min_home:
        reasons.append(f"{label}: home free space {home_gib:.1f} GiB is below the {min_home:.1f} GiB reserve")
    if tmp_gib is not None and tmp_gib < min_tmp:
        reasons.append(f"{label}: temporary-filesystem free space {tmp_gib:.1f} GiB is below the {min_tmp:.1f} GiB reserve")

    if policy.get("require_separate_scratch_device", True) and snapshot.get("scratch_is_separate_device") is not True:
        reasons.append(f"{label}: scratch must be on a device separate from root and data volumes")

    for name, limit_key, default in (
        ("cpu_psi_avg10", "cpu_psi_avg10_max", 20.0),
        ("io_psi_avg10", "io_psi_avg10_max", 10.0),
        ("io_full_psi_avg10", "io_full_psi_avg10_max", 5.0),
    ):
        value = {"cpu_psi_avg10": cpu_psi, "io_psi_avg10": io_psi, "io_full_psi_avg10": io_full_psi}[name]
        limit = _policy_number(policy, limit_key, default)
        if value is not None and value > limit:
            reasons.append(f"{label}: {name} {value:.2f} exceeds {limit:.2f}")

    d_state = snapshot.get("d_state_processes")
    max_d_state = _policy_integer(policy, "d_state_processes_max", 2)
    if type(d_state) is not int or d_state < 0:
        reasons.append(f"{label}: d_state_processes must be a nonnegative integer")
    elif d_state > max_d_state:
        reasons.append(f"{label}: D-state process count {d_state} exceeds {max_d_state}")

    if data_gib is not None and data_gib < _policy_number(policy, "warn_data_free_gib_below", 10.0):
        warnings.append(f"{label}: data volume is low; keep logs and all scratch output on the dedicated scratch device")

    available_cpu_slots = 0
    if cpu_cores > 0 and cpu_util is not None:
        max_busy_cores = math.floor(cpu_cores * max_cpu_util / 100.0)
        current_busy_cores = math.ceil(cpu_cores * min(cpu_util, 100.0) / 100.0)
        available_cpu_slots = max(0, max_busy_cores - current_busy_cores - reserve_cores)
        if available_cpu_slots < per_job_cpu_slots:
            reasons.append(f"{label}: CPU budget leaves {available_cpu_slots} slots; one job requires {per_job_cpu_slots}")

    eligible = not reasons
    return {
        "eligible": eligible,
        "reasons": reasons,
        "warnings": warnings,
        "available_cpu_slots": available_cpu_slots,
        "recommended_job_cpu_slots": per_job_cpu_slots if eligible else 0,
        "recommended_job_memory_gib": per_job_memory if eligible else 0,
        "recommended_job_scratch_gib": per_job_scratch if eligible else 0,
    }


def _snapshot_age(snapshot: dict[str, Any], now_epoch: float, label: str) -> tuple[float | None, str | None]:
    captured = snapshot.get("captured_at_epoch")
    if not _finite_number(captured):
        return None, f"{label}: captured_at_epoch is missing or invalid"
    age = now_epoch - float(captured)
    if age < -5.0:
        return age, f"{label}: snapshot timestamp is in the future"
    return max(0.0, age), None


def build_advice(
    manifest: dict[str, Any],
    coordinator_snapshot: dict[str, Any],
    worker_snapshots: dict[str, dict[str, Any]],
    now_epoch: float | None = None,
) -> dict[str, Any]:
    """Combine resource snapshots with the existing identity/network preflight."""
    if not isinstance(manifest, dict) or not isinstance(coordinator_snapshot, dict):
        raise ValueError("manifest and coordinator snapshot must be JSON objects")
    if not isinstance(worker_snapshots, dict):
        raise ValueError("worker snapshots must be an object keyed by worker name")
    now = time.time() if now_epoch is None else now_epoch
    if not _finite_number(now) or now < 0:
        raise ValueError("now_epoch must be a finite nonnegative timestamp")
    enriched = json.loads(json.dumps(manifest))
    policy = enriched.get("resource_policy", {})
    if not isinstance(policy, dict):
        raise ValueError("manifest resource_policy must be an object")
    heartbeat_ttl = _policy_number(policy, "heartbeat_ttl_seconds", 60.0)
    min_root = _policy_number(policy, "min_free_root_gib", 64.0)
    min_shm_pct = _policy_number(policy, "min_free_shm_pct", 10.0)
    if min_root <= 0:
        raise ValueError("resource policy min_free_root_gib must be positive")
    if not 0 < min_shm_pct <= 100:
        raise ValueError("resource policy min_free_shm_pct must be in (0, 100]")
    require_separate_shm_device = policy.get("require_separate_shm_device", True)
    if type(require_separate_shm_device) is not bool:
        raise ValueError("resource policy require_separate_shm_device must be boolean")
    require_shm_tmpfs = policy.get("require_shm_tmpfs", True)
    if type(require_shm_tmpfs) is not bool:
        raise ValueError("resource policy require_shm_tmpfs must be boolean")
    snapshot_errors: list[str] = []

    coordinator_assessment = assess_snapshot(
        coordinator_snapshot,
        policy,
        label="coordinator",
        expected_cores=enriched.get("coordinator", {}).get("cpu_cores"),
    )
    coordinator_age, coordinator_age_error = _snapshot_age(coordinator_snapshot, now, "coordinator")
    if coordinator_age_error:
        coordinator_assessment["reasons"].append(coordinator_age_error)
        coordinator_assessment["eligible"] = False
        snapshot_errors.append(coordinator_age_error)
    elif coordinator_age is not None and coordinator_age > heartbeat_ttl:
        message = f"coordinator: snapshot age {coordinator_age:.1f}s exceeds {heartbeat_ttl:.1f}s TTL"
        coordinator_assessment["reasons"].append(message)
        coordinator_assessment["eligible"] = False
        snapshot_errors.append(message)

    worker_assessments: dict[str, dict[str, Any]] = {}
    for worker in enriched.get("workers", []):
        name = worker.get("name", "<unnamed>")
        snapshot = worker_snapshots.get(name)
        if not isinstance(snapshot, dict):
            message = f"{name}: missing worker snapshot"
            worker_assessments[name] = {"eligible": False, "reasons": [message], "warnings": []}
            snapshot_errors.append(message)
            continue

        age, age_error = _snapshot_age(snapshot, now, name)
        if age_error:
            snapshot_errors.append(age_error)
        elif age is not None and age > heartbeat_ttl:
            snapshot_errors.append(f"{name}: snapshot age {age:.1f}s exceeds {heartbeat_ttl:.1f}s TTL")

        worker.update({
            "free_memory_gib": snapshot.get("memory_available_gib"),
            "root_free_bytes": snapshot.get("root_free_bytes"),
            "root_total_bytes": snapshot.get("root_total_bytes"),
            "root_free_gib": snapshot.get("root_free_gib"),
            "root_total_gib": snapshot.get("root_total_gib"),
            "home_free_gib": snapshot.get("home_free_gib"),
            "tmp_free_gib": snapshot.get("tmp_free_gib"),
            "shm_free_bytes": snapshot.get("shm_free_bytes"),
            "shm_total_bytes": snapshot.get("shm_total_bytes"),
            "shm_free_gib": snapshot.get("shm_free_gib"),
            "shm_total_gib": snapshot.get("shm_total_gib"),
            "shm_free_pct": snapshot.get("shm_free_pct"),
            "shm_is_separate_device": snapshot.get("shm_is_separate_device"),
            "shm_mount_type": snapshot.get("shm_mount_type"),
            "shm_is_tmpfs": snapshot.get("shm_is_tmpfs"),
            "cpu_psi_avg10": snapshot.get("cpu_psi_avg10"),
            "io_psi_avg10": snapshot.get("io_psi_avg10"),
            "io_full_psi_avg10": snapshot.get("io_full_psi_avg10"),
            "d_state_processes": snapshot.get("d_state_processes"),
            "heartbeat_age_seconds": age,
        })
        assessment = assess_snapshot(
            snapshot,
            policy,
            label=name,
            expected_cores=worker.get("cpu_cores"),
        )
        if age_error or (age is not None and age > heartbeat_ttl):
            assessment["reasons"].append(age_error or f"{name}: stale snapshot")
            assessment["eligible"] = False
        worker_assessments[name] = assessment

    preflight_errors = validate_manifest(enriched, coordinator_snapshot)
    preflight_errors.extend(snapshot_errors)
    resource_candidates = [
        name for name, assessment in worker_assessments.items() if assessment.get("eligible") is True
    ]
    resource_candidates.sort(key=lambda name: (
        worker_snapshots[name].get("load1_per_core", float("inf")),
        worker_snapshots[name].get("cpu_utilization_pct", float("inf")),
        -worker_snapshots[name].get("scratch_free_gib", 0.0),
    ))

    all_resources_ready = coordinator_assessment["eligible"] and len(resource_candidates) == len(enriched.get("workers", []))
    ready = not preflight_errors and all_resources_ready
    max_parallel = _policy_integer(policy, "max_parallel_workers", 2)
    per_job_cpu_slots = _policy_integer(policy, "per_job_cpu_slots", 2)
    selected_workers = []
    if ready:
        for name in resource_candidates[:max_parallel]:
            selected_workers.append({
                "worker": name,
                "cpu_slots": per_job_cpu_slots,
                "memory_gib": _policy_number(policy, "per_job_memory_gib", 8.0),
                "scratch_gib": _policy_number(policy, "per_job_scratch_gib", 8.0),
            })

    return {
        "status": "READY_FOR_SIGNED_LEASE_REVIEW" if ready else "HOLD",
        "dispatch_enabled": False,
        "preflight_errors": preflight_errors,
        "coordinator_assessment": coordinator_assessment,
        "worker_assessments": worker_assessments,
        "resource_candidates": resource_candidates,
        "selected_workers": selected_workers,
        "limits": {
            "max_parallel_workers": max_parallel,
            "max_jobs_per_worker": _policy_integer(policy, "max_jobs_per_worker", 1),
            "per_job_cpu_slots": per_job_cpu_slots,
            "per_job_memory_gib": _policy_number(policy, "per_job_memory_gib", 8.0),
            "min_free_root_gib": min_root,
            "min_free_home_gib": _policy_number(policy, "min_free_home_gib", 10.0),
            "min_free_tmp_gib": _policy_number(policy, "min_free_tmp_gib", 10.0),
            "min_free_shm_pct": min_shm_pct,
            "require_separate_shm_device": require_separate_shm_device,
            "require_shm_tmpfs": require_shm_tmpfs,
            "per_job_scratch_gib": _policy_number(policy, "per_job_scratch_gib", 8.0),
            "max_runtime_seconds": _policy_integer(policy, "max_runtime_seconds", 1800),
            "nice": _policy_integer(policy, "nice", 19),
            "ionice_class": _policy_integer(policy, "ionice_class", 3),
        },
    }


def _load_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text())
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return value


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only Moana resource governor")
    subparsers = parser.add_subparsers(dest="command", required=True)

    snapshot_parser = subparsers.add_parser("snapshot", help="collect local host resource telemetry")
    snapshot_parser.add_argument("--scratch-path", type=Path, required=True)
    snapshot_parser.add_argument("--data-path", type=Path, required=True)
    snapshot_parser.add_argument("--interval", type=float, default=1.0)

    advise_parser = subparsers.add_parser("advise", help="evaluate fleet snapshots; never dispatch")
    advise_parser.add_argument("--manifest", type=Path, default=Path(__file__).with_name("workers.template.json"))
    advise_parser.add_argument("--coordinator-snapshot", type=Path, required=True)
    advise_parser.add_argument("--worker-snapshots", type=Path, required=True)

    args = parser.parse_args(argv)
    try:
        if args.command == "snapshot":
            result = collect_local_snapshot(args.scratch_path, args.data_path, args.interval)
        else:
            result = build_advice(
                _load_json(args.manifest),
                _load_json(args.coordinator_snapshot),
                _load_json(args.worker_snapshots),
            )
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0 if args.command == "snapshot" or result["status"] != "HOLD" else 2
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "HOLD", "dispatch_enabled": False, "error": str(exc)}, indent=2))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
