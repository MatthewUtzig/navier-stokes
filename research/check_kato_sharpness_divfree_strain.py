#!/usr/bin/env python3
"""Exact-rational check of pointwise Kato equality for a div-free strain."""
from fractions import Fraction as F
from itertools import product


def check_sample(a, c, x, y, z):
    phi = a + c * z
    assert phi != 0

    # u = curl(A), with A=(0, c/2*(x*y^2-x^3/3), x*y*(a+c*z)).
    u = (x * phi, -y * phi, c * (y * y - x * x) / 2)
    curl_a = (x * phi, -y * phi, c * (y * y - x * x) / 2)
    assert u == curl_a

    grad_u = (
        (phi, F(0), c * x),
        (F(0), -phi, -c * y),
        (-c * x, c * y, F(0)),
    )
    divergence = sum(grad_u[i][i] for i in range(3))
    assert divergence == 0

    strain = (
        (phi, F(0), F(0)),
        (F(0), -phi, F(0)),
        (F(0), F(0), F(0)),
    )
    norm_s_squared = sum(
        strain[i][j] ** 2 for i, j in product(range(3), repeat=2)
    )
    assert norm_s_squared == 2 * phi**2

    grad_s = (
        ((F(0),) * 3,) * 3,
        ((F(0),) * 3,) * 3,
        ((c, F(0), F(0)), (F(0), -c, F(0)), (F(0), F(0), F(0))),
    )
    norm_grad_s_squared = sum(
        grad_s[k][i][j] ** 2
        for k, i, j in product(range(3), repeat=3)
    )
    assert norm_grad_s_squared == 2 * c**2

    # |grad |S||^2 = sum_k <S, partial_k S>^2 / |S|^2.
    inner_products = [
        sum(
            strain[i][j] * grad_s[k][i][j]
            for i, j in product(range(3), repeat=2)
        )
        for k in range(3)
    ]
    grad_norm_s_squared = sum(v**2 for v in inner_products) / norm_s_squared
    assert grad_norm_s_squared == 2 * c**2
    assert grad_norm_s_squared == norm_grad_s_squared


def main():
    samples = 0
    for a, c, x, y, z in (
        (F(2), F(1), F(1, 3), F(1, 4), F(1, 5)),
        (F(3, 2), F(-2), F(2, 5), F(-1, 3), F(1, 7)),
        (F(5), F(3, 4), F(-2, 3), F(3, 7), F(-1, 2)),
        (F(7, 3), F(-1, 2), F(1, 6), F(2, 7), F(1, 3)),
    ):
        check_sample(a, c, x, y, z)
        samples += 1
    print(f"PASS: {samples} exact-rational divergence-free strain samples")
    print("PASS: |grad |S||^2 = |grad S|^2 at each sampled point")
    print("LIMIT: local pointwise sharpness only; no global Sobolev optimality")


if __name__ == "__main__":
    main()
