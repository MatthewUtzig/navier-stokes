"""Low-overhead Linux resource telemetry for Moana worker admission.

This probe reports local observations only. It never asserts Kūkülü admission,
private-route verification, worker identity, or dispatch authorization.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import socket
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

GIB = 1024**3


@dataclass(frozen=True)
class ResourceSnapshot:
    hostname: str
    # Earliest timestamp for the resource metrics collected after the CPU sample.
    sampled_at_unix: float
    cpu_sampled_at_unix: float
    cpu_percent: float
    cpu_sample_age_seconds: float
    memory_available_gib: float
    scratch_free_gib: float
    io_psi_some_avg10: float
    io_psi_full_avg10: float
    d_state_processes: int
    resource_sample_age_seconds: float

    def as_dict(self) -> dict[str, object]:
        return asdict(self)

    def to_admission_evidence(
        self,
        *,
        now_unix: float | None = None,
        kukulu_worker_admitted: bool = False,
        private_route_verified: bool = False,
        serial_build_coordinator_ready: bool = False,
    ):
        """Create fresh evidence at admission time; external authorization stays false."""
        from .fleet_identity_guard import AdmissionEvidence

        now = time.time() if now_unix is None else now_unix
        if isinstance(now, bool) or not isinstance(now, (int, float)) or not math.isfinite(now):
            raise ValueError("evidence clock must be a finite Unix timestamp")
        for label, sampled_at in (
            ("CPU", self.cpu_sampled_at_unix),
            ("resource", self.sampled_at_unix),
        ):
            if (
                isinstance(sampled_at, bool)
                or not isinstance(sampled_at, (int, float))
                or not math.isfinite(sampled_at)
            ):
                raise ValueError(f"{label} sample timestamp is missing or invalid")

        cpu_age = now - self.cpu_sampled_at_unix
        resource_age = now - self.sampled_at_unix
        if (
            not math.isfinite(cpu_age)
            or not math.isfinite(resource_age)
            or cpu_age < 0.0
            or resource_age < 0.0
        ):
            raise ValueError("sample timestamp is future-dated or invalid; refusing admission")

        return AdmissionEvidence(
            kukulu_worker_admitted=kukulu_worker_admitted,
            private_route_verified=private_route_verified,
            serial_build_coordinator_ready=serial_build_coordinator_ready,
            cpu_percent=self.cpu_percent,
            cpu_sample_age_seconds=cpu_age,
            memory_available_gib=self.memory_available_gib,
            scratch_free_gib=self.scratch_free_gib,
            io_psi_some_avg10=self.io_psi_some_avg10,
            io_psi_full_avg10=self.io_psi_full_avg10,
            d_state_processes=self.d_state_processes,
            resource_sample_age_seconds=resource_age,
        )


def parse_cpu_stat(text: str) -> tuple[int, int]:
    """Return aggregate CPU jiffies (total, idle+iowait) from /proc/stat."""
    first = next((line for line in text.splitlines() if line.startswith("cpu ")), None)
    if first is None:
        raise ValueError("aggregate cpu line is missing from /proc/stat")
    fields = first.split()
    if len(fields) < 9:
        raise ValueError("aggregate cpu line has too few counters")
    try:
        counters = [int(value) for value in fields[1:9]]
    except ValueError as exc:
        raise ValueError("aggregate cpu counters are not integers") from exc
    if any(value < 0 for value in counters):
        raise ValueError("aggregate cpu counters must be nonnegative")
    total = sum(counters)
    idle = counters[3] + counters[4]
    return total, idle


def cpu_busy_percent(first: tuple[int, int], second: tuple[int, int]) -> float:
    """Compute busy percentage from two aggregate /proc/stat samples."""
    total_delta = second[0] - first[0]
    idle_delta = second[1] - first[1]
    if total_delta <= 0 or idle_delta < 0 or idle_delta > total_delta:
        raise ValueError("CPU counter delta is invalid")
    value = 100.0 * (1.0 - idle_delta / total_delta)
    if not math.isfinite(value) or not 0.0 <= value <= 100.0:
        raise ValueError("computed CPU utilization is outside 0-100%")
    return value


def parse_io_psi_avg10(text: str) -> tuple[float, float]:
    """Return (some, full) avg10 percentages from /proc/pressure/io."""
    values: dict[str, float] = {}
    for line in text.splitlines():
        parts = line.split()
        if not parts or parts[0] not in {"some", "full"}:
            continue
        metrics = {}
        for item in parts[1:]:
            if "=" not in item:
                continue
            key, value = item.split("=", 1)
            metrics[key] = value
        if "avg10" not in metrics:
            raise ValueError(f"{parts[0]} I/O PSI line has no avg10 value")
        try:
            value = float(metrics["avg10"])
        except ValueError as exc:
            raise ValueError(f"{parts[0]} I/O PSI avg10 is not numeric") from exc
        if not math.isfinite(value) or not 0.0 <= value <= 100.0:
            raise ValueError(f"{parts[0]} I/O PSI avg10 is outside 0-100%")
        values[parts[0]] = value
    if "some" not in values or "full" not in values:
        raise ValueError("both some and full I/O PSI measurements are required")
    return values["some"], values["full"]


def parse_memory_available_gib(text: str) -> float:
    """Parse MemAvailable from /proc/meminfo and convert KiB to GiB."""
    for line in text.splitlines():
        fields = line.split()
        if fields and fields[0] == "MemAvailable:":
            if len(fields) < 3 or fields[2] != "kB":
                raise ValueError("MemAvailable must be expressed in kB")
            try:
                kib = int(fields[1])
            except ValueError as exc:
                raise ValueError("MemAvailable is not an integer") from exc
            if kib < 0:
                raise ValueError("MemAvailable must be nonnegative")
            return kib * 1024 / GIB
    raise ValueError("MemAvailable is missing from /proc/meminfo")


def is_d_state_process(stat_text: str) -> bool:
    """Read the process state after the final ')' in /proc/PID/stat."""
    close = stat_text.rfind(")")
    if close < 0:
        raise ValueError("process stat has no closing command delimiter")
    fields = stat_text[close + 1 :].strip().split()
    if not fields:
        raise ValueError("process stat has no state field")
    return fields[0] == "D"


def count_d_state_processes(stat_texts: Iterable[str]) -> int:
    return sum(1 for text in stat_texts if is_d_state_process(text))


def scratch_free_gib(path: str | os.PathLike[str]) -> float:
    stat = os.statvfs(path)
    return stat.f_bavail * stat.f_frsize / GIB


def _read_d_state_count(proc_root: Path) -> int:
    states: list[str] = []
    for entry in proc_root.iterdir():
        if not entry.name.isdigit():
            continue
        try:
            states.append((entry / "stat").read_text(encoding="ascii"))
        except FileNotFoundError:
            # The process exited between readdir and read; it is no longer D-state.
            continue
    return count_d_state_processes(states)


def collect_resource_snapshot(
    scratch_path: str | os.PathLike[str],
    *,
    proc_root: str | os.PathLike[str] = "/proc",
    cpu_sample_interval: float = 0.2,
) -> ResourceSnapshot:
    """Collect one fresh, bounded Linux resource sample; no dispatch side effects."""
    if (
        isinstance(cpu_sample_interval, bool)
        or not isinstance(cpu_sample_interval, (int, float))
        or not math.isfinite(cpu_sample_interval)
        or not 0.05 <= cpu_sample_interval <= 2.0
    ):
        raise ValueError("CPU sample interval must be a finite number between 0.05 and 2.0 seconds")
    root = Path(proc_root)
    # Use the beginning of the CPU delta window as its conservative timestamp.
    cpu_sampled_at_unix = time.time()
    first_cpu = parse_cpu_stat((root / "stat").read_text(encoding="ascii"))
    time.sleep(cpu_sample_interval)
    second_cpu = parse_cpu_stat((root / "stat").read_text(encoding="ascii"))
    cpu_percent = cpu_busy_percent(first_cpu, second_cpu)

    # Timestamp the beginning of the resource batch so its age is conservative.
    resource_sampled_at_unix = time.time()
    memory = parse_memory_available_gib((root / "meminfo").read_text(encoding="ascii"))
    io_some, io_full = parse_io_psi_avg10(
        (root / "pressure" / "io").read_text(encoding="ascii")
    )
    d_state = _read_d_state_count(root)
    scratch = scratch_free_gib(scratch_path)
    completed_at_unix = time.time()
    cpu_age = completed_at_unix - cpu_sampled_at_unix
    resource_age = completed_at_unix - resource_sampled_at_unix
    if cpu_age < 0.0 or resource_age < 0.0:
        raise ValueError("wall clock moved backwards during resource sampling")

    return ResourceSnapshot(
        hostname=socket.gethostname(),
        sampled_at_unix=resource_sampled_at_unix,
        cpu_sampled_at_unix=cpu_sampled_at_unix,
        cpu_percent=cpu_percent,
        cpu_sample_age_seconds=cpu_age,
        memory_available_gib=memory,
        scratch_free_gib=scratch,
        io_psi_some_avg10=io_some,
        io_psi_full_avg10=io_full,
        d_state_processes=d_state,
        resource_sample_age_seconds=resource_age,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scratch-path", required=True)
    parser.add_argument("--cpu-sample-interval", type=float, default=0.2)
    args = parser.parse_args(argv)
    try:
        snapshot = collect_resource_snapshot(
            args.scratch_path, cpu_sample_interval=args.cpu_sample_interval
        )
    except (OSError, ValueError) as exc:
        print(f"resource probe failed closed: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(snapshot.as_dict(), sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
