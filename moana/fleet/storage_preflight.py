"""Non-authorizing, fail-closed storage feasibility subcheck for Moana.

All quantities are exact integer bytes from one host/boot/mount namespace.
A passing result is not a lease, identity proof, route proof, or dispatch
authorization. The signed admission layer must supply the actual floors.
"""
from __future__ import annotations

import os
from typing import Any

_KEYS = {"device_major", "device_minor", "total_bytes", "available_bytes"}


def read_storage(path: str | os.PathLike[str]) -> dict[str, int]:
    """Collect stat and statvfs from the same opened directory descriptor."""
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        dev = os.fstat(fd).st_dev
        fs = os.fstatvfs(fd)
        return {
            "device_major": os.major(dev),
            "device_minor": os.minor(dev),
            "total_bytes": fs.f_blocks * fs.f_frsize,
            "available_bytes": fs.f_bavail * fs.f_frsize,
        }
    finally:
        os.close(fd)


def _valid_sample(value: Any) -> bool:
    return (
        type(value) is dict
        and set(value) == _KEYS
        and all(type(value[k]) is int for k in _KEYS)
        and value["device_major"] >= 0
        and value["device_minor"] >= 0
        and value["total_bytes"] > 0
        and 0 <= value["available_bytes"] <= value["total_bytes"]
    )


def assess_storage(
    root: Any,
    home: Any,
    scratch: Any,
    *,
    min_root_free_bytes: Any,
    min_home_free_bytes: Any,
    min_scratch_free_bytes: Any,
) -> dict[str, Any]:
    """Check root, home, and scratch capacity without authorizing dispatch.

    Root and home may share a filesystem (a common Linux layout). Scratch
    must be on a distinct device from both so a scratch workload cannot consume
    the capacity reserved for the operating system or user workspace.
    """
    invalid = []
    for key, sample in (("root", root), ("home", home), ("scratch", scratch)):
        if not _valid_sample(sample):
            invalid.append(f"{key}_sample_invalid")
    for key, floor in (
        ("root", min_root_free_bytes),
        ("home", min_home_free_bytes),
        ("scratch", min_scratch_free_bytes),
    ):
        if type(floor) is not int or floor <= 0:
            invalid.append(f"{key}_floor_invalid")

    impossible, pressure = [], []
    if not invalid:
        scratch_device = (scratch["device_major"], scratch["device_minor"])
        protected_devices = {
            (root["device_major"], root["device_minor"]),
            (home["device_major"], home["device_minor"]),
        }
        if scratch_device in protected_devices:
            impossible.append("scratch_not_distinct_from_root_or_home")
        for name, sample, floor in (
            ("root", root, min_root_free_bytes),
            ("home", home, min_home_free_bytes),
            ("scratch", scratch, min_scratch_free_bytes),
        ):
            if sample["total_bytes"] < floor:
                impossible.append(f"{name}_capacity_below_floor")
            elif sample["available_bytes"] < floor:
                pressure.append(f"{name}_available_below_floor")
    reasons = invalid + impossible + pressure
    if invalid:
        state = "invalid_input"
    elif impossible:
        state = "infeasible_configuration"
    elif pressure:
        state = "insufficient_available"
    else:
        state = "storage_subcheck_passed"
    return {
        "state": state,
        "reasons": reasons,
        "storage_subcheck_passed": not reasons,
        "dispatch_authorized": False,
    }
