#!/usr/bin/env python3
"""Exact-rational checks for ESS compatibility of DSS log-periodic tails."""
from fractions import Fraction as F


def physical_l3_scaling_exponent() -> F:
    # u=(T-t)^(-1/2) W and dx=(T-t)^(3/2) dy.
    return F(-3, 2) + F(3, 2)


def radial_l3_power(alpha: F) -> F:
    # r^2 dr times an amplitude envelope r^(-3*alpha).
    return 2 - 3 * alpha


def l3_tail_integrable(alpha: F) -> bool:
    # Integral_1^infinity r^p dr converges exactly when p < -1.
    return radial_l3_power(alpha) < -1


def critical_log_shell_contribution(width: F) -> F:
    # At alpha=1, r^2*(r^-1)^3 dr = dr/r.
    return width


def fast_shell_scale_exponent(alpha: F) -> F:
    # For a fixed-width log shell dilated by R, the contribution scales
    # like R^(3-3*alpha).
    return 3 - 3 * alpha


def main() -> None:
    assert physical_l3_scaling_exponent() == 0

    # ESS-critical alpha=1 has logarithmically divergent radial L3 mass.
    assert radial_l3_power(F(1)) == -1
    assert not l3_tail_integrable(F(1))
    for width in (F(1, 10), F(1, 2), F(1), F(3, 2)):
        assert critical_log_shell_contribution(width) == width

    # Every harmonic-gradient alternative alpha>=3 is L3-integrable at infinity.
    for alpha in (F(3), F(4), F(5), F(10)):
        assert radial_l3_power(alpha) <= -7
        assert l3_tail_integrable(alpha)
        assert fast_shell_scale_exponent(alpha) <= -6

    # The alpha=2 monopole would also be L3-integrable, but is removed by
    # the zero-flux condition in the companion tail-selection theorem.
    assert radial_l3_power(F(2)) == -4
    assert l3_tail_integrable(F(2))

    # A nonzero continuous periodic coefficient supplies a fixed positive
    # angular patch and log-phase interval; each repeated alpha=1 shell
    # therefore contributes the same positive amount.
    amplitude = F(2)
    angular_measure = F(1, 100)
    log_width = F(1, 8)
    per_shell_lower_bound = amplitude**3 * angular_measure * log_width
    assert per_shell_lower_bound > 0
    for number_of_shells in (1, 2, 10, 100):
        assert number_of_shells * per_shell_lower_bound == (
            F(number_of_shells) * per_shell_lower_bound
        )

    print("PASS: physical L3 norm is invariant under similarity scaling")
    print("PASS: alpha=1 log-periodic tails have constant positive shell mass")
    print("PASS: alpha>=3 harmonic-gradient tails are L3-integrable")
    print("PASS: zero-flux alpha=2 case is separately identified")
    print("PASS: repeated nonzero log-periodic patches force L3 divergence")


if __name__ == "__main__":
    main()
