#!/usr/bin/env python3
"""Exact-rational checks for homogeneous Sobolev transfer scaling."""
from fractions import Fraction as Q


def check_exponent_identity() -> int:
    cases = 0
    for sigma in (Q(0), Q(1, 8), Q(1, 4), Q(3, 8), Q(49, 100)):
        for delta_fraction in (Q(0), Q(1, 4), Q(1, 2), Q(3, 4)):
            delta = (Q(1, 2) + sigma) * delta_fraction
            a = Q(1, 2) + sigma - delta
            kappa = Q(1, 4) + sigma / 2 - delta / 2
            assert a > 0
            assert kappa > 0
            assert a == 2 * kappa
            cases += 1
    return cases


def check_weighted_tail_integrability() -> int:
    cases = 0
    for sigma in (Q(0), Q(1, 8), Q(1, 4), Q(3, 8)):
        boundary = Q(1, 2) + sigma
        for fraction in (Q(0), Q(1, 3), Q(2, 3), Q(9, 10)):
            delta = boundary * fraction
            exponent = 2 * delta - 2 - 2 * sigma
            assert exponent < -1
            cases += 1
        exponent_at_boundary = 2 * boundary - 2 - 2 * sigma
        assert exponent_at_boundary == -1
    return cases


def check_coefficient_invariance() -> int:
    cases = 0
    for alpha in (Q(1, 5), Q(1, 2), Q(3, 2), Q(7, 3)):
        for sigma in (Q(0), Q(1, 8), Q(1, 4), Q(3, 8)):
            for delta_fraction in (Q(0), Q(1, 3), Q(2, 3), Q(9, 10)):
                delta = (Q(1, 2) + sigma) * delta_fraction
                a = Q(1, 2) + sigma - delta
                kappa_limit = Q(1, 4) + sigma / 2 - delta / 2
                assert kappa_limit / a == Q(1, 2)
                for stability_fraction in (Q(1, 2), Q(3, 4), Q(9, 10), Q(99, 100)):
                    kappa = kappa_limit * stability_fraction
                    coefficient = alpha * kappa / a
                    assert coefficient == alpha * stability_fraction / 2
                    assert coefficient < alpha / 2
                    cases += 1
    return cases


def check_invalid_ranges() -> int:
    for sigma in (Q(0), Q(1, 8), Q(1, 4), Q(3, 8)):
        boundary = Q(1, 2) + sigma
        for delta in (boundary, boundary + Q(1, 10)):
            a = Q(1, 2) + sigma - delta
            exponent = 2 * delta - 2 - 2 * sigma
            assert a <= 0
            assert exponent >= -1
    return 8


def main() -> None:
    exponent_cases = check_exponent_identity()
    tail_cases = check_weighted_tail_integrability()
    coefficient_cases = check_coefficient_invariance()
    invalid_cases = check_invalid_ranges()
    print("Homogeneous Sobolev transfer scaling: exact-rational checks passed")
    print(f"exponent identity cases: {exponent_cases}")
    print(f"weighted-tail integrability cases: {tail_cases}")
    print(f"coefficient invariance cases: {coefficient_cases}")
    print(f"invalid-range cases: {invalid_cases}")


if __name__ == "__main__":
    main()
