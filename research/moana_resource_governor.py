"""Pure, fail-closed per-worker resource budget recommendation for Moana.

This module never launches, stops, or dispatches work. It only recommends
caps for *new* CPU and I/O jobs from a fresh normalized telemetry snapshot.
Worker identity, route, signed heartbeat, and task admission remain separate
mandatory gates in moana_admission.py and the host control plane.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Mapping, Any


@dataclass(frozen=True)
class GovernorPolicy:
    max_cpu_tasks: int = 2
    max_io_tasks: int = 1
    throttled_cpu_tasks: int = 1
    throttled_io_tasks: int = 1
    normal_load_per_core: float = 0.65
    throttled_load_per_core: float = 0.30
    hard_load_per_core: float = 1.5
    soft_cpu_psi_some_pct: float = 10.0
    hard_cpu_psi_full_pct: float = 1.0
    soft_io_psi_some_pct: float = 10.0
    hard_io_psi_full_pct: float = 1.0
    memory_soft_floor_pct: float = 25.0
    memory_hard_floor_pct: float = 20.0
    scratch_soft_floor_gib: float = 20.0
    scratch_hard_floor_gib: float = 10.0
    shm_soft_floor_gib: float = 8.0
    shm_hard_floor_gib: float = 2.0
    root_disk_soft_ceiling_pct: float = 85.0
    root_disk_hard_ceiling_pct: float = 90.0
    max_d_state_processes: int = 0
    max_sample_age_seconds: float = 30.0
    healthy_samples_to_resume: int = 3


@dataclass(frozen=True)
class GovernorState:
    mode: str = "normal"  # normal, throttled, paused
    healthy_samples: int = 0


@dataclass(frozen=True)
class GovernorDecision:
    mode: str
    max_new_cpu_tasks: int
    max_new_io_tasks: int
    reasons: tuple[str, ...]
    next_state: GovernorState


_REQUIRED_METRICS = (
    "sample_age_seconds", "cpu_count", "load1",
    "cpu_psi_some_avg10_pct", "cpu_psi_full_avg10_pct",
    "io_psi_some_avg10_pct", "io_psi_full_avg10_pct",
    "memory_available_pct", "scratch_free_gib", "shm_free_gib", "root_disk_used_pct",
    "d_state_processes", "active_cpu_jobs", "active_io_jobs",
)


def _number(value: Any) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    try:
        result = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return result if math.isfinite(result) else None


def _integer(value: Any) -> int | None:
    # Preserve exact integer job counters; a float round-trip can undercount.
    if type(value) is int:
        return value if value >= 0 else None
    number = _number(value)
    if number is None or number < 0 or not number.is_integer():
        return None
    return int(number)


def _paused(reasons: list[str], state: GovernorState) -> GovernorDecision:
    return GovernorDecision(
        "paused", 0, 0, tuple(reasons),
        GovernorState("paused", 0),
    )


def recommend_budget(
    metrics: Mapping[str, Any],
    policy: GovernorPolicy = GovernorPolicy(),
    prior_state: GovernorState = GovernorState(),
) -> GovernorDecision:
    """Return caps for new work only; invalid evidence fails closed."""
    if not isinstance(metrics, Mapping) or not isinstance(policy, GovernorPolicy):
        return _paused(["invalid_metrics_or_policy"], GovernorState("paused", 0))
    if (
        not isinstance(prior_state, GovernorState)
        or prior_state.mode not in {"normal", "throttled", "paused"}
        or type(prior_state.healthy_samples) is not int
        or prior_state.healthy_samples < 0
    ):
        return _paused(["invalid_prior_state"], GovernorState("paused", 0))

    reasons: list[str] = []
    values: dict[str, float] = {}
    for key in _REQUIRED_METRICS:
        value = _number(metrics.get(key))
        if value is None:
            reasons.append("missing_or_invalid_metric:" + key)
        else:
            values[key] = value
    if reasons:
        return _paused(reasons, prior_state)

    integer_keys = ("cpu_count", "d_state_processes", "active_cpu_jobs", "active_io_jobs")
    ints = {key: _integer(metrics.get(key)) for key in integer_keys}
    for key, value in ints.items():
        if value is None:
            reasons.append("invalid_integer_metric:" + key)
    if reasons:
        return _paused(reasons, prior_state)

    bounded = (
        "cpu_psi_some_avg10_pct", "cpu_psi_full_avg10_pct",
        "io_psi_some_avg10_pct", "io_psi_full_avg10_pct",
        "memory_available_pct", "root_disk_used_pct",
    )
    for key in bounded:
        if not 0 <= values[key] <= 100:
            reasons.append("out_of_range_metric:" + key)
    for key in ("sample_age_seconds", "load1", "scratch_free_gib", "shm_free_gib"):
        if values[key] < 0:
            reasons.append("negative_metric:" + key)
    if ints["cpu_count"] <= 0:
        reasons.append("invalid_cpu_count")
    if reasons:
        return _paused(reasons, prior_state)

    # Invalid policy is itself a hard pause; bools are not accepted as numbers.
    numeric_policy = {
        "normal_load_per_core": policy.normal_load_per_core,
        "throttled_load_per_core": policy.throttled_load_per_core,
        "hard_load_per_core": policy.hard_load_per_core,
        "soft_cpu_psi_some_pct": policy.soft_cpu_psi_some_pct,
        "hard_cpu_psi_full_pct": policy.hard_cpu_psi_full_pct,
        "soft_io_psi_some_pct": policy.soft_io_psi_some_pct,
        "hard_io_psi_full_pct": policy.hard_io_psi_full_pct,
        "memory_soft_floor_pct": policy.memory_soft_floor_pct,
        "memory_hard_floor_pct": policy.memory_hard_floor_pct,
        "scratch_soft_floor_gib": policy.scratch_soft_floor_gib,
        "scratch_hard_floor_gib": policy.scratch_hard_floor_gib,
        "shm_soft_floor_gib": policy.shm_soft_floor_gib,
        "shm_hard_floor_gib": policy.shm_hard_floor_gib,
        "root_disk_soft_ceiling_pct": policy.root_disk_soft_ceiling_pct,
        "root_disk_hard_ceiling_pct": policy.root_disk_hard_ceiling_pct,
        "max_sample_age_seconds": policy.max_sample_age_seconds,
    }
    if any(_number(v) is None or float(v) < 0 for v in numeric_policy.values()):
        return _paused(["invalid_policy_numeric"], prior_state)
    integer_policy = (
        policy.max_cpu_tasks, policy.max_io_tasks,
        policy.throttled_cpu_tasks, policy.throttled_io_tasks,
        policy.max_d_state_processes, policy.healthy_samples_to_resume,
    )
    if any(type(v) is not int or v < 0 for v in integer_policy):
        return _paused(["invalid_policy_integer"], prior_state)
    # Throttling must not increase either configured task budget, including
    # the case where a class has deliberately been disabled (normal cap 0).
    if (policy.throttled_cpu_tasks > policy.max_cpu_tasks or
            policy.throttled_io_tasks > policy.max_io_tasks):
        return _paused(["inconsistent_throttled_task_caps"], prior_state)
    if policy.healthy_samples_to_resume < 1:
        return _paused(["invalid_resume_hysteresis"], prior_state)
    if not (
        policy.throttled_load_per_core <= policy.normal_load_per_core
        < policy.hard_load_per_core
    ):
        return _paused(["inconsistent_load_thresholds"], prior_state)
    for key, value in numeric_policy.items():
        if ("_pct" in key or key.endswith("_floor_pct") or key.endswith("_ceiling_pct")) and value > 100:
            return _paused(["out_of_range_policy:" + key], prior_state)
    if policy.memory_hard_floor_pct > policy.memory_soft_floor_pct:
        return _paused(["inconsistent_memory_thresholds"], prior_state)
    if policy.scratch_hard_floor_gib > policy.scratch_soft_floor_gib:
        return _paused(["inconsistent_scratch_thresholds"], prior_state)
    if policy.shm_hard_floor_gib > policy.shm_soft_floor_gib:
        return _paused(["inconsistent_shm_thresholds"], prior_state)
    if policy.root_disk_hard_ceiling_pct < policy.root_disk_soft_ceiling_pct:
        return _paused(["inconsistent_disk_thresholds"], prior_state)

    load_per_core = values["load1"] / ints["cpu_count"]
    hard = []
    if values["sample_age_seconds"] > policy.max_sample_age_seconds:
        hard.append("stale_telemetry")
    if ints["d_state_processes"] > policy.max_d_state_processes:
        hard.append("uninterruptible_processes_present")
    if load_per_core > policy.hard_load_per_core:
        hard.append("hard_load_pressure")
    if values["cpu_psi_full_avg10_pct"] > policy.hard_cpu_psi_full_pct:
        hard.append("hard_cpu_stall")
    if values["io_psi_full_avg10_pct"] > policy.hard_io_psi_full_pct:
        hard.append("hard_io_stall")
    if values["memory_available_pct"] < policy.memory_hard_floor_pct:
        hard.append("critical_memory_pressure")
    if values["scratch_free_gib"] < policy.scratch_hard_floor_gib:
        hard.append("critical_scratch_pressure")
    if values["shm_free_gib"] < policy.shm_hard_floor_gib:
        hard.append("critical_shared_memory_pressure")
    if values["root_disk_used_pct"] > policy.root_disk_hard_ceiling_pct:
        hard.append("critical_root_disk_pressure")
    if hard:
        return _paused(hard, prior_state)

    soft = []
    load_threshold = (
        policy.normal_load_per_core
        if prior_state.mode == "normal"
        else policy.throttled_load_per_core
    )
    if load_per_core > load_threshold:
        soft.append("load_pressure")
    if values["cpu_psi_some_avg10_pct"] > policy.soft_cpu_psi_some_pct:
        soft.append("cpu_pressure")
    if values["io_psi_some_avg10_pct"] > policy.soft_io_psi_some_pct:
        soft.append("io_pressure")
    if values["memory_available_pct"] < policy.memory_soft_floor_pct:
        soft.append("memory_pressure")
    if values["scratch_free_gib"] < policy.scratch_soft_floor_gib:
        soft.append("scratch_pressure")
    if values["shm_free_gib"] < policy.shm_soft_floor_gib:
        soft.append("shared_memory_pressure")
    if values["root_disk_used_pct"] > policy.root_disk_soft_ceiling_pct:
        soft.append("root_disk_pressure")

    if soft:
        mode = "throttled"
        healthy = 0
        reasons = soft
    elif prior_state.mode != "normal":
        healthy = prior_state.healthy_samples + 1
        if healthy < policy.healthy_samples_to_resume:
            mode = "throttled"
            reasons = ["resume_hysteresis:" + str(healthy)]
        else:
            mode = "normal"
            healthy = 0
            reasons = []
    else:
        mode = "normal"
        healthy = 0
        reasons = []

    cpu_cap = policy.max_cpu_tasks if mode == "normal" else policy.throttled_cpu_tasks
    io_cap = policy.max_io_tasks if mode == "normal" else policy.throttled_io_tasks
    return GovernorDecision(
        mode,
        max(0, cpu_cap - ints["active_cpu_jobs"]),
        max(0, io_cap - ints["active_io_jobs"]),
        tuple(reasons),
        GovernorState(mode, healthy),
    )
