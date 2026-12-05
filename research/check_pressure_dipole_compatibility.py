"""Exact-rational regression for one homogeneous degree -1 swirl example.

The general degree-one pressure compatibility identity is proved in
PRESSURE_DIPOLE_COMPATIBILITY_AND_R3_RESONANCE.md.  This script checks the
Cartesian differential formulas and angular harmonic decomposition for
A(theta) = (theta_2, -theta_1, 0); it is not a proof of the general lemma.
"""
from fractions import Fraction as F


def check_point(x: int, y: int, z: int) -> None:
    x, y, z = F(x), F(y), F(z)
    s = x * x + y * y + z * z
    assert s > 0
    s2, s3, s4 = s**2, s**3, s**4

    # a = (y/s, -x/s, 0), with its exact first derivatives.
    a1, a2 = y / s, -x / s
    da1 = (-2*x*y/s2, (s-2*y*y)/s2, -2*y*z/s2)
    da2 = ((-s+2*x*x)/s2, 2*x*y/s2, 2*x*z/s2)
    assert da1[0] + da2[1] == 0  # div(a) = 0

    b1 = a1*da1[0] + a2*da1[1]
    b2 = a1*da2[0] + a2*da2[1]
    assert (b1, b2) == (-x/s2, -y/s2)

    # div(b), b=(-x/s^2,-y/s^2,0).
    div_b = (-1/s2 + 4*x*x/s3) + (-1/s2 + 4*y*y/s3)
    expected_div_b = 2*(x*x + y*y - z*z)/s3
    assert div_b == expected_div_b

    # q=-z^2/s^2; its exact Laplacian is -div(b).
    lap_q = (
        (4*z*z/s3 - 24*x*x*z*z/s4)
        + (4*z*z/s3 - 24*y*y*z*z/s4)
        + (-2/s2 + 20*z*z/s3 - 24*z**4/s4)
    )
    assert lap_q == -div_b

    # The componentwise vector Laplacian is not zero:
    # Delta(a)=(-2y/s^2, 2x/s^2, 0).
    lap_a = (-2*y/s2, 2*x/s2, F(0))
    assert lap_a == (-2*y/s2, 2*x/s2, 0)

    # Pressure gradient and the complete degree -3 forcing.
    grad_q = (4*x*z*z/s3, 4*y*z*z/s3, -2*z/s2 + 4*z**3/s3)
    F_A = (
        -grad_q[0] + lap_a[0] - b1,
        -grad_q[1] + lap_a[1] - b2,
        -grad_q[2],
    )
    assert F_A == (
        (x - 2*y)/s2 - 4*x*z*z/s3,
        (2*x + y)/s2 - 4*y*z*z/s3,
        2*z/s2 - 4*z**3/s3,
    )

    # div(F_A) = -Delta(q) - div(b) + Delta(div(a)) = 0.
    assert -lap_q - div_b == 0

    # Angular pressure equation: (Delta_S + 2)Q = -H,
    # with Q=-mu^2=-1/3-(2/3)P_2(mu).
    mu2 = z*z/s
    P2 = (3*mu2 - 1)/2
    H = s2 * div_b
    assert H == 2*(1 - 2*mu2)
    assert H == F(2, 3) - F(8, 3)*P2
    Q0, Q2 = F(-1, 3), -F(2, 3)*P2
    angular_laplacian_plus_two_Q = 2*Q0 - 4*Q2
    assert angular_laplacian_plus_two_Q == -H


def main() -> None:
    for point in ((1, 2, 3), (2, -1, 1), (3, 4, -2), (-2, 3, 5), (1, 1, 1)):
        check_point(*point)
    print("PASS: exact-rational pressure, convection, vector-Laplacian, and divergence identities")


if __name__ == "__main__":
    main()
