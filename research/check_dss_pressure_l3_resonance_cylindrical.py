#!/usr/bin/env python3
"""Independent cylindrical-coordinate audit of the two-mode DSS pressure resonance.

This checker re-derives the vector Laplacian and the quadratic cross-interaction
using cylindrical (rho,z) derivatives, then compares with the spherical formulas
and the exact P3 coefficient. All polynomial arithmetic is Fraction-exact.
It verifies formal coefficient algebra only, not a profile or blow-up theorem.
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


def c_times(a):
    return {i + 1: v for i, v in a.items()}


def s2_times(a):
    return add(a, scale({i + 2: v for i, v in a.items()}, F(-1)))


def integral_minus1_1(a):
    return sum(
        (v * F(2, k + 1) for k, v in a.items() if k % 2 == 0),
        F(0),
    )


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


def drho_component(poly, n, has_s):
    """Differentiate r^-n * s^has_s * poly(c) in rho.

    Return (polynomial, has_s) after removing the new r^-(n+1) factor.
    """
    if has_s:
        out = add(
            mul({0: F(-n), 2: F(n + 1)}, poly),
            scale(mul({1: F(-1)}, mul(s2_times({0: F(1)}), deriv(poly))), F(1)),
        )
        # The first term is ((n+1)c^2-n) poly; the second is -c(1-c^2) poly'.
        return out, False
    return add(scale(poly, F(-n)), scale(mul({1: F(-1)}, deriv(poly)), F(1))), True


def dz_component(poly, n, has_s):
    """Differentiate r^-n * s^has_s * poly(c) in z."""
    radial = scale(mul({1: F(-1)}, poly), F(n + 1 if has_s else n))
    angular = mul(s2_times({0: F(1)}), deriv(poly))
    return add(radial, angular), has_s


def cylindrical_laplacian_of_a(A, B):
    """Compute Delta(a_rho), Delta(a_z) from cylindrical scalar operators.

    a_rho = r^-1 s F(c), a_z = r^-1 Z(c).
    Returns (Delta(a_rho)/s, Delta(a_z)) at radial order r^-3.
    """
    s2 = {0: F(1), 2: F(-1)}
    Fpol = add(A, c_times(B))
    Zpol = add(c_times(A), scale(mul(s2, B), F(-1)))

    # rho component: d_rhorho + rho^-1 d_rho + d_zz - rho^-2.
    p_rho_1, hs = drho_component(Fpol, 1, True)
    require(hs is False, 'assertion failed: hs is False')
    p_rho_2, hs = drho_component(p_rho_1, 2, False)
    require(hs is True, 'assertion failed: hs is True')
    rho_pair = add(
        p_rho_2,
        add(scale(Fpol, F(-2)), scale(mul({1: F(-1)}, deriv(Fpol)), F(1))),
    )
    p_z_1, hs = dz_component(Fpol, 1, True)
    require(hs is True, 'assertion failed: hs is True')
    p_z_2, hs = dz_component(p_z_1, 2, True)
    require(hs is True, 'assertion failed: hs is True')
    rho_lap_over_s = add(rho_pair, p_z_2)

    # z component: d_rhorho + rho^-1 d_rho + d_zz.
    q_rho_1, hs = drho_component(Zpol, 1, False)
    require(hs is True, 'assertion failed: hs is True')
    q_rho_2, hs = drho_component(q_rho_1, 2, True)
    require(hs is False, 'assertion failed: hs is False')
    q_z_1, hs = dz_component(Zpol, 1, False)
    require(hs is False, 'assertion failed: hs is False')
    q_z_2, hs = dz_component(q_z_1, 2, False)
    require(hs is False, 'assertion failed: hs is False')
    z_lap = add(q_rho_2, add(q_rho_1, q_z_2))
    return rho_lap_over_s, z_lap


def cylindrical_cross_interaction(A, B, Cr, G):
    """Compute (a.grad)C+(C.grad)a in cylindrical components.

    a_rho=r^-1*s*F, a_z=r^-1*Z;
    C_rho=r^-3*s*H, C_z=r^-3*K.
    Return (Br, Htheta) where the spherical components are
    r^-5*(Br*e_r + s*Htheta*e_theta).
    """
    s2 = {0: F(1), 2: F(-1)}
    Fpol = add(A, c_times(B))
    Zpol = add(c_times(A), scale(mul(s2, B), F(-1)))
    Hpol = add(Cr, c_times(G))
    Kpol = add(mul({1: F(1)}, Cr), scale(mul(s2, G), F(-1)))

    # Derivatives of C_rho = r^-3*s*H and C_z = r^-3*K.
    d_rho_Crho, hs = drho_component(Hpol, 3, True)
    require(hs is False, 'assertion failed: hs is False')
    d_z_Crho, hs = dz_component(Hpol, 3, True)
    require(hs is True, 'assertion failed: hs is True')
    d_rho_Cz, hs = drho_component(Kpol, 3, False)
    require(hs is True, 'assertion failed: hs is True')
    d_z_Cz, hs = dz_component(Kpol, 3, False)
    require(hs is False, 'assertion failed: hs is False')

    # Derivatives of a_rho = r^-1*s*F and a_z = r^-1*Z.
    d_rho_arho, hs = drho_component(Fpol, 1, True)
    require(hs is False, 'assertion failed: hs is False')
    d_z_arho, hs = dz_component(Fpol, 1, True)
    require(hs is True, 'assertion failed: hs is True')
    d_rho_az, hs = drho_component(Zpol, 1, False)
    require(hs is True, 'assertion failed: hs is True')
    d_z_az, hs = dz_component(Zpol, 1, False)
    require(hs is False, 'assertion failed: hs is False')

    # W_rho = r^-5*s*W_rho_hat; W_z = r^-5*W_z_hat.
    W_rho_hat = add(
        add(mul(Fpol, d_rho_Crho), mul(Zpol, d_z_Crho)),
        add(mul(Hpol, d_rho_arho), mul(Kpol, d_z_arho)),
    )
    W_z_hat = add(
        add(mul(s2, mul(Fpol, d_rho_Cz)), mul(Zpol, d_z_Cz)),
        add(mul(s2, mul(Hpol, d_rho_az)), mul(Kpol, d_z_az)),
    )

    # e_r = s e_rho + c e_z; e_theta = c e_rho - s e_z.
    Br = add(mul(s2, W_rho_hat), mul({1: F(1)}, W_z_hat))
    Htheta = add(mul({1: F(1)}, W_rho_hat), scale(W_z_hat, F(-1)))
    return Br, Htheta


def check_case(a1, a2, nu, beta):
    a1, a2, nu, beta = map(F, (a1, a2, nu, beta))
    s2 = {0: F(1), 2: F(-1)}
    A = add({1: a1}, scale(LEGENDRE[2], a2))
    B = add({0: -a1 / 2}, {1: -a2 / 2})

    # Leading spherical convection and pressure, retained as the common
    # coefficient input to the independent cylindrical Laplacian/cross check.
    N0r = scale(mul(A, A), F(-1))
    N0r = add(N0r, scale(mul(s2, mul(B, deriv(A))), F(-1)))
    N0r = add(N0r, scale(mul(s2, mul(B, B)), F(-1)))
    H0 = add(mul({1: F(1)}, mul(B, B)), scale(mul(s2, mul(B, deriv(B))), F(-1)))
    S0 = add(scale(N0r, F(-1)), scale(deriv(s2_times(H0)), F(-1)))

    # Solve -2Q-Delta_S Q=S0; the l=1 harmonic pressure dipole is beta*P1.
    Q = {}
    for ell in (0, 2, 3, 4):
        coeff = legendre_coefficient(S0, ell)
        Q = add(Q, scale(LEGENDRE[ell], coeff / (ell * (ell + 1) - 2)))
    Q = add(Q, {1: beta})

    # Independent cylindrical vector Laplacian.
    lap_rho_over_s, lap_z = cylindrical_laplacian_of_a(A, B)
    delta_ar = add(mul(s2, lap_rho_over_s), mul({1: F(1)}, lap_z))
    delta_ath = add(mul({1: F(1)}, lap_rho_over_s), scale(lap_z, F(-1)))
    expected_delta_ar = add(scale(LEGENDRE[1], -2 * a1), scale(LEGENDRE[2], -6 * a2))
    expected_delta_ath = trim({0: -a1, 1: -3 * a2})
    require(delta_ar == expected_delta_ar, (delta_ar, expected_delta_ar))
    require(delta_ath == expected_delta_ath, (delta_ath, expected_delta_ath))

    # First velocity correction.
    Cr = add(scale(delta_ar, -nu), add(N0r, scale(Q, F(-2))))
    G = add(scale(delta_ath, -nu), add(H0, scale(deriv(Q), F(-1))))

    # Existing spherical cross formulas.
    Br_sph = scale(mul(A, Cr), F(-4))
    Br_sph = add(Br_sph, scale(mul(s2, mul(B, deriv(Cr))), F(-1)))
    Br_sph = add(Br_sph, scale(mul(s2, mul(G, deriv(A))), F(-1)))
    Br_sph = add(Br_sph, scale(mul(s2, mul(B, G)), F(-2)))
    H_sph = scale(mul(A, G), F(-2))
    H_sph = add(H_sph, scale(mul({1: F(1)}, mul(B, G)), F(2)))
    H_sph = add(H_sph, scale(mul(s2, add(mul(B, deriv(G)), mul(G, deriv(B)))), F(-1)))

    # Independent cylindrical directional-derivative reconstruction.
    Br_cyl, H_cyl = cylindrical_cross_interaction(A, B, Cr, G)
    require(Br_cyl == Br_sph, ("Br mismatch", Br_cyl, Br_sph))
    require(H_cyl == H_sph, ("H mismatch", H_cyl, H_sph))

    # Divergence and resonant P3 projection.
    G1 = add(scale(Br_cyl, F(-3)), scale(deriv(s2_times(H_cyl)), F(-1)))
    g3 = legendre_coefficient(G1, 3)
    expected = -(
        279 * a1**3 + 307 * a1 * a2**2
        - 1296 * nu * a1 * a2 + 180 * beta * a2
    ) / 30
    require(g3 == expected, (g3, expected))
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
        (F(-7, 5), F(11, 7), F(5, 3), F(-13, 9)),
        (F(17, 13), F(-19, 11), F(23, 17), F(29, 31)),
    )
    for sample in samples:
        check_case(*sample)

    # Additional deterministic parameter grid checks coordinate agreement.
    amplitudes = (F(-2), F(-1, 2), F(0), F(2, 3), F(3, 2))
    viscosities = (F(1, 5), F(1), F(7, 3))
    dipoles = (F(-3, 2), F(0), F(4, 5))
    count = 0
    for a1 in amplitudes:
        for a2 in amplitudes:
            if a1 == a2 == 0:
                continue
            for nu in viscosities:
                for beta in dipoles:
                    check_case(a1, a2, nu, beta)
                    count += 1

    print(
        "PASS: independent cylindrical vector-Laplacian and cross-interaction "
        f"checks ({len(samples) + count} exact-rational parameter cases)"
    )
    print("The cylindrical and spherical Br/H coefficients agree identically.")
    print("The resulting P3 pressure source matches the two-mode resonance polynomial.")


if __name__ == "__main__":
    main()
