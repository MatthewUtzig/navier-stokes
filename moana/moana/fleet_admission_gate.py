"""Dispatch-boundary adapter for the Moana pinned-x24 identity gate."""
from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from typing import Any

from .fleet_identity_guard import (
    AdmissionEvidence,
    Candidate,
    Capability,
    FleetValidationResult,
    InstanceIdentity,
    ValidationResult,
    validate_candidate,
    validate_roster,
)


IdentityProvider = Callable[[str], InstanceIdentity | None]
EvidenceProvider = Callable[[str], AdmissionEvidence | None]
CoordinatorIdentityProvider = Callable[[], InstanceIdentity | None]
Dispatcher = Callable[..., Any]


class FleetAdmissionGate:
    """Require the full pinned roster and per-task admission before dispatch.

    Providers must obtain fresh worker and coordinator identity plus
    admission evidence at call time. This adapter performs no network access
    and starts no jobs unless the caller explicitly invokes dispatch().
    """

    def __init__(
        self,
        candidates: Sequence[Candidate],
        identity_provider: IdentityProvider,
        evidence_provider: EvidenceProvider,
        *,
        coordinator_identity_provider: CoordinatorIdentityProvider | None = None,
        coordinator_expected_identity: InstanceIdentity | None = None,
    ) -> None:
        self._candidates = {candidate.pinned_name: candidate for candidate in candidates}
        self._identity_provider = identity_provider
        self._evidence_provider = evidence_provider
        self._coordinator_identity_provider = coordinator_identity_provider
        self._coordinator_expected_identity = coordinator_expected_identity
        self._roster_config = validate_roster(candidates)

    def _validate_coordinator_vpc(self, worker: InstanceIdentity) -> ValidationResult:
        """Bind non-observe access to a freshly verified coordinator in the same VPC."""
        expected = self._coordinator_expected_identity
        if expected is None:
            return ValidationResult(False, "pinned X48 coordinator identity is missing")
        if not isinstance(expected, InstanceIdentity):
            return ValidationResult(False, "pinned X48 coordinator identity has an invalid type")
        expected_missing = expected.missing_fields()
        if expected_missing:
            return ValidationResult(
                False, "pinned X48 coordinator identity incomplete: " + ", ".join(expected_missing)
            )

        if any(
            candidate.expected_identity is not None
            and candidate.expected_identity.instance_id == expected.instance_id
            for candidate in self._candidates.values()
        ):
            return ValidationResult(False, "X48 coordinator identity collides with a pinned X24 worker")

        if self._coordinator_identity_provider is None:
            return ValidationResult(False, "X48 coordinator identity provider is missing")
        try:
            actual = self._coordinator_identity_provider()
        except Exception as exc:
            return ValidationResult(
                False, f"X48 coordinator identity provider failed ({type(exc).__name__})"
            )
        if not isinstance(actual, InstanceIdentity):
            return ValidationResult(False, "X48 coordinator runtime identity is missing or invalid")
        actual_missing = actual.missing_fields()
        if actual_missing:
            return ValidationResult(
                False, "X48 coordinator runtime identity incomplete: " + ", ".join(actual_missing)
            )
        mismatches = [
            name for name in (
                "instance_id", "instance_type", "vpc_id", "subnet_id",
                "availability_zone", "private_ip",
            )
            if getattr(expected, name) != getattr(actual, name)
        ]
        if mismatches:
            return ValidationResult(
                False, "X48 coordinator runtime identity mismatch: " + ", ".join(mismatches)
            )
        if worker.vpc_id != actual.vpc_id:
            return ValidationResult(
                False, "worker VPC does not match the authenticated X48 coordinator VPC"
            )
        return ValidationResult(True, "X48 coordinator identity and worker VPC match")

    def validate_runtime_roster(self) -> FleetValidationResult:
        reasons = list(self._roster_config.reasons)
        if not self._roster_config.eligible:
            return FleetValidationResult(False, tuple(reasons))

        for name, candidate in self._candidates.items():
            try:
                actual = self._identity_provider(name)
            except Exception as exc:  # fail closed on metadata/provider failure
                reasons.append(f"{name}: identity provider failed ({type(exc).__name__})")
                continue
            if actual is not None and not isinstance(actual, InstanceIdentity):
                reasons.append(f"{name}: identity provider returned an invalid type")
                continue
            result = validate_candidate(candidate, actual, Capability.OBSERVE)
            if not result.eligible:
                reasons.append(f"{name}: {result.reason}")

        return FleetValidationResult(not reasons, tuple(reasons))

    def authorize(self, pinned_name: str, capability: Capability) -> ValidationResult:
        roster = self.validate_runtime_roster()
        if not roster.eligible:
            return ValidationResult(
                False, "pinned fleet is not fully identity-verified: " + "; ".join(roster.reasons)
            )

        candidate = self._candidates.get(pinned_name)
        if candidate is None:
            return ValidationResult(False, f"{pinned_name!r} is not in the pinned x24 roster")
        if not isinstance(capability, Capability):
            return ValidationResult(False, "capability must be a Capability enum value")

        try:
            actual = self._identity_provider(pinned_name)
        except Exception as exc:
            return ValidationResult(
                False, f"{pinned_name}: identity provider failed ({type(exc).__name__})"
            )
        if actual is not None and not isinstance(actual, InstanceIdentity):
            return ValidationResult(False, f"{pinned_name}: identity provider returned an invalid type")
        if actual is None:
            return ValidationResult(False, f"{pinned_name}: worker is offline or runtime identity unavailable")

        try:
            evidence = self._evidence_provider(pinned_name)
        except Exception as exc:
            return ValidationResult(
                False, f"{pinned_name}: admission evidence provider failed ({type(exc).__name__})"
            )
        if evidence is None or not isinstance(evidence, AdmissionEvidence):
            return ValidationResult(False, f"{pinned_name}: admission evidence is missing or invalid")

        result = validate_candidate(candidate, actual, capability, evidence)
        if not result.eligible:
            return result

        # Keep the coordinator check last so the authenticated VPC binding is
        # as close as possible to the dispatch callback (TOCTOU minimization).
        if capability is not Capability.OBSERVE:
            coordinator_result = self._validate_coordinator_vpc(actual)
            if not coordinator_result.eligible:
                return coordinator_result
        return result

    def dispatch(
        self,
        dispatcher: Dispatcher,
        *,
        pinned_name: str,
        capability: Capability,
        args: Sequence[Any] = (),
        kwargs: Mapping[str, Any] | None = None,
    ) -> Any:
        """Authorize first; invoke the supplied dispatcher only on success."""
        result = self.authorize(pinned_name, capability)
        if not result.eligible:
            raise PermissionError(result.reason)
        return dispatcher(*args, **dict(kwargs or {}))
