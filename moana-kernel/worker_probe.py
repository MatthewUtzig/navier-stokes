#!/usr/bin/env python3
"""Read-only, explicitly untrusted Linux worker telemetry for Moana M2.

This probe reads local procfs and filesystem metadata only. It performs no
network access, does not read credentials, does not launch subprocesses, and
never emits admission/identity/route/heartbeat attestation booleans.
The X48 control plane must authenticate identity and independently verify
routes, mounts, signatures, scheduler leases, and telemetry freshness.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import pathlib
import platform
import re
import shutil
import time
from typing import Any


def _read_text(path: pathlib.Path) -> str | None:
    try:
        return path.read_text()
    except (OSError, UnicodeError):
        return None


def _parse_mem_available_gib(proc_root: pathlib.Path) -> float | None:
    text = _read_text(proc_root / "meminfo")
    if text is None:
        return None
    match = re.search(r"^MemAvailable:\s+(\d+)\s+kB\s*$", text, re.MULTILINE)
    return int(match.group(1)) / (1024 * 1024) if match else None


def _parse_psi_avg10(path: pathlib.Path, line_name: str) -> float | None:
    text = _read_text(path)
    if text is None:
        return None
    for line in text.splitlines():
        parts = line.split()
        if not parts or parts[0] != line_name:
            continue
        for item in parts[1:]:
            if item.startswith("avg10="):
                try:
                    value = float(item.split("=", 1)[1])
                except ValueError:
                    return None
                return value if 0 <= value <= 100 else None
    return None


def _count_d_state_processes(proc_root: pathlib.Path) -> int | None:
    try:
        entries = list(proc_root.iterdir())
    except OSError:
        return None
    count = 0
    for entry in entries:
        if not entry.name.isdigit():
            continue
        stat = _read_text(entry / "stat")
        if stat is None:
            # A partial process table is not a trustworthy count.
            return None
        # comm is parenthesized and may itself contain spaces or ')'.
        close = stat.rfind(")")
        if close < 0:
            return None
        fields_after_comm = stat[close + 1 :].split()
        if not fields_after_comm:
            return None
        if fields_after_comm[0] == "D":
            count += 1
    return count


def _unescape_mount_field(value: str) -> str:
    return re.sub(
        r"\\([0-7]{3})",
        lambda match: chr(int(match.group(1), 8)),
        value,
    )


def _observed_mount(path: pathlib.Path, mountinfo_path: pathlib.Path) -> dict[str, str] | None:
    text = _read_text(mountinfo_path)
    if text is None:
        return None
    try:
        target = str(path.resolve(strict=False))
    except OSError:
        target = str(path.absolute())
    matches: list[tuple[int, dict[str, str]]] = []
    for line in text.splitlines():
        fields = line.split()
        if "-" not in fields or len(fields) < 10:
            continue
        separator = fields.index("-")
        if separator < 6 or len(fields) <= separator + 2:
            continue
        mountpoint = _unescape_mount_field(fields[4])
        filesystem = fields[separator + 1]
        if target == mountpoint or target.startswith(mountpoint.rstrip("/") + "/"):
            matches.append((len(mountpoint), {
                "mountpoint_observed": mountpoint,
                "filesystem_type_observed": filesystem,
            }))
    return max(matches, key=lambda item: item[0])[1] if matches else None



def _disk_used_pct(path: pathlib.Path) -> float | None:
    """Return an untrusted filesystem occupancy observation, or None on any gap."""
    try:
        usage = shutil.disk_usage(path)
        total = usage.total
        free = usage.free
    except (OSError, AttributeError, TypeError):
        return None
    if (
        type(total) is not int or type(free) is not int
        or total <= 0 or free < 0 or free > total
    ):
        return None
    return (total - free) * 100.0 / total


def _available_bytes(path: pathlib.Path) -> int | None:
    """Return bytes available to an unprivileged caller on this exact mount."""
    try:
        stats = os.statvfs(path)
        blocks = stats.f_bavail
        fragment_size = stats.f_frsize
    except (OSError, AttributeError, TypeError):
        return None
    if (
        type(blocks) is not int or type(fragment_size) is not int
        or blocks < 0 or fragment_size <= 0
    ):
        return None
    available = blocks * fragment_size
    return available if type(available) is int and available >= 0 else None


def collect_snapshot(
    scratch_path: str | pathlib.Path,
    *,
    proc_root: str | pathlib.Path = "/proc",
    mountinfo_path: str | pathlib.Path | None = None,
    root_path: str | pathlib.Path = "/",
    home_path: str | pathlib.Path | None = None,
    shm_path: str | pathlib.Path = "/dev/shm",
    cpu_count: int | None = None,
    load1: float | None = None,
    observed_at_utc: str | None = None,
) -> dict[str, Any]:
    proc = pathlib.Path(proc_root)
    scratch = pathlib.Path(scratch_path)
    cpu_count = cpu_count if cpu_count is not None else (os.cpu_count() or 0)
    if load1 is None:
        try:
            load1 = os.getloadavg()[0]
        except (AttributeError, OSError):
            load1 = None
    if not isinstance(load1, (int, float)) or isinstance(load1, bool) or not 0 <= load1 < float("inf"):
        load1 = None
    load_per_cpu = (
        float(load1) / cpu_count
        if load1 is not None and type(cpu_count) is int and cpu_count > 0
        else None
    )

    scratch_free_gib: float | None
    try:
        scratch_free_gib = shutil.disk_usage(scratch).free / (1024**3)
    except OSError:
        scratch_free_gib = None

    root = pathlib.Path(root_path)
    home = pathlib.Path(home_path) if home_path is not None else pathlib.Path.home()
    shm = pathlib.Path(shm_path)
    root_disk_used_pct = _disk_used_pct(root)
    home_disk_used_pct = _disk_used_pct(home)
    shm_free_bytes = _available_bytes(shm)

    mountinfo = pathlib.Path(mountinfo_path) if mountinfo_path else proc / "self" / "mountinfo"
    mount = _observed_mount(scratch, mountinfo)
    shm_mount = _observed_mount(shm, mountinfo)
    if observed_at_utc is None:
        observed_at_utc = dt.datetime.now(dt.timezone.utc).isoformat()

    return {
        "schema": "moana.raw-worker-observation.v2",
        "trust": "unattested_local_observation",
        "observed_at_utc": observed_at_utc,
        "hostname_observed": platform.node(),
        "architecture_observed": platform.machine(),
        "logical_cpu_count_observed": cpu_count if type(cpu_count) is int and cpu_count > 0 else None,
        "load1_per_vcpu_observed": load_per_cpu,
        "available_memory_gib_observed": _parse_mem_available_gib(proc),
        "cpu_psi_some_avg10_percent_observed": _parse_psi_avg10(proc / "pressure" / "cpu", "some"),
        "io_psi_some_avg10_percent_observed": _parse_psi_avg10(proc / "pressure" / "io", "some"),
        "io_psi_full_avg10_percent_observed": _parse_psi_avg10(proc / "pressure" / "io", "full"),
        "d_state_processes_observed": _count_d_state_processes(proc),
        "scratch_path_observed": str(scratch),
        "scratch_free_gib_observed": scratch_free_gib,
        "scratch_mount_observation": mount,
        "root_path_observed": str(root),
        "root_disk_used_pct_observed": root_disk_used_pct,
        "home_path_observed": str(home),
        "home_disk_used_pct_observed": home_disk_used_pct,
        "shm_path_observed": str(shm),
        "shm_free_bytes_observed": shm_free_bytes,
        "shm_mount_observation": shm_mount,
        "admission_decision": "not_authorized",
        "attestation_note": (
            "All fields are untrusted worker-local observations. No worker ID, "
            "registration, signature, heartbeat, private-route, application-handshake, "
            "transfer-cost, scheduler lease, ABI, or kernel-digest attestation is emitted."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scratch-path", required=True)
    parser.add_argument("--proc-root", default="/proc")
    parser.add_argument("--mountinfo")
    parser.add_argument("--root-path", default="/")
    parser.add_argument("--home-path", default=str(pathlib.Path.home()))
    parser.add_argument("--shm-path", default="/dev/shm")
    args = parser.parse_args()
    snapshot = collect_snapshot(
        args.scratch_path,
        proc_root=args.proc_root,
        mountinfo_path=args.mountinfo,
        root_path=args.root_path,
        home_path=args.home_path,
        shm_path=args.shm_path,
    )
    print(json.dumps(snapshot, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
