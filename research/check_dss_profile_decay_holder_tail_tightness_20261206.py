#!/usr/bin/env python3
"""Exact-rational checks for the pressure-free H^-1/H^1 tail bridge."""
from fractions import Fraction as F
from math import factorial


def beta_integral(a: int, b: int) -> F:
    if type(a) is not int or type(b) is not int or a < 1 or b < 1:
        raise ValueError("positive integer beta parameters required")
    return F(factorial(a - 1) * factorial(b - 1),
             factorial(a + b - 1))


def derivative_budget(nu: F, laplacian: F, M: F,
                      weighted: F, w_inf: F) -> F:
    values = (nu, laplacian, M, weighted, w_inf)
    if not all(isinstance(x, F) for x in values):
        raise TypeError("all bounds must be Fractions")
    if nu <= 0 or M <= 0 or min(laplacian, weighted, w_inf) < 0:
        raise ValueError("nu and M positive; remaining bounds nonnegative")
    return nu * laplacian + M + weighted / 2 + w_inf * M


def tail_radius(A: F, M: F, L: F, P: F) -> F:
    if not all(isinstance(x, F) for x in (A, M, L, P)):
        raise TypeError("A, M, L, P must be Fractions")
    if min(A, M, L, P) <= 0:
        raise ValueError("A, M, L, P must be positive")
    return min(P / 2, (A / (4 * M * L)) ** 2)


def tail_lower(A: F, M: F, L: F, P: F) -> F:
    return A * tail_radius(A, M, L, P)


def interval_lower(A: F, M: F, L: F, P: F) -> F:
    return tail_lower(A, M, L, P) / 2


def check_leray_projection_contraction() -> None:
    omega = (F(3, 5), F(4, 5), F(0))
    assert sum(x * x for x in omega) == 1
    vectors = ((F(3), F(4), F(12)),
               (F(1, 2), F(-3, 2), F(7, 3)),
               (F(0), F(0), F(0)))
    for v in vectors:
        dot = sum(omega[i] * v[i] for i in range(3))
        gradient_part = tuple(dot * omega[i] for i in range(3))
        solenoidal_part = tuple(v[i] - gradient_part[i] for i in range(3))
        norm_v = sum(x * x for x in v)
        norm_g = sum(x * x for x in gradient_part)
        norm_p = sum(x * x for x in solenoidal_part)
        assert norm_g + norm_p == norm_v
        assert norm_p <= norm_v  # P = I - omega tensor omega


def main() -> None:
    assert beta_integral(3, 1) == F(1, 3)   # M^2: 4*pi/3
    assert beta_integral(3, 3) == F(1, 30)  # H_2^2: 2*pi/15
    assert beta_integral(5, 1) == F(1, 5)   # Y^2: 4*pi/5

    Dm1 = derivative_budget(F(1, 2), F(2), F(1), F(2), F(1))
    assert Dm1 == F(4)
    B, M, L = F(2), F(1), F(4)
    assert L * L == 2 * B * Dm1

    cases = ((F(2), F(8), "small"),
             (F(1, 1000), F(8), "saturated"),
             (F(2), F(16), "threshold"))
    for P, A, expected in cases:
        delta = tail_radius(A, M, L, P)
        emin = tail_lower(A, M, L, P)
        assert emin == 2 * interval_lower(A, M, L, P)
        if (A / (4 * M * L)) ** 2 < P / 2:
            branch = "small"
            assert emin == A ** 3 / (16 * M ** 2 * L ** 2)
            assert A ** 3 <= 16 * M ** 2 * L ** 2 * (emin + F(1, 13))
        elif (A / (4 * M * L)) ** 2 > P / 2:
            branch = "saturated"
            assert emin == A * P / 2
            assert A <= 2 * (emin + F(1, 13)) / P
        else:
            branch = "threshold"
            assert emin == A * P / 2 == A ** 3 / (16 * M ** 2 * L ** 2)
        assert branch == expected
        print(f"PASS {branch}: P={P}, A={A}, delta={delta}, E_min={emin}")

    check_leray_projection_contraction()

    invalid = ((F(0), F(1), F(1), F(0), F(0)),
               (F(1), F(1), F(0), F(0), F(0)),
               (F(1), F(-1), F(1), F(0), F(0)))
    for args in invalid:
        try:
            derivative_budget(*args)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid derivative budget accepted: {args}")
    try:
        derivative_budget(1.0, F(1), F(1), F(1), F(1))
    except TypeError:
        pass
    else:
        raise AssertionError("non-rational derivative budget accepted")

    print("PASS 3 exact-rational tail branches; 3 beta integrals; "
          "Leray projection contraction; 4 invalid-input rejections")


if __name__ == "__main__":
    main()
