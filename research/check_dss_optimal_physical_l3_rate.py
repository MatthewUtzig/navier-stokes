"""Exact-rational checks for the near-optimal moving-radius L3 transfer.

The analytic input is a uniform logarithmic profile-tail lower bound and an
exponentially decaying global L6 tracking error. This checker validates only
the rational onset inequalities and coefficient optimization.
"""
from fractions import Fraction as F


def _exact_fraction(value):
    if isinstance(value, bool) or not isinstance(value, (int, F)):
        raise ValueError("exact integer or Fraction input required")
    return F(value)


def _ceil_fraction(value):
    if value < 0:
        raise ValueError("nonnegative value required")
    return (value.numerator + value.denominator - 1) // value.denominator


def _ceil_nth_root_fraction(value, power):
    if value < 0 or type(power) is not int or power < 1:
        raise ValueError("nonnegative radicand and positive integer power required")
    if value == 0:
        return 0
    lo, hi = 0, 1
    while F(hi ** power) < value:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if F(mid ** power) >= value:
            hi = mid
        else:
            lo = mid
    return hi


def certified_onset(A_hi, c_lo, lambda_lo, kappa, theta, stability_start=0):
    """Smallest integer onset certified by the rational bounds and stability start."""
    A_hi, c_lo, lambda_lo, kappa, theta, stability_start = map(
        _exact_fraction, (A_hi, c_lo, lambda_lo, kappa, theta, stability_start)
    )
    if A_hi < 0 or c_lo <= 0 or lambda_lo <= 0 or stability_start < 0:
        raise ValueError("invalid one-sided enclosure or stability start")
    if not (0 < kappa < 2 * lambda_lo):
        raise ValueError("kappa must lie strictly between zero and 2 lambda")
    if not (0 < theta < 1):
        raise ValueError("theta must lie strictly between zero and one")

    gap = 2 * lambda_lo - kappa
    # log(1+s) <= 2 sqrt(s), s >= 1. This makes the profile
    # logarithm at least kappa*s once s >= (4/gap)^2.
    geometric_onset = _ceil_fraction((F(4) / gap) ** 2)
    # A/s <= theta*(c_lo*kappa*s)^(1/3) iff
    # A^3 <= theta^3*c_lo*kappa*s^4.
    error_ratio = A_hi ** 3 / (theta ** 3 * c_lo * kappa)
    error_onset = _ceil_nth_root_fraction(error_ratio, 4)
    return max(1, _ceil_fraction(stability_start), geometric_onset, error_onset)


def lower_coefficient(c_lo, kappa, theta):
    c_lo, kappa, theta = map(_exact_fraction, (c_lo, kappa, theta))
    if c_lo <= 0 or kappa <= 0 or not (0 < theta < 1):
        raise ValueError("invalid lower-bound parameters")
    return (1 - theta) ** 3 * c_lo * kappa


def check_onset_certificate():
    cases = [
        (F(5, 3), F(2, 7), F(3, 5), F(1), F(1, 4)),
        (F(7, 5), F(3, 8), F(2, 3), F(5, 4), F(1, 5)),
        (F(1, 2), F(5, 9), F(4, 5), F(3, 2), F(1, 3)),
        (F(9, 4), F(7, 10), F(1), F(19, 10), F(1, 8)),
    ]
    for A, c, lam, kappa, theta in cases:
        s0 = certified_onset(A, c, lam, kappa, theta)
        gap = 2 * lam - kappa
        assert F(s0) >= (F(4) / gap) ** 2
        assert A ** 3 <= theta ** 3 * c * kappa * s0 ** 4
        for s in (s0, s0 + 1, 2 * s0, s0 + 17):
            # Exact form of gap*sqrt(s) >= 4, avoiding floating point.
            assert gap ** 2 * s >= 16
            assert A ** 3 <= theta ** 3 * c * kappa * s ** 4
            assert lower_coefficient(c, kappa, theta) <= 2 * c * lam
        # Minimality: at least one sufficient inequality fails at s0-1.
        if s0 > 1:
            prev = s0 - 1
            assert (
                F(prev) < (F(4) / gap) ** 2
                or A ** 3 > theta ** 3 * c * kappa * prev ** 4
            )

    delayed = certified_onset(F(1), F(1), F(1), F(1), F(1, 2), F(1001, 2))
    assert delayed == 501


def check_sharp_asymptotic_coefficient():
    c, lam = F(2, 7), F(3, 5)
    target = 2 * c * lam
    epsilons = (F(1, 5), F(1, 10), F(1, 100), F(1, 1000))
    coefficients = []
    for eps in epsilons:
        kappa = 2 * lam - eps
        theta = eps
        coefficients.append(lower_coefficient(c, kappa, theta))
    assert all(a < b for a, b in zip(coefficients, coefficients[1:]))
    assert coefficients[-1] < target
    assert target - coefficients[-1] < F(1, 100)
    assert all(0 < k < 2 * lam for k in (2 * lam - e for e in epsilons))


def check_invalid_inputs_fail_closed():
    invalid = [
        (F(1), F(0), F(1), F(1), F(1, 2)),
        (F(1), F(1), F(1), F(2), F(1, 2)),
        (F(1), F(1), F(1), F(1), F(0)),
        (F(-1), F(1), F(1), F(1), F(1, 2)),
        (1.0, F(1), F(1), F(1), F(1, 2)),
    ]
    for args in invalid:
        try:
            certified_onset(*args)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid parameters accepted: {args}")
    try:
        certified_onset(F(1), F(1), F(1), F(1), F(1, 2), stability_start=1.0)
    except ValueError:
        pass
    else:
        raise AssertionError("floating-point stability start was accepted")


def main():
    check_onset_certificate()
    check_sharp_asymptotic_coefficient()
    check_invalid_inputs_fail_closed()
    print("PASS: exact-rational onset inequalities for moving-radius L3 transfer")
    print("PASS: certified coefficients approach the sharp limit 2*c0*lambda")
    print("PASS: invalid profile/stability enclosures fail closed")
    print("LIMIT: profile tail, nonlinear stability, and certificate inputs remain external")


if __name__ == "__main__":
    main()
