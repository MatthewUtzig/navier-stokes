#!/usr/bin/env python3
"""Exact-rational checks for DSS_PERIOD_AVERAGED_L3_TAIL_TRANSFER.md.

Checks only exponent/volume bookkeeping and the measure-theoretic constants.
It does not verify the profile tail theorem, transfer estimate, DSS recurrence,
or Navier-Stokes PDE.
"""
from fractions import Fraction as F


def choose_gamma(kappa: F) -> F:
    if kappa <= 0:
        raise ValueError("the transfer decay exponent must be positive")
    return min(kappa, F(1, 4))


def phase_measure_fraction(b3: F, upper: F) -> F:
    if b3 <= 0 or upper < b3:
        raise ValueError("require 0 < period-mean lower coefficient <= phasewise upper")
    return b3 / (2 * upper - b3)


def check_growth_rates() -> int:
    cases = (
        F(1, 64),
        F(1, 32),
        F(1, 16),
        F(1, 8),
        F(1, 4),
        F(1, 2),
        F(1),
        F(3, 2),
        F(4),
    )
    for kappa in cases:
        gamma = choose_gamma(kappa)
        transfer_decay = kappa - gamma / 2
        physical_shrink = F(1, 2) - gamma
        assert gamma > 0
        assert gamma < 2 * kappa
        assert gamma < F(1, 2)
        assert transfer_decay > 0
        assert physical_shrink > 0
        assert transfer_decay >= min(kappa / 2, F(1, 8))
        assert physical_shrink >= F(1, 4)
    return len(cases)


def check_phase_measure_fraction() -> int:
    cases = (
        F(1, 100),
        F(1, 20),
        F(1, 10),
        F(1, 2),
        F(1),
    )
    upper = F(1)
    for b3 in cases:
        delta = phase_measure_fraction(b3, upper)
        assert 0 < delta <= 1
        # Equality in the two-level extremizer used by the phase-measure proof.
        assert b3 == (b3 / 2) * (1 - delta) + upper * delta
    return len(cases)


def check_volume_and_similarity_scaling() -> None:
    # In 3D, |A_R|^(1/6) scales like R^(3/6) = R^(1/2).
    assert F(3) * F(1, 6) == F(1, 2)

    # Critical L3 scaling: (mu^(1/2))^3 times dy=mu^(-3/2) dx.
    assert F(3, 2) - F(3, 2) == 0

    # Minkowski's half-norm loss cubes to 1/8; with the profile half-mass
    # threshold b3/2 this gives the transferred b3/16 coefficient.
    assert F(1, 2) ** 3 == F(1, 8)
    assert F(1, 2) ** 3 * F(1, 2) == F(1, 16)

    # With R_n = R_* exp(gamma s_n), log(R_n/R_*) = gamma s_n.
    for gamma in (F(1, 64), F(1, 8), F(1, 4)):
        for s_n in (F(8), F(16), F(32), F(64)):
            assert gamma * s_n > 0


def check_invalid_inputs() -> None:
    for kappa in (F(0), F(-1, 16), F(-1)):
        try:
            choose_gamma(kappa)
        except ValueError:
            pass
        else:
            raise AssertionError(f"nonpositive kappa accepted: {kappa}")

    try:
        phase_measure_fraction(F(2), F(1))
    except ValueError:
        pass
    else:
        raise AssertionError("incompatible phase-mean lower/upper bounds accepted")


def main() -> None:
    count = check_growth_rates()
    phase_cases = check_phase_measure_fraction()
    check_volume_and_similarity_scaling()
    check_invalid_inputs()
    print(f"PASS: {count} exact-rational transfer-decay and physical-shrink cases")
    print(f"PASS: {phase_cases} exact-rational positive-measure phase fractions")
    print("PASS: finite-volume L6-to-L3 loss is R^(1/2) in three dimensions")
    print("PASS: critical L3 similarity scaling has zero net power")
    print("PASS: transferred phasewise lower-bound coefficient is b3/16")
    print("PASS: gamma=min(kappa,1/4) is admissible for every tested kappa>0")


if __name__ == "__main__":
    main()
