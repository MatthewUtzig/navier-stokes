#!/usr/bin/env python3
"""Exact-rational audit of the first l=3 pressure resonance for an l=1+l=2
axisymmetric, no-swirl, homogeneous r^-1 leading tail.

This is a formal-asymptotic coefficient check, not a profile certificate.
Only fractions.Fraction is used.
"""
from fractions import Fraction as F


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def trim(p):
    return {k: v for k, v in p.items() if v}


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, F(0)) + v
    return trim(out)


def scale(a, k):
    return trim({i: v * k for i, v in a.items()})


def mul(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] = out.get(i + j, F(0)) + x * y
    return trim(out)


def deriv(a):
    return trim({i - 1: i * v for i, v in a.items() if i})


def one_minus_c2_times(a):
    return add(a, scale({i + 2: v for i, v in a.items()}, F(-1)))


def integral_minus1_1(a):
    total = F(0)
    for power, coefficient in a.items():
        if power % 2 == 0:
            total += coefficient * F(2, power + 1)
    return total


LEGENDRE = {
    0: {0: F(1)},
    1: {1: F(1)},
    2: {0: F(-1, 2), 2: F(3, 2)},
    3: {1: F(-3, 2), 3: F(5, 2)},
    4: {0: F(3, 8), 2: F(-30, 8), 4: F(35, 8)},
}


def legendre_coefficient(poly, ell):
    return F(2 * ell + 1, 2) * integral_minus1_1(
        mul(poly, LEGENDRE[ell])
    )


def sphere_laplace(poly):
    # Delta_S f(c) = (1-c^2) f''(c) - 2 c f'(c).
    return add(
        one_minus_c2_times(deriv(deriv(poly))),
        scale({i + 1: v for i, v in deriv(poly).items()}, F(-2)),
    )


def check_case(a1, a2, nu, beta):
    a1, a2, nu, beta = map(F, (a1, a2, nu, beta))
    s2 = {0: F(1), 2: F(-1)}

    # A=a1*P1+a2*P2; B=-a1/2-a2*c/2. Check div(a)=0.
    A = add({1: a1}, scale(LEGENDRE[2], a2))
    B = add({0: -a1 / 2}, {1: -a2 / 2})
    require(add(A, scale(deriv(one_minus_c2_times(B)), F(-1))) == {}, "leading tail is not divergence-free")

    # Leading convection: r^-3 (N0r*er + sin(theta)*H0*etheta).
    N0r = scale(mul(A, A), F(-1))
    N0r = add(
        N0r,
        scale(mul(mul(s2, B), deriv(A)), F(-1)),
    )
    N0r = add(N0r, scale(mul(mul(s2, B), B), F(-1)))
    H0 = mul({1: F(1)}, mul(B, B))
    H0 = add(H0, scale(mul(mul(s2, B), deriv(B)), F(-1)))

    # Pressure source S0=-N0r-d_c[(1-c^2)H0].
    S0 = add(
        scale(N0r, F(-1)),
        scale(deriv(one_minus_c2_times(H0)), F(-1)),
    )
    source_coefficients = {
        ell: legendre_coefficient(S0, ell) for ell in range(5)
    }
    expected_source = {
        0: (5 * a1**2 + a2**2) / 30,
        1: F(0),
        2: F(2, 21) * (14 * a1**2 + a2**2),
        3: 3 * a1 * a2,
        4: F(48, 35) * a2**2,
    }
    require(
        source_coefficients == expected_source,
        (source_coefficients, expected_source, S0),
    )

    # Q solves -2Q-Delta_S Q=S0; beta*P1 is the decaying harmonic dipole.
    Q = {}
    for ell in (0, 2, 3, 4):
        denominator = ell * (ell + 1) - 2
        Q = add(
            Q,
            scale(LEGENDRE[ell], source_coefficients[ell] / denominator),
        )
    Q = add(Q, {1: beta})
    pressure_lhs = add(
        scale(Q, F(-2)),
        scale(sphere_laplace(Q), F(-1)),
    )
    require(pressure_lhs == S0, (pressure_lhs, S0))

    # Vector Laplacian coefficients for the two poloidal modes.
    delta_ar = add(
        scale(LEGENDRE[1], -2 * a1),
        scale(LEGENDRE[2], -6 * a2),
    )
    delta_ath_over_s = {0: -a1, 1: -3 * a2}
    div_delta = add(
        scale(delta_ar, F(-1)),
        scale(
            deriv(one_minus_c2_times(delta_ath_over_s)),
            F(-1),
        ),
    )
    require(div_delta == {}, div_delta)

    # C=-nu*Delta(a)+(a.grad)a+grad(q0)=r^-3(Cr*er+s*G*etheta).
    Cr = add(
        scale(delta_ar, -nu),
        add(N0r, scale(Q, F(-2))),
    )
    G = add(
        scale(delta_ath_over_s, -nu),
        add(H0, scale(deriv(Q), F(-1))),
    )
    div_C = add(
        scale(Cr, F(-1)),
        scale(deriv(one_minus_c2_times(G)), F(-1)),
    )
    require(div_C == {}, div_C)

    # Cross-interaction (a.grad)C+(C.grad)a=r^-5(Br*er+s*H*etheta).
    Br = scale(mul(A, Cr), F(-4))
    Br = add(
        Br,
        scale(mul(s2, mul(B, deriv(Cr))), F(-1)),
    )
    Br = add(
        Br,
        scale(mul(s2, mul(G, deriv(A))), F(-1)),
    )
    Br = add(Br, scale(mul(s2, mul(B, G)), F(-2)))

    H = scale(mul(A, G), F(-2))
    H = add(H, scale(mul({1: F(1)}, mul(B, G)), F(2)))
    H = add(
        H,
        scale(
            mul(s2, add(mul(B, deriv(G)), mul(G, deriv(B)))),
            F(-1),
        ),
    )

    G1 = add(
        scale(Br, F(-3)),
        scale(deriv(one_minus_c2_times(H)), F(-1)),
    )
    g3 = legendre_coefficient(G1, 3)
    expected_g3 = -(
        279 * a1**3
        + 307 * a1 * a2**2
        - 1296 * a1 * a2 * nu
        + 180 * a2 * beta
    ) / 30
    require(g3 == expected_g3, (g3, expected_g3, G1))
    return g3


def main():
    samples = (
        (1, 0, 1, 0),
        (1, 0, F(3, 2), F(7, 5)),
        (0, 1, 1, 0),
        (1, 1, F(293, 648), 0),
        (1, 2, F(3, 2), F(1, 3)),
        (F(1, 2), F(-2, 3), 2, F(-1, 5)),
        (F(3, 2), -1, F(1, 2), F(2, 7)),
        (0, 2, 3, F(1, 4)),
    )
    values = [check_case(*sample) for sample in samples]
    require(len(values) == len(samples), "sample count mismatch")

    # The pure l=1 result is independent of the harmonic pressure dipole.
    for a1 in (F(1, 2), F(1), F(-3, 2)):
        for nu in (F(1, 3), F(1), F(7, 4)):
            for beta in (F(-2), F(0), F(5, 3)):
                require(check_case(a1, 0, nu, beta) == -F(93, 10) * a1**3, "pure l=1 regression failed")

    # Pure l=2 with beta=0 has no l=3 resonance at this order.
    for a2 in (F(1, 2), F(1), F(-2)):
        require(check_case(0, a2, F(3, 2), 0) == 0, "pure l=2 regression failed")

    # Exact mixed-mode cancellation example.
    require(check_case(1, 1, F(293, 648), 0) == 0, "mixed cancellation regression failed")

    # For beta=0 and a1=nu, the cancellation quadratic has two positive roots.
    discriminant = 1296**2 - 4 * 307 * 279
    require(discriminant == 1_337_004 and 0 < discriminant < 1296**2, "cancellation discriminant check failed")
    require(1296 > 0 and 279 > 0 and 307 > 0, "quadratic coefficients must be positive")

    print(
        "PASS: exact Fraction two-mode pressure-resonance audit "
        f"({len(samples)} mixed parameter samples plus pure-mode/cancellation regressions)"
    )
    print("g3 = -(279*a1^3 + 307*a1*a2^2 - 1296*nu*a1*a2 + 180*beta*a2)/30")
    print("L3 = g3/7; pure l=1 recovered; pure l=2 and mixed cancellation checked.")


if __name__ == "__main__":
    main()
