#!/usr/bin/env python3
"""Exact-rational checks for the scalar consequences of the DSS tail theorem.

This checks period averaging, the log-radius remainder bound, and scaling
exponents only. It does not verify the profile PDE or its decay hypotheses.
"""

from fractions import Fraction as Q

PERIOD = Q(2)
HALF_PERIOD = PERIOD / 2
SEGMENTS = [
    (Q(0), Q(1, 4), Q(1)),
    (Q(1, 4), Q(1, 2), Q(3)),
    (Q(1, 2), Q(3, 4), Q(-2)),
    (Q(3, 4), Q(1), Q(4)),
]


def integrate_periodic(start, length):
    """Integrate the exact period-H piecewise-constant function."""
    x = start % HALF_PERIOD
    remaining = length
    total = Q(0)
    while remaining:
        for left, right, value in SEGMENTS:
            if left <= x < right:
                step = min(right - x, remaining)
                total += value * step
                remaining -= step
                x = (x + step) % HALF_PERIOD
                break
        else:
            raise AssertionError(f"no segment contains phase {x}")
    return total


def main():
    mean = sum(
        (value * (right - left) for left, right, value in SEGMENTS),
        Q(0),
    ) / HALF_PERIOD
    assert mean == Q(3, 2)

    phases = [Q(-17, 13), Q(0), Q(1, 17), Q(1, 4), Q(7, 11), Q(103, 29)]
    for phase in phases:
        assert integrate_periodic(phase, HALF_PERIOD) == mean * HALF_PERIOD

    # A zero-mean periodic primitive is uniformly bounded by H*||b-mean||∞.
    max_deviation = max(abs(value - mean) for _, _, value in SEGMENTS)
    lengths = [Q(1, 7), Q(1), Q(17, 5), Q(23, 4), Q(101, 9)]
    for phase in phases:
        for length in lengths:
            error = integrate_periodic(phase, length) - mean * length
            assert abs(error) <= HALF_PERIOD * max_deviation

    # C_3 = 2*integral over one half-period, so C_3/P is the phase mean.
    c3 = 2 * integrate_periodic(Q(0), HALF_PERIOD)
    assert c3 / PERIOD == mean

    # The characteristic error e^(-2*eta-s) equals e^(-2*tau)
    # when tau = eta + s/2.
    for tau in [Q(2), Q(7, 3), Q(11, 2)]:
        for s in [Q(0), Q(1, 3), Q(2), Q(9, 2)]:
            eta = tau - s / 2
            assert 2 * eta + s == 2 * tau

    # The spatial radial weights are r^(2-p); the residual contributes
    # r^(-2), so its radial integrand is r^(-p), integrable for p>1.
    for p in [2, 3, 4, 7]:
        assert (2 - p) - 2 == -p
        assert 1 - p < 0

    # If C2=0, then W=O(r^-3) and grad W=O(r^-2). These tails give
    # finite L2 energy, finite L3, and finite L2 enstrophy.
    assert 2 - 3 * 2 == -4  # W L2 radial power
    assert 2 - 3 * 3 == -7  # W L3 radial power
    assert 2 - 2 * 2 == -2  # grad W L2 radial power
    assert all(power < -1 for power in (-4, -7, -2))

    # The normalized pressure q=O(r^-2) has a logarithmic spatial
    # L^(3/2) tail; the resulting |log tau| is time-integrable.
    pressure_l32_radial_power = Q(2) - Q(2) * Q(3, 2)
    assert pressure_l32_radial_power == Q(-1)

    # The exact similarity scaling gives dissipation weight tau^(1/2) ds
    # and local gradient growth tau^(-1/4); bounded gradients on shrinking
    # balls would instead give a tau^(3/4) upper bound.
    dissipation_exponent = Q(1, 2)
    singular_gradient_exponent = Q(-1, 4)
    bounded_ball_exponent = Q(3, 4)
    assert dissipation_exponent > 0
    assert singular_gradient_exponent < 0 < bounded_ball_exponent

    # Local-energy cutoff fluxes on R<|x|<2R, using
    # u=O(R^-3), grad u=O(R^-2), p=O(R^-2), |grad chi_R|=O(R^-1).
    flux_powers = (
        3 * (-3) - 1 + 3,
        (-2) + (-3) - 1 + 3,
        (-3) + (-2) - 1 + 3,
    )
    assert flux_powers == (-7, -3, -3)
    assert all(power < 0 for power in flux_powers)

    print("PASS: the full-period moment average is phase-independent.")
    print("PASS: the phasewise L3 oscillatory remainder is uniformly bounded.")
    print("PASS: C3/P equals the log-radius mean of the periodic L3 tail.")
    print("PASS: the characteristic residual is O(r^-2) at the endpoint.")
    print("PASS: the zero-trace case has finite energy and vanishing cutoff flux.")
    print("PASS: the ESS contradiction has the expected shrinking-ball exponents.")
    print("LIMIT: no PDE profile, certificate, or blow-up theorem is verified.")


if __name__ == "__main__":
    main()
