#!/usr/bin/env python3
"""Exact-rational checks for the residual-aware temporal enstrophy closure.

Checks finite-sample algebra, residual norm budgets, endpoint corrections,
weighted Jensen, and Sobolev exponent bookkeeping. It does not verify the
profile PDE, spatial tails, or a numerical certificate.
"""
from fractions import Fraction as F


def mean(values):
    if not values:
        raise ValueError("empty sample")
    return sum(values, F(0)) / len(values)


def residual_allowance(x, y, eps_curl, eps_projected):
    if not (len(x) == len(y) == len(eps_curl) == len(eps_projected)):
        raise ValueError("incompatible residual samples")
    if any(v <= 0 for v in x + y):
        raise ValueError("X and Y must be positive")
    if any(v < 0 for v in eps_curl + eps_projected):
        raise ValueError("residual norms must be nonnegative")
    return tuple(min(a * c, b * p)
                 for a, b, c, p in zip(x, y, eps_curl, eps_projected))


def enstrophy_source(nu, a, b, bprime):
    if nu <= 0 or not (len(a) == len(b) == len(bprime)):
        raise ValueError("invalid viscosity or sample lengths")
    if any(v < 0 for v in a) or any(v <= 0 for v in b):
        raise ValueError("A must be nonnegative and B positive")
    return tuple(nu * av + bv / 4 + bp / 2
                 for av, bv, bp in zip(a, b, bprime))


def residual_moment(f, eta, b, q):
    if not F(1) <= q <= F(4):
        raise ValueError("q must lie in [1, 4]")
    if not (len(f) == len(eta) == len(b)) or any(v <= 0 for v in b):
        raise ValueError("invalid samples or nonpositive B")
    return mean(tuple(max(fv - ev, F(0)) ** q / bv ** (q - 1)
                      for fv, ev, bv in zip(f, eta, b)))


def mean_lower_bound(f, eta, b, q):
    hbar = mean(tuple(fv - ev for fv, ev in zip(f, eta)))
    bbar = mean(b)
    return max(hbar, F(0)) ** q / bbar ** (q - 1)


def check_pointwise_dual_residual_bound():
    x = (F(1), F(2), F(3))
    y = (F(2), F(1), F(2))
    eps_curl = (F(1, 10), F(1, 20), F(1, 10))
    eps_projected = (F(1, 20), F(1, 10), F(1, 20))
    eta = residual_allowance(x, y, eps_curl, eps_projected)
    for a, b, c, d, e in zip(eta, x, y, eps_curl, eps_projected):
        assert a <= b * d
        assert a <= c * e

    # Any admissible signed residual pairing lies in [-eta, eta].
    delta = (F(-1, 20), F(1, 20), F(-1, 10))
    for d, e in zip(delta, eta):
        assert abs(d) <= e


def check_weighted_temporal_jensen():
    x = (F(1), F(2), F(1))
    y = (F(2), F(1), F(3))
    b = tuple(v * v for v in x)
    a = tuple(v * v for v in y)
    bprime = (F(0), F(1), F(-1))
    eta = (F(1, 20), F(1, 10), F(1, 20))
    f = enstrophy_source(F(1), a, b, bprime)
    assert mean(tuple(fv - ev for fv, ev in zip(f, eta))) > 0
    for q in (F(1), F(2), F(3), F(4)):
        local = residual_moment(f, eta, b, q)
        averaged = mean_lower_bound(f, eta, b, q)
        assert local >= averaged

    # Zero residual recovers the exact-profile temporal Jensen bound.
    zero = (F(0), F(0), F(0))
    for q in (F(1), F(2), F(3), F(4)):
        assert residual_moment(f, zero, b, q) >= mean_lower_bound(f, zero, b, q)


def check_rms_residual_cauchy_bounds():
    x = (F(1), F(2), F(3))
    y = (F(2), F(1), F(2))
    b = tuple(v * v for v in x)
    a = tuple(v * v for v in y)
    eps_curl = (F(1, 10), F(1, 20), F(1, 10))
    eps_projected = (F(1, 20), F(1, 10), F(1, 20))
    eta = residual_allowance(x, y, eps_curl, eps_projected)
    # Squared form of mean(eta) <= sqrt(mean(B) mean(eps_curl^2)).
    assert mean(eta) ** 2 <= mean(b) * mean(tuple(v * v for v in eps_curl))
    # Dual velocity-residual bound.
    assert mean(eta) ** 2 <= mean(a) * mean(tuple(v * v for v in eps_projected))


def check_finite_window_endpoint():
    nu = F(2, 3)
    a = (F(1), F(2), F(3), F(4))
    b = (F(2), F(3), F(4), F(5))
    bprime = (F(1, 4), F(1, 4), F(1, 4), F(1, 4))
    eta = (F(1, 10), F(1, 10), F(1, 10), F(1, 10))
    f = enstrophy_source(nu, a, b, bprime)
    length = F(4)
    b_start, b_end = F(1), F(2)
    endpoint = (b_end - b_start) / (2 * length)
    expected_fbar = nu * mean(a) + mean(b) / 4 + endpoint
    assert mean(f) == expected_fbar
    assert mean(tuple(v - e for v, e in zip(f, eta))) == expected_fbar - mean(eta)
    for q in (F(1), F(2), F(3), F(4)):
        assert residual_moment(f, eta, b, q) >= mean_lower_bound(f, eta, b, q)


def check_large_residual_is_fail_closed():
    f = (F(1), F(2), F(3))
    b = (F(1), F(1), F(1))
    eta = (F(4), F(4), F(4))
    for q in (F(1), F(2), F(3), F(4)):
        assert mean_lower_bound(f, eta, b, q) == 0
        assert residual_moment(f, eta, b, q) == 0


def check_sobolev_exponents():
    expected = {
        F(1): (F(12, 5), F(1, 4), F(3, 2), F(3, 2)),
        F(2): (F(3), F(1, 2), F(1), F(3)),
        F(3): (F(4), F(3, 4), F(1, 2), F(9, 2)),
        F(4): (F(6), F(1), F(0), F(6)),
    }
    for q, row in expected.items():
        r = F(12) / (6 - q)
        theta = q / 4
        assert (r, theta, 2 - q / 2, 3 * q / 2) == row
        assert q / 6 + 2 / r == 1
        assert 1 / r == (1 - theta) / 2 + theta / 6


def main():
    check_pointwise_dual_residual_bound()
    check_weighted_temporal_jensen()
    check_rms_residual_cauchy_bounds()
    check_finite_window_endpoint()
    check_large_residual_is_fail_closed()
    check_sobolev_exponents()
    print("PASS: dual curl/velocity residual allowance and signed-pairing bounds")
    print("PASS: residual-aware weighted Jensen for q=1,2,3,4")
    print("PASS: exact-profile zero-residual reduction")
    print("PASS: RMS residual Cauchy budgets in both dual forms")
    print("PASS: finite-window endpoint enstrophy correction")
    print("PASS: large-residual fail-closed behavior")
    print("PASS: exact Sobolev interpolation exponents")
    print("SCOPE: algebraic a posteriori estimate only; no profile or blow-up proof")


if __name__ == "__main__":
    main()
