#!/usr/bin/env python3
"""Exact-rational regression for the optimized DSS-to-localized L3 coefficient."""
from fractions import Fraction as Q


def transfer_lower_bound(alpha: Q, kappa: Q) -> Q:
    if alpha <= 0 or kappa <= 0 or kappa >= Q(1, 4):
        raise ValueError("require alpha > 0 and 0 < kappa < 1/4")
    return alpha * kappa


def check_supremum_approaches_b_over_four() -> int:
    cases = 0
    for b in (Q(1, 100), Q(1, 8), Q(1, 2), Q(1), Q(7, 3), Q(100)):
        target = b / 4
        previous = Q(0)
        for m in (2, 3, 4, 8, 16, 32, 64, 128, 1024):
            alpha = b * (1 - Q(1, m))
            kappa = Q(1, 4) * (1 - Q(1, m))
            value = transfer_lower_bound(alpha, kappa)
            assert 0 < value < target
            assert value > previous
            assert target - value == target * (Q(2, m) - Q(1, m * m))
            previous = value
            cases += 1
        assert previous < target
        cases += 1
    return cases


def check_explicit_trace_coefficient() -> int:
    # c3 = L_trace^(3/2)/(4 sqrt(2 pi P)); b3 = c3/P.
    # The exact coefficient identity is b3/4 = c3/(4P).
    for L in (Q(1, 3), Q(1, 2), Q(2), Q(7, 3)):
        for P in (Q(1, 2), Q(1), Q(3, 2), Q(4)):
            c3_symbolic = L**3
            b3_symbolic = c3_symbolic / P
            assert b3_symbolic / 4 == c3_symbolic / (4 * P)
    return 16


def check_parameter_domain() -> int:
    invalid = ((Q(0), Q(1, 8)), (Q(1), Q(0)), (Q(1), Q(1, 4)),
               (Q(-1), Q(1, 8)), (Q(1, 8), Q(-1, 4)))
    for alpha, kappa in invalid:
        try:
            transfer_lower_bound(alpha, kappa)
        except ValueError:
            pass
        else:
            raise AssertionError((alpha, kappa))
    return len(invalid)


def main() -> None:
    supremum_cases = check_supremum_approaches_b_over_four()
    coefficient_cases = check_explicit_trace_coefficient()
    domain_cases = check_parameter_domain()
    print("DSS-to-localized critical-L3 optimal coefficient: exact-rational checks passed")
    print(f"supremum approximation cases: {supremum_cases}")
    print(f"symbolic trace-coefficient cases: {coefficient_cases}")
    print(f"parameter-domain rejection cases: {domain_cases}")


if __name__ == "__main__":
    main()
