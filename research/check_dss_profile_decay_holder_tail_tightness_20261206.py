#!/usr/bin/env python3
"""Exact-rational checks for the pressure-free vorticity-tail bridge."""
from fractions import Fraction as F
from math import factorial


def beta_integral(a: int, b: int) -> F:
    if type(a) is not int or type(b) is not int or a < 1 or b < 1:
        raise ValueError("positive integer beta parameters required")
    return F(factorial(a - 1) * factorial(b - 1),
             factorial(a + b - 1))


def vorticity_budget(nu: F, hessian: F, grad_norm: F,
                     weighted: F, w_inf: F) -> F:
    values = (nu, hessian, grad_norm, weighted, w_inf)
    if not all(isinstance(x, F) for x in values):
        raise TypeError("all bounds must be Fractions")
    if nu <= 0 or grad_norm <= 0 or min(hessian, weighted, w_inf) < 0:
        raise ValueError("nu and gradient norm positive; other bounds nonnegative")
    # Conservative sqrt(2) <= 3/2 bounds for curl and grad(curl).
    return (F(3, 2) * nu * hessian + F(3, 2) * grad_norm
            + F(3, 4) * weighted + w_inf * grad_norm)


def radial_gradient_tail_integral(R: F) -> F:
    if not isinstance(R, F):
        raise TypeError("R must be a Fraction")
    if R < 0:
        raise ValueError("R must be nonnegative")
    a = 1 + R
    return 1 / a - 1 / (a * a) + F(1, 3) / (a * a * a)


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


def curl_from_gradient(A):
    return (A[2][1] - A[1][2],
            A[0][2] - A[2][0],
            A[1][0] - A[0][1])


def check_curl_norm_bounds() -> None:
    matrices = (
        ((F(1), F(2), F(3)), (F(4), F(5), F(6)), (F(7), F(8), F(9))),
        ((F(1, 2), F(-2), F(1)), (F(3), F(0), F(-1)), (F(2), F(4), F(1))),
    )
    for A in matrices:
        curl = curl_from_gradient(A)
        curl_sq = sum(x * x for x in curl)
        grad_sq = sum(A[i][j] ** 2 for i in range(3) for j in range(3))
        assert curl_sq <= 2 * grad_sq

    # Check |grad(curl W)|^2 <= 2 |Hess W|^2 for symmetric
    # second-derivative indices, using an exact rational 3-tensor.
    H = [[[F((i + 1) * (j + k + 2) + j * k + 1, 7)
           for k in range(3)] for j in range(3)] for i in range(3)]
    assert all(H[i][j][k] == H[i][k][j]
               for i in range(3) for j in range(3) for k in range(3))
    grad_curl = []
    for k in range(3):
        A_k = [[H[i][j][k] for j in range(3)] for i in range(3)]
        grad_curl.append(curl_from_gradient(A_k))
    curl_grad_sq = sum(grad_curl[k][i] ** 2
                       for k in range(3) for i in range(3))
    hessian_sq = sum(H[i][j][k] ** 2
                     for i in range(3) for j in range(3) for k in range(3))
    assert curl_grad_sq <= 2 * hessian_sq


def check_div_curl_identity() -> None:
    matrices = (
        ((F(1), F(2), F(3)), (F(4), F(5), F(6)), (F(7), F(8), F(9))),
        ((F(1, 2), F(-2), F(1)), (F(3), F(0), F(-1)), (F(2), F(4), F(1))),
    )
    for A in matrices:
        grad_sq = sum(A[i][j] ** 2 for i in range(3) for j in range(3))
        curl = curl_from_gradient(A)
        curl_sq = sum(x * x for x in curl)
        cross_contraction = sum(A[i][j] * A[j][i]
                                for i in range(3) for j in range(3))
        assert grad_sq == curl_sq + cross_contraction


def check_curl_multiplier() -> None:
    # |xi x F| <= |xi| |F|, exactly for rational vectors.
    xis = ((F(3), F(4), F(0)), (F(1), F(-2), F(2)))
    vectors = ((F(1), F(5), F(-3)), (F(0), F(0), F(0)))
    for xi in xis:
        for v in vectors:
            cross = (xi[1] * v[2] - xi[2] * v[1],
                     xi[2] * v[0] - xi[0] * v[2],
                     xi[0] * v[1] - xi[1] * v[0])
            assert sum(x * x for x in cross) <= (
                sum(x * x for x in xi) * sum(x * x for x in v))


def main() -> None:
    assert beta_integral(3, 1) == F(1, 3)
    assert beta_integral(3, 3) == F(1, 30)
    assert beta_integral(5, 1) == F(1, 5)

    radii = (F(0), F(1), F(2), F(10), F(100))
    tails = tuple(radial_gradient_tail_integral(R) for R in radii)
    assert all(t >= 0 and t <= 1 / (1 + R) for R, t in zip(radii, tails))
    assert all(tails[i + 1] < tails[i] for i in range(len(tails) - 1))

    # sqrt(2) <= 3/2 is used to keep the budget checker rational.
    assert F(2) <= F(9, 4)
    Dm1 = vorticity_budget(F(1, 2), F(1), F(1), F(2), F(1, 4))
    assert Dm1 == F(4)

    M, B, L = F(1), F(2), F(4)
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

    check_curl_norm_bounds()
    check_div_curl_identity()
    check_curl_multiplier()

    invalid = ((F(0), F(1), F(1), F(0), F(0)),
               (F(1), F(1), F(0), F(0), F(0)),
               (F(1), F(-1), F(1), F(0), F(0)))
    for args in invalid:
        try:
            vorticity_budget(*args)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid vorticity budget accepted: {args}")
    try:
        vorticity_budget(1.0, F(1), F(1), F(1), F(1))
    except TypeError:
        pass
    else:
        raise AssertionError("non-rational vorticity budget accepted")
    for bad_radius, error in ((F(-1), ValueError), (1.0, TypeError)):
        try:
            radial_gradient_tail_integral(bad_radius)
        except error:
            pass
        else:
            raise AssertionError(f"invalid radial tail input accepted: {bad_radius}")

    print("PASS 3 exact-rational tail branches; 3 beta integrals; "
          "curl norm bounds; div-curl identity; curl multiplier; "
          "6 invalid-input rejections")


if __name__ == "__main__":
    main()
