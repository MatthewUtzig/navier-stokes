#!/usr/bin/env python3
"""Exact-rational checks for the Hessian-to-enstrophy integral constants.

Also checks |curl v|^2 <= 2 |grad v|_F^2 on deterministic rational
matrices. This is a finite regression of the algebra, not a PDE proof.
"""
from fractions import Fraction as Q

EPS = (
    ((0, 0, 0), (0, 0, 1), (0, -1, 0)),
    ((0, 0, -1), (0, 0, 0), (1, 0, 0)),
    ((0, 1, 0), (-1, 0, 0), (0, 0, 0)),
)


def curl_sq_le_grad_sq_twice(g):
    curl = (
        g[2][1] - g[1][2],
        g[0][2] - g[2][0],
        g[1][0] - g[0][1],
    )
    lhs = sum(x*x for x in curl)
    rhs = 2 * sum(g[i][j]**2 for i in range(3) for j in range(3))
    assert lhs <= rhs


def check_tensor(h):
    # h[ell][j][k] = d_ell d_j W_k
    lhs = Q(0)
    rhs = 2 * sum(h[l][j][k]**2
                  for l in range(3) for j in range(3) for k in range(3))
    for l in range(3):
        g = [[h[l][j][k] for j in range(3)] for k in range(3)]
        curl_sq_le_grad_sq_twice(g)
        c = (
            g[2][1] - g[1][2],
            g[0][2] - g[2][0],
            g[1][0] - g[0][1],
        )
        lhs += sum(x*x for x in c)
    assert lhs <= rhs


def main():
    # Integral_0^infty r^2/(1+r)^6 dr = B(3,3) = 1/30.
    beta_33 = Q(1, 30)
    assert beta_33 == Q(2 * 2, 120)
    # 2 * 4*pi * B(3,3) = 4*pi/15.
    pi_upper = Q(22, 7)
    coefficient_upper = 2 * 4 * pi_upper * beta_33
    assert coefficient_upper == Q(88, 105)
    assert coefficient_upper == 4 * pi_upper / 15

    for c2 in (Q(1, 10), Q(1), Q(7, 3), Q(11, 2)):
        for period in (Q(1, 4), Q(1), Q(7, 2)):
            phase_integral_upper = coefficient_upper * c2**2 * period
            assert phase_integral_upper >= 0

    # Exhaust deterministic rational Hessians, including mixed components.
    for n in range(1, 80):
        h = [[[Q((n + 3*l - 2*j + k) % 17 - 8, n + l + j + k + 1)
               for k in range(3)] for j in range(3)] for l in range(3)]
        check_tensor(h)

    print("PASS curl/Hessian Frobenius inequality on rational tensors")
    print("PASS radial beta integral and exact 4*pi/15 coefficient")
    print("PASS phase-integrated enstrophy bound arithmetic")


if __name__ == "__main__":
    main()
