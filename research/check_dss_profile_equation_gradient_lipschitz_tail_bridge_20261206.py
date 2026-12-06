#!/usr/bin/env python3
"""Exact-rational regression for the profile-equation Lipschitz tail bridge."""
from fractions import Fraction as F


def derivative_budget(nu: F, d3: F, nonlinear: F, m: F,
                      weighted: F, pressure_hessian: F) -> F:
    values = (nu, d3, nonlinear, m, weighted, pressure_hessian)
    if not all(isinstance(x, F) for x in values):
        raise TypeError("all norm bounds must be Fractions")
    if nu <= 0 or m <= 0 or min(d3, nonlinear, weighted, pressure_hessian) < 0:
        raise ValueError("viscosity and M must be positive; other bounds nonnegative")
    return nu * d3 + nonlinear + m + weighted / 2 + pressure_hessian


def tail_radius(A: F, M: F, D: F, P: F) -> F:
    if not all(isinstance(x, F) for x in (A, M, D, P)):
        raise TypeError("A, M, D, P must be Fractions")
    if min(A, M, D, P) <= 0:
        raise ValueError("A, M, D, P must be positive")
    return min(P / 2, A / (4 * M * D))


def periodic_tail_lower(A: F, M: F, D: F, P: F) -> F:
    return A * tail_radius(A, M, D, P)


def interval_tail_lower(A: F, M: F, D: F, P: F) -> F:
    return periodic_tail_lower(A, M, D, P) / 2


def check_pressure_multiplier_contraction() -> None:
    # Rational unit vector omega and symmetric rational tensors T.
    omega = (F(3, 5), F(4, 5), F(0))
    assert sum(x * x for x in omega) == 1
    tensors = (
        ((F(2), F(1), F(0)), (F(1), F(-1), F(3)), (F(0), F(3), F(4))),
        ((F(1, 2), F(-2), F(1)), (F(-2), F(3), F(0)), (F(1), F(0), F(-1))),
        ((F(0), F(0), F(0)), (F(0), F(0), F(0)), (F(0), F(0), F(0))),
    )
    for T in tensors:
        contraction = sum(omega[i] * T[i][j] * omega[j]
                          for i in range(3) for j in range(3))
        frobenius_sq = sum(T[i][j] ** 2 for i in range(3) for j in range(3))
        assert contraction ** 2 <= frobenius_sq


def main() -> None:
    # The exact profile-equation budget in (3).
    nu, d3, nonlinear, m, weighted, pressure = (
        F(1, 2), F(2), F(5), F(3), F(4), F(6)
    )
    D = derivative_budget(nu, d3, nonlinear, m, weighted, pressure)
    assert D == 17

    A, M = F(6), F(3)
    cases = (
        (F(4), "small"),
        (F(1, 10_000), "saturated"),
        (F(1, 17), "threshold"),
    )
    checked = 0
    for P, expected in cases:
        delta = tail_radius(A, M, D, P)
        E_min = periodic_tail_lower(A, M, D, P)
        assert E_min == 2 * interval_tail_lower(A, M, D, P)
        if A / (4 * M * D) < P / 2:
            branch = "small"
            assert E_min == A ** 2 / (4 * M * D)
            assert A ** 2 <= 4 * M * D * (E_min + F(1, 11))
        elif A / (4 * M * D) > P / 2:
            branch = "saturated"
            assert E_min == A * P / 2
            assert A <= 2 * (E_min + F(1, 11)) / P
        else:
            branch = "threshold"
            assert E_min == A * P / 2 == A ** 2 / (4 * M * D)
        assert branch == expected
        print(f"PASS {branch}: P={P}, D={D}, delta={delta}, E_min={E_min}")
        checked += 1

    check_pressure_multiplier_contraction()
    invalid = (
        (F(0), F(1), F(0), F(1), F(0), F(0)),
        (F(1), F(0), F(0), F(0), F(0), F(0)),
        (F(1), F(1), F(-1), F(1), F(0), F(0)),
    )
    for args in invalid:
        try:
            derivative_budget(*args)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid derivative budget accepted: {args}")
    try:
        derivative_budget(1.0, F(1), F(1), F(1), F(1), F(1))
    except TypeError:
        pass
    else:
        raise AssertionError("non-rational derivative budget accepted")

    print(f"PASS {checked} exact-rational tail branches; "
          "pressure multiplier contraction; 4 invalid inputs rejected")


if __name__ == "__main__":
    main()
