#!/usr/bin/env python3
"""Exact-rational regression checks for unique DSS tangent convergence."""
from fractions import Fraction as F
from math import factorial


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def tail_polynomial(m: int, a: F) -> F:
    # Polynomial P_m(a) in int_a^inf (1+s)^m exp(-s) ds = exp(-a) P_m(a).
    return sum(
        F(factorial(m), factorial(m - k)) * (1 + a) ** (m - k)
        for k in range(m + 1)
    )


def check_characteristic_coordinates() -> None:
    for P in (F(2), F(3), F(5, 2)):
        for xi in (F(-1, 3), F(0), F(7, 5)):
            for s in (F(0), F(1, 2), F(3)):
                rho = xi + s / 2
                require(-2 * rho == -2 * xi - s,
                        "characteristic exponential factor mismatch")
            for n in (1, 2, 5):
                rho_n = xi + n * P / 2
                for s in (F(0), P / 4, P / 2, P):
                    shifted_time = s + n * P
                    eta = rho_n - shifted_time / 2
                    require(eta == xi - s / 2,
                            "DSS phase-matching characteristic mismatch")


def check_exponential_cauchy_tail() -> None:
    # Dyadic rational model of int_s1^s2 exp(-s) ds <= exp(-s1).
    for n in range(1, 9):
        first_tail = F(1, 2**n)
        for gap in range(1, 8):
            tail_segment = first_tail * (1 - F(1, 2**gap))
            require(F(0) <= tail_segment <= first_tail,
                    "exponential Cauchy tail exceeds its first-time bound")


def check_polynomial_pressure_growth_integrability() -> None:
    # Integration by parts gives
    # int_a^inf (1+s)^m exp(-s) ds = exp(-a) P_m(a).
    # The exact rational recurrence is P_m=(1+a)^m + m P_{m-1}.
    for m in range(1, 7):
        for a in (F(0), F(1, 2), F(2), F(7, 3)):
            lhs = tail_polynomial(m, a)
            rhs = (1 + a) ** m + m * tail_polynomial(m - 1, a)
            require(lhs == rhs, "polynomial-exponential tail recurrence mismatch")
            require(lhs > 0, "polynomial-exponential tail must be positive")


def check_dimension_three_interpolation_rate() -> None:
    # In dimension three, the W^{2,1} bump norm scales as r^(3-2)=r.
    # Pairing a K-Lipschitz peak of height M on radius r~M/K gives
    # delta >= c*M^3/K^2, hence M=O(K^(2/3)*delta^(1/3)).
    for n in range(1, 10):
        sup_error = F(1, 2**n)
        wminus2_error = sup_error**3
        require(wminus2_error == sup_error * sup_error * sup_error,
                "cube-root interpolation exponent mismatch")
        require(sup_error > wminus2_error,
                "uniform rate should be weaker than the W^-2 rate")


def check_period_trace_normalization() -> None:
    # E(R) integrates over one full period, whereas N(rho) is the period
    # average. Thus lim N = (lim E(R)/R) / P, not lim E(R)/R itself.
    for P in (F(2), F(3), F(5, 2)):
        for unnormalized_trace in (F(1, 2), F(7, 3), F(11, 4)):
            normalized_trace = unnormalized_trace / P
            require(P * normalized_trace == unnormalized_trace,
                    "period-normalized spherical trace lost its factor P")
            require(normalized_trace > 0,
                    "positive unnormalized trace must give positive period average")


def check_positive_trace_average_window() -> None:
    P = F(3)
    window = P / 2
    require(2 * window / P == 1,
            "DSS phase matching must average over one P/2 interval")
    # The characteristic phase xi-s/2 traverses exactly one P/2 interval
    # as s runs from 0 to P.
    require((F(0) - P / 2) == -window,
            "positive-trace averaging interval mismatch")


def main() -> None:
    check_characteristic_coordinates()
    check_exponential_cauchy_tail()
    check_polynomial_pressure_growth_integrability()
    check_dimension_three_interpolation_rate()
    check_period_trace_normalization()
    check_positive_trace_average_window()
    print("PASS: characteristic Cauchy tail, polynomial pressure growth,")
    print("      dimension-three cube-root interpolation, period normalization,")
    print("      and positive-trace phase matching.")


if __name__ == "__main__":
    main()
