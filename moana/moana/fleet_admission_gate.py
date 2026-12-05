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
Dispatcher = Callable[..., Any]


class FleetAdmissionGate:
    """Require the full pinned roster and per-task admission before dispatch.

    Providers must obtain fresh worker identity and admission evidence at
    call time. This adapter performs no network access and starts no jobs
    unless the caller explicitly invokes dispatch().
    """

    def __init__(
        self,
        candidates: Sequence[Candidate],
        identity_provider: IdentityProvider,
        evidence_provider: EvidenceProvider,
    ) -> None:
        self._candidates = {candidate.pinned_name: candidate for candidate in candidates}
        self._identity_provider = identity_provider
        self._evidence_provider = evidence_provider
        self._roster_config = validate_roster(candidates)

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

        try:
            actual = self._identity_provider(pinned_name)
            evidence = self._evidence_provider(pinned_name)
        except Exception as exc:
            return ValidationResult(
                False, f"{pinned_name}: admission evidence provider failed ({type(exc).__name__})"
            )
        if actual is not None and not isinstance(actual, InstanceIdentity):
            return ValidationResult(False, f"{pinned_name}: identity provider returned an invalid type")
        if evidence is None or not isinstance(evidence, AdmissionEvidence):
            return ValidationResult(False, f"{pinned_name}: admission evidence is missing or invalid")

        return validate_candidate(candidate, actual, capability, evidence)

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
