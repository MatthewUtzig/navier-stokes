"""Fail-closed identity and capability gate for the pinned four-x24 Moana fleet.

This module is intentionally pure: a worker-side IMDS adapter supplies
runtime identity, while Kūkülü and route preflights supply admission evidence.
No hostname, private-IP heuristic, or candidate label can substitute for
an exact runtime identity match.
"""
from __future__ import annotations

import math

from dataclasses import dataclass
from enum import Enum
from typing import Mapping, Sequence


class FleetRole(str, Enum):
    CONDITIONAL_COMPUTE = "conditional_compute"
    OBSERVER_ONLY = "observer_only"
    REPOSITORY_OBSERVATION = "repository_observation"
    CONTROL_PLANE_WITNESS = "control_plane_witness"


class Capability(str, Enum):
    OBSERVE = "observe"
    REPOSITORY_READ = "repository_read"
    CONTROL_PLANE_WITNESS = "control_plane_witness"
    COMPUTE = "compute"
    BUILD = "build"


PINNED_ROSTER: Mapping[str, FleetRole] = {
    "x24-01": FleetRole.CONDITIONAL_COMPUTE,
    "x24-02": FleetRole.OBSERVER_ONLY,
    "x24-i8g": FleetRole.REPOSITORY_OBSERVATION,
    "x24-original": FleetRole.CONTROL_PLANE_WITNESS,
}
PINNED_NAMES = frozenset(PINNED_ROSTER)
NON_ROSTER_NODES = frozenset({"x48", "lanai2"})

CAPABILITIES_BY_ROLE: Mapping[FleetRole, frozenset[Capability]] = {
    FleetRole.CONDITIONAL_COMPUTE: frozenset(
        {Capability.OBSERVE, Capability.REPOSITORY_READ,
         Capability.COMPUTE, Capability.BUILD}
    ),
    FleetRole.OBSERVER_ONLY: frozenset({Capability.OBSERVE}),
    FleetRole.REPOSITORY_OBSERVATION: frozenset(
        {Capability.OBSERVE, Capability.REPOSITORY_READ}
    ),
    FleetRole.CONTROL_PLANE_WITNESS: frozenset(
        {Capability.OBSERVE, Capability.CONTROL_PLANE_WITNESS}
    ),
}

IDENTITY_FIELDS = (
    "instance_id",
    "instance_type",
    "vpc_id",
    "subnet_id",
    "availability_zone",
    "private_ip",
)

# Deployment policy: evidence may tighten these limits, never relax them.
MAX_DISPATCH_CPU_PERCENT = 70.0
MAX_CPU_SAMPLE_AGE_SECONDS = 10.0
MIN_AVAILABLE_MEMORY_GIB = 16.0
MIN_SCRATCH_FREE_GIB = 10.0
MAX_IO_PSI_SOME_AVG10 = 10.0
MAX_IO_PSI_FULL_AVG10 = 5.0
MAX_D_STATE_PROCESSES = 2
MAX_RESOURCE_SAMPLE_AGE_SECONDS = 10.0


@dataclass(frozen=True)
class InstanceIdentity:
    instance_id: str | None
    instance_type: str | None
    vpc_id: str | None
    subnet_id: str | None
    availability_zone: str | None
    private_ip: str | None

    def missing_fields(self) -> tuple[str, ...]:
        return tuple(
            name for name in IDENTITY_FIELDS
            if not getattr(self, name) or not str(getattr(self, name)).strip()
        )

    @classmethod
    def from_imds(
        cls,
        identity_document: Mapping[str, str],
        network_interface: Mapping[str, str],
    ) -> "InstanceIdentity":
        """Build identity from IMDS identity-document and ENI metadata.

        The caller is responsible for obtaining metadata with IMDSv2 and
        selecting the intended primary network interface.
        """
        return cls(
            instance_id=identity_document.get("instanceId"),
            instance_type=identity_document.get("instanceType"),
            vpc_id=network_interface.get("vpc-id"),
            subnet_id=network_interface.get("subnet-id"),
            availability_zone=identity_document.get("availabilityZone"),
            private_ip=identity_document.get("privateIp"),
        )


@dataclass(frozen=True)
class Candidate:
    pinned_name: str
    role: FleetRole | str
    expected_identity: InstanceIdentity | None


@dataclass(frozen=True)
class AdmissionEvidence:
    kukulu_worker_admitted: bool = False
    serial_build_coordinator_ready: bool = False
    private_route_verified: bool = False
    cpu_percent: float | None = None
    cpu_sample_age_seconds: float | None = None
    max_cpu_percent: float = MAX_DISPATCH_CPU_PERCENT
    max_cpu_sample_age_seconds: float = MAX_CPU_SAMPLE_AGE_SECONDS
    memory_available_gib: float | None = None
    min_memory_available_gib: float = MIN_AVAILABLE_MEMORY_GIB
    scratch_free_gib: float | None = None
    min_scratch_free_gib: float = MIN_SCRATCH_FREE_GIB
    io_psi_some_avg10: float | None = None
    io_psi_full_avg10: float | None = None
    max_io_psi_some_avg10: float = MAX_IO_PSI_SOME_AVG10
    max_io_psi_full_avg10: float = MAX_IO_PSI_FULL_AVG10
    d_state_processes: int | None = None
    max_d_state_processes: int = MAX_D_STATE_PROCESSES
    resource_sample_age_seconds: float | None = None
    max_resource_sample_age_seconds: float = MAX_RESOURCE_SAMPLE_AGE_SECONDS


@dataclass(frozen=True)
class ValidationResult:
    eligible: bool
    reason: str


@dataclass(frozen=True)
class FleetValidationResult:
    eligible: bool
    reasons: tuple[str, ...]


def _finite_number(value: object) -> bool:
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
    )


def validate_roster(candidates: Sequence[Candidate]) -> FleetValidationResult:
    """Require exactly the four pinned names, roles, and complete expected IDs."""
    reasons: list[str] = []
    names = [candidate.pinned_name for candidate in candidates]
    duplicates = sorted({name for name in names if names.count(name) > 1})
    if duplicates:
        reasons.append("duplicate pinned names: " + ", ".join(duplicates))

    supplied = set(names)
    missing = sorted(PINNED_NAMES - supplied)
    extra = sorted(supplied - PINNED_NAMES)
    if missing:
        reasons.append("missing pinned roles: " + ", ".join(missing))
    if extra:
        reasons.append("non-roster nodes supplied as x24 workers: " + ", ".join(extra))

    expected_ids: list[str] = []
    for candidate in candidates:
        expected_role = PINNED_ROSTER.get(candidate.pinned_name)
        if expected_role is None:
            continue
        if candidate.role != expected_role and candidate.role != expected_role.value:
            reasons.append(
                f"{candidate.pinned_name}: role mismatch; expected {expected_role.value}"
            )
        identity = candidate.expected_identity
        if identity is None:
            reasons.append(f"{candidate.pinned_name}: expected identity missing")
            continue
        missing_fields = identity.missing_fields()
        if missing_fields:
            reasons.append(
                f"{candidate.pinned_name}: expected identity fields missing: "
                + ", ".join(missing_fields)
            )
        if identity.instance_id:
            expected_ids.append(identity.instance_id)

    if len(expected_ids) != len(set(expected_ids)):
        reasons.append("duplicate expected EC2 instance IDs in pinned roster")
    return FleetValidationResult(not reasons, tuple(reasons))


def validate_candidate(
    candidate: Candidate,
    actual: InstanceIdentity | None,
    capability: Capability,
    evidence: AdmissionEvidence = AdmissionEvidence(),
) -> ValidationResult:
    """Fail closed unless role, runtime identity, capability, and admission match."""
    # Capability is security-sensitive: str-enum equality would otherwise let
    # a plain "build" string pass set membership while failing the later
    # identity check for the serial MauiMake gate.
    if not isinstance(candidate, Candidate):
        return ValidationResult(False, "candidate is missing or invalid")
    if not isinstance(candidate.pinned_name, str) or not candidate.pinned_name.strip():
        return ValidationResult(False, "candidate pinned name is missing or invalid")
    if not isinstance(candidate.role, str) or not candidate.role.strip():
        return ValidationResult(False, "candidate role is missing or invalid")
    if candidate.expected_identity is not None and not isinstance(candidate.expected_identity, InstanceIdentity):
        return ValidationResult(False, "expected runtime identity has an invalid type")
    if not isinstance(capability, Capability):
        return ValidationResult(False, "capability must be a Capability enum value")
    if actual is not None and not isinstance(actual, InstanceIdentity):
        return ValidationResult(False, "runtime identity is missing or invalid")
    if not isinstance(evidence, AdmissionEvidence):
        return ValidationResult(False, "admission evidence is missing or invalid")
    for label, value in (
        ("Kūkülü admission", evidence.kukulu_worker_admitted),
        ("private-route verification", evidence.private_route_verified),
        ("serial MauiMake readiness", evidence.serial_build_coordinator_ready),
    ):
        if not isinstance(value, bool):
            return ValidationResult(False, f"{label} evidence must be a boolean")

    expected_role = PINNED_ROSTER.get(candidate.pinned_name)
    if expected_role is None:
        if candidate.pinned_name in NON_ROSTER_NODES:
            return ValidationResult(
                False,
                f"{candidate.pinned_name!r} is a hub/auxiliary node, not a pinned x24 roster slot",
            )
        return ValidationResult(False, f"{candidate.pinned_name!r} is not a pinned x24 role")
    if candidate.role != expected_role and candidate.role != expected_role.value:
        return ValidationResult(False, "candidate role does not match pinned roster")

    if capability not in CAPABILITIES_BY_ROLE[expected_role]:
        return ValidationResult(
            False, f"{expected_role.value} is not authorized for {capability.value}"
        )

    if candidate.expected_identity is None:
        return ValidationResult(False, "expected runtime identity is missing")
    if actual is None:
        return ValidationResult(False, "worker is offline or runtime identity unavailable")

    expected_missing = candidate.expected_identity.missing_fields()
    actual_missing = actual.missing_fields()
    if expected_missing:
        return ValidationResult(
            False, "expected identity incomplete: " + ", ".join(expected_missing)
        )
    if actual_missing:
        return ValidationResult(
            False, "runtime identity incomplete: " + ", ".join(actual_missing)
        )

    mismatches = [
        name for name in IDENTITY_FIELDS
        if getattr(candidate.expected_identity, name) != getattr(actual, name)
    ]
    if mismatches:
        return ValidationResult(
            False, "runtime identity mismatch: " + ", ".join(mismatches)
        )

    if capability is not Capability.OBSERVE and not evidence.private_route_verified:
        return ValidationResult(False, "private VPC route has not been verified")

    if capability in {Capability.COMPUTE, Capability.BUILD}:
        if not evidence.kukulu_worker_admitted:
            return ValidationResult(False, "Kūkülü worker admission is not confirmed")
        if not _finite_number(evidence.cpu_percent):
            return ValidationResult(False, "CPU telemetry is missing or non-finite; refusing compute dispatch")
        if not 0.0 <= evidence.cpu_percent <= 100.0:
            return ValidationResult(False, "CPU telemetry is outside the valid 0-100% range")
        if (
            not _finite_number(evidence.max_cpu_percent)
            or not 0.0 <= evidence.max_cpu_percent <= MAX_DISPATCH_CPU_PERCENT
        ):
            return ValidationResult(
                False, "configured CPU dispatch ceiling is invalid or exceeds policy"
            )
        if evidence.cpu_percent > evidence.max_cpu_percent:
            return ValidationResult(
                False,
                f"CPU load {evidence.cpu_percent:.1f}% exceeds "
                f"dispatch ceiling {evidence.max_cpu_percent:.1f}%",
            )
        age = evidence.cpu_sample_age_seconds
        if not _finite_number(age) or age < 0.0:
            return ValidationResult(False, "CPU telemetry timestamp is missing or invalid")
        if (
            not _finite_number(evidence.max_cpu_sample_age_seconds)
            or not 0.0 <= evidence.max_cpu_sample_age_seconds <= MAX_CPU_SAMPLE_AGE_SECONDS
        ):
            return ValidationResult(
                False, "configured CPU telemetry age limit is invalid or exceeds policy"
            )
        if age > evidence.max_cpu_sample_age_seconds:
            return ValidationResult(False, "CPU telemetry is stale; refusing compute dispatch")

        resource_values = (
            ("available-memory", evidence.memory_available_gib),
            ("scratch-space", evidence.scratch_free_gib),
            ("I/O PSI some avg10", evidence.io_psi_some_avg10),
            ("I/O PSI full avg10", evidence.io_psi_full_avg10),
            ("resource sample age", evidence.resource_sample_age_seconds),
        )
        for label, value in resource_values:
            if not _finite_number(value):
                return ValidationResult(
                    False, f"{label} telemetry is missing or non-finite; refusing compute dispatch"
                )

        if evidence.memory_available_gib < 0.0 or evidence.scratch_free_gib < 0.0:
            return ValidationResult(False, "memory or scratch telemetry is negative")
        if not _finite_number(evidence.min_memory_available_gib) or evidence.min_memory_available_gib < 0.0:
            return ValidationResult(False, "configured minimum available memory is invalid")
        if evidence.min_memory_available_gib < MIN_AVAILABLE_MEMORY_GIB:
            return ValidationResult(False, "configured minimum available memory cannot be relaxed")
        if not _finite_number(evidence.min_scratch_free_gib) or evidence.min_scratch_free_gib < 0.0:
            return ValidationResult(False, "configured minimum scratch space is invalid")
        if evidence.min_scratch_free_gib < MIN_SCRATCH_FREE_GIB:
            return ValidationResult(False, "configured minimum scratch space cannot be relaxed")
        if evidence.memory_available_gib < evidence.min_memory_available_gib:
            return ValidationResult(
                False,
                f"available memory {evidence.memory_available_gib:.1f} GiB is below "
                f"the {evidence.min_memory_available_gib:.1f} GiB admission floor",
            )
        if evidence.scratch_free_gib < evidence.min_scratch_free_gib:
            return ValidationResult(
                False,
                f"scratch space {evidence.scratch_free_gib:.1f} GiB is below "
                f"the {evidence.min_scratch_free_gib:.1f} GiB admission floor",
            )

        if not _finite_number(evidence.max_io_psi_some_avg10):
            return ValidationResult(False, "configured I/O PSI some ceiling is invalid")
        if evidence.max_io_psi_some_avg10 > MAX_IO_PSI_SOME_AVG10:
            return ValidationResult(False, "configured I/O PSI some ceiling cannot be relaxed")
        if not _finite_number(evidence.max_io_psi_full_avg10):
            return ValidationResult(False, "configured I/O PSI full ceiling is invalid")
        if evidence.max_io_psi_full_avg10 > MAX_IO_PSI_FULL_AVG10:
            return ValidationResult(False, "configured I/O PSI full ceiling cannot be relaxed")

        for label, value, ceiling in (
            ("I/O PSI some avg10", evidence.io_psi_some_avg10, evidence.max_io_psi_some_avg10),
            ("I/O PSI full avg10", evidence.io_psi_full_avg10, evidence.max_io_psi_full_avg10),
        ):
            if (
                not _finite_number(ceiling)
                or not _finite_number(value)
                or not 0.0 <= ceiling <= 100.0
                or not 0.0 <= value <= 100.0
            ):
                return ValidationResult(False, f"{label} or its configured ceiling is invalid")
            if value > ceiling:
                return ValidationResult(
                    False, f"{label} {value:.1f}% exceeds the {ceiling:.1f}% admission ceiling"
                )

        d_state = evidence.d_state_processes
        if isinstance(d_state, bool) or not isinstance(d_state, int) or d_state < 0:
            return ValidationResult(False, "D-state process telemetry is missing or invalid")
        if (
            isinstance(evidence.max_d_state_processes, bool)
            or not isinstance(evidence.max_d_state_processes, int)
            or evidence.max_d_state_processes < 0
        ):
            return ValidationResult(False, "configured D-state process ceiling is invalid")
        if evidence.max_d_state_processes > MAX_D_STATE_PROCESSES:
            return ValidationResult(False, "configured D-state process ceiling cannot be relaxed")
        if d_state > evidence.max_d_state_processes:
            return ValidationResult(
                False,
                f"D-state process count {d_state} exceeds the "
                f"{evidence.max_d_state_processes} admission ceiling",
            )

        resource_age = evidence.resource_sample_age_seconds
        if (
            not _finite_number(evidence.max_resource_sample_age_seconds)
            or evidence.max_resource_sample_age_seconds < 0.0
        ):
            return ValidationResult(False, "configured resource telemetry age limit is invalid")
        if evidence.max_resource_sample_age_seconds > MAX_RESOURCE_SAMPLE_AGE_SECONDS:
            return ValidationResult(False, "configured resource telemetry age limit cannot be relaxed")
        if resource_age < 0.0 or resource_age > evidence.max_resource_sample_age_seconds:
            return ValidationResult(False, "resource telemetry is stale or has an invalid timestamp")

    if capability is Capability.BUILD and not evidence.serial_build_coordinator_ready:
        return ValidationResult(
            False, "shared serial MauiMake coordinator is not confirmed ready"
        )

    return ValidationResult(True, "identity, role, capability, and admission checks passed")
