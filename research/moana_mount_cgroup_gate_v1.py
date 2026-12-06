"""Fail-closed mount and cgroup-v2 resource gate for Moana worker receipts.

Pure validation only: this module does not probe hosts, authenticate signatures,
enroll workers, transfer data, or authorize dispatch. The caller must verify
the signed receipt and bind it to the task lease before using this result.
"""
from __future__ import annotations

import math
import posixpath
import re
from typing import Any, Mapping

_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_CPUSET = re.compile(r"^\d+(?:-\d+)?(?:,\d+(?:-\d+)?)*$")


def _integer(value):
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        return None
    return value


def _finite(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    value = float(value)
    return value if math.isfinite(value) and value >= 0 else None


def _absolute(path):
    return (
        isinstance(path, str)
        and path.startswith("/")
        and path == path.strip()
        and "\x00" not in path
        and posixpath.normpath(path) == path
        and (path == "/" or not path.endswith("/"))
    )


def _is_under(path, mountpoint):
    return path == mountpoint or mountpoint == "/" or path.startswith(mountpoint.rstrip("/") + "/")


def _cpuset_count(value):
    if not isinstance(value, str) or not _CPUSET.fullmatch(value):
        return None
    cpus = set()
    try:
        for part in value.split(","):
            bounds = [int(x) for x in part.split("-")]
            if len(bounds) == 1:
                cpus.add(bounds[0])
            elif bounds[1] < bounds[0] or bounds[1] - bounds[0] > 65535:
                return None
            else:
                cpus.update(range(bounds[0], bounds[1] + 1))
    except (ValueError, OverflowError):
        return None
    return len(cpus) if cpus else None


def _mount_for(path, mounts):
    matches = [m for m in mounts if _is_under(path, m["mountpoint"])]
    if not matches:
        return None
    longest = max(len(m["mountpoint"]) for m in matches)
    winners = [m for m in matches if len(m["mountpoint"]) == longest]
    return winners[0] if len(winners) == 1 else None


def evaluate_resource_snapshot(snapshot: Mapping[str, Any], policy: Mapping[str, Any]):
    """Return (admitted, sorted reasons, derived capacity); never trusts raw probes."""
    reasons = []
    if not isinstance(snapshot, Mapping) or not isinstance(policy, Mapping):
        return False, ("invalid_snapshot_or_policy",), {}
    if snapshot.get("resource_receipt_verified") is not True:
        reasons.append("resource_receipt_not_verified")
    if not isinstance(snapshot.get("worker_boot_id"), str) or not snapshot["worker_boot_id"].strip():
        reasons.append("worker_boot_id_missing")
    if not isinstance(snapshot.get("task_lease_id"), str) or not snapshot["task_lease_id"].strip():
        reasons.append("task_lease_id_missing")
    if not isinstance(snapshot.get("worker_id"), str) or not snapshot["worker_id"].strip():
        reasons.append("worker_id_missing")
    if not isinstance(snapshot.get("sequence"), int) or isinstance(snapshot.get("sequence"), bool) or snapshot["sequence"] < 0:
        reasons.append("sequence_invalid")
    if not _SHA256.fullmatch(str(snapshot.get("resource_snapshot_sha256", "")).lower()):
        reasons.append("resource_snapshot_hash_invalid")

    mounts = snapshot.get("mounts")
    if not isinstance(mounts, list) or not mounts:
        reasons.append("mount_inventory_missing")
        mounts = []
    valid_mounts = []
    seen_ids = set()
    seen_points = set()
    for mount in mounts:
        if not isinstance(mount, Mapping):
            reasons.append("mount_record_invalid")
            continue
        point, mid, device = mount.get("mountpoint"), _integer(mount.get("mount_id")), mount.get("device")
        if not _absolute(point) or point in seen_points:
            reasons.append("mountpoint_invalid_or_duplicate")
            continue
        if mid is None or mid in seen_ids:
            reasons.append("mount_id_invalid_or_duplicate")
            continue
        if not isinstance(device, str) or not device.strip():
            reasons.append("mount_device_missing")
            continue
        if not isinstance(mount.get("filesystem"), str) or not mount["filesystem"].strip():
            reasons.append("mount_filesystem_missing")
            continue
        if mount.get("read_only") is not False:
            reasons.append("mount_not_verified_writable:" + point)
        available, inodes = _integer(mount.get("available_bytes")), _integer(mount.get("free_inodes"))
        if available is None:
            reasons.append("mount_available_bytes_invalid:" + point)
        if inodes is None:
            reasons.append("mount_free_inodes_invalid:" + point)
        valid_mounts.append(mount)
        seen_ids.add(mid)
        seen_points.add(point)

    required_paths = policy.get("required_paths")
    min_bytes = policy.get("minimum_free_bytes_by_path")
    min_inodes = policy.get("minimum_free_inodes_by_path")
    expected_mountpoints = policy.get("expected_mountpoints_by_path")
    if not isinstance(required_paths, (list, tuple)) or not required_paths:
        reasons.append("required_paths_missing")
        required_paths = []
    if not isinstance(min_bytes, Mapping) or not isinstance(min_inodes, Mapping):
        reasons.append("mount_thresholds_missing")
        min_bytes, min_inodes = {}, {}
    if not isinstance(expected_mountpoints, Mapping):
        reasons.append("expected_mountpoints_missing")
        expected_mountpoints = {}
    resolved = {}
    for path in required_paths:
        if not _absolute(path):
            reasons.append("required_path_invalid")
            continue
        expected_mountpoint = expected_mountpoints.get(path)
        if not _absolute(expected_mountpoint):
            reasons.append("expected_mountpoint_invalid:" + path)
            continue
        mount = _mount_for(path, valid_mounts)
        if mount is None:
            reasons.append("required_path_mount_unresolved:" + path)
            continue
        if mount.get("mountpoint") != expected_mountpoint:
            reasons.append("required_path_mount_identity_mismatch:" + path)
            continue
        resolved[path] = {"mount_id": mount["mount_id"], "device": mount["device"],
                          "mountpoint": mount["mountpoint"]}
        free_b, free_i = _integer(mount.get("available_bytes")), _integer(mount.get("free_inodes"))
        need_b, need_i = _integer(min_bytes.get(path)), _integer(min_inodes.get(path))
        if need_b is None or need_i is None:
            reasons.append("mount_threshold_invalid:" + path)
            continue
        if free_b is not None and free_b < need_b:
            reasons.append("mount_bytes_below_minimum:" + path)
        if free_i is not None and free_i < need_i:
            reasons.append("mount_inodes_below_minimum:" + path)

    cg = snapshot.get("cgroup_v2")
    if not isinstance(cg, Mapping):
        reasons.append("cgroup_v2_snapshot_missing")
        cg = {}
    cpus = _cpuset_count(cg.get("cpuset_cpus_effective"))
    if cpus is None:
        reasons.append("cpuset_cpus_effective_invalid")
    cpu_max = cg.get("cpu_max")
    quota_cpus = None
    if isinstance(cpu_max, str):
        fields = cpu_max.split()
        if len(fields) == 2 and fields[1].isdigit() and int(fields[1]) > 0:
            if fields[0] == "max":
                quota_cpus = float("inf")
            elif fields[0].isdigit() and int(fields[0]) > 0:
                quota_cpus = int(fields[0]) / int(fields[1])
    if quota_cpus is None:
        reasons.append("cgroup_cpu_max_invalid")
    effective_cpus = min(float(cpus), quota_cpus) if cpus is not None and quota_cpus is not None else None
    requested_slots = _integer(policy.get("requested_cpu_slots"))
    if requested_slots is None or requested_slots < 1:
        reasons.append("requested_cpu_slots_invalid")
    elif effective_cpus is not None and requested_slots > effective_cpus:
        reasons.append("cgroup_cpu_capacity_insufficient")

    memory_current, memory_max = _integer(cg.get("memory_current_bytes")), _integer(cg.get("memory_max_bytes"))
    if memory_current is None or memory_max is None or memory_max <= memory_current:
        reasons.append("cgroup_memory_headroom_invalid")
        memory_headroom = None
    else:
        memory_headroom = memory_max - memory_current
    memory_need = _integer(policy.get("minimum_memory_headroom_bytes"))
    if memory_need is None:
        reasons.append("minimum_memory_headroom_invalid")
    elif memory_headroom is not None and memory_headroom < memory_need:
        reasons.append("cgroup_memory_headroom_insufficient")

    pids_current, pids_max = _integer(cg.get("pids_current")), _integer(cg.get("pids_max"))
    if pids_current is None or pids_max is None or pids_max <= pids_current:
        reasons.append("cgroup_pids_headroom_invalid")
        pids_headroom = None
    else:
        pids_headroom = pids_max - pids_current
    pids_need = _integer(policy.get("minimum_pids_headroom"))
    if pids_need is None:
        reasons.append("minimum_pids_headroom_invalid")
    elif pids_headroom is not None and pids_headroom < pids_need:
        reasons.append("cgroup_pids_headroom_insufficient")

    derived = {"effective_cpu_capacity": effective_cpus, "memory_headroom_bytes": memory_headroom,
               "pids_headroom": pids_headroom, "resolved_mounts": resolved}
    return not reasons, tuple(sorted(set(reasons))), derived


def evaluate_snapshot_pair(first: Mapping[str, Any], second: Mapping[str, Any], policy: Mapping[str, Any]):
    """Require fresh, ordered snapshots bound to one worker boot and task lease."""
    reasons = []
    if not isinstance(first, Mapping) or not isinstance(second, Mapping):
        return False, ("snapshot_pair_invalid",)
    for field in ("worker_id", "worker_boot_id", "task_lease_id"):
        if first.get(field) != second.get(field) or not first.get(field):
            reasons.append("snapshot_pair_binding_mismatch:" + field)
    a, b = _integer(first.get("sequence")), _integer(second.get("sequence"))
    if a is None or b is None or b <= a:
        reasons.append("snapshot_sequence_not_increasing")
    t0, t1 = _finite(first.get("monotonic_time_seconds")), _finite(second.get("monotonic_time_seconds"))
    if t0 is None or t1 is None or t1 <= t0:
        reasons.append("snapshot_time_not_increasing")
    else:
        minimum_gap = _finite(policy.get("minimum_snapshot_gap_seconds"))
        maximum_gap = _finite(policy.get("maximum_snapshot_gap_seconds"))
        gap = t1 - t0
        if minimum_gap is None or gap < minimum_gap:
            reasons.append("snapshot_gap_too_short")
        if maximum_gap is None or gap > maximum_gap:
            reasons.append("snapshot_gap_too_long")
        now = _finite(policy.get("current_monotonic_time_seconds"))
        max_age = _finite(policy.get("maximum_snapshot_age_seconds"))
        if now is None or max_age is None or now < t1:
            reasons.append("snapshot_freshness_clock_invalid")
        elif now - t1 > max_age:
            reasons.append("resource_snapshot_stale")
    return not reasons, tuple(sorted(set(reasons)))
