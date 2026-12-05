#!/usr/bin/env python3
"""Exact-rational check of the first higher pressure resonance.

Checks the one-parameter axisymmetric divergence-free r^-1 tail, its
forced r^-3 velocity coefficient, the r^-6 cross-pressure source, the
nonzero l=3 coefficient, and the forced r^-4 log-pressure / r^-5
log-velocity coefficients. No floating point or third-party packages.
"""
from fractions import Fraction as F


def trim(p):
    p = dict(p)
    for k in list(p):
        if p[k] == 0:
            del p[k]
    return p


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


def sphere_laplace_axisymmetric(a):
    # Delta_S f(c) = (1-c^2) f''(c) - 2c f'(c).
    return add(
        mul({0: F(1), 2: F(-1)}, deriv(deriv(a))),
        scale({i + 1: v for i, v in deriv(a).items()}, F(-2)),
    )


def check_first_correction(nu, alpha):
    # Leading convection for a=alpha/r*(c e_r - sin(theta)/2 e_theta):
    # N0_r = alpha^2*(1/4 - 5*c^2/4), N0_theta = sin(theta)*alpha^2*c/4.
    n0_r = {0: F(1, 4) * alpha**2, 2: F(-5, 4) * alpha**2}
    n0_h = {1: F(1, 4) * alpha**2}
    source0 = add(scale(n0_r, F(-1)),
                  scale(deriv(one_minus_c2_times(n0_h)), F(-1)))
    expected_source0 = {0: F(-1, 2) * alpha**2, 2: 2 * alpha**2}
    assert source0 == expected_source0, (nu, alpha, source0)

    # C=-nu*Delta(a)+(a.grad)a+grad(q0), with
    # Delta(a)_r=-2*alpha*c and Delta(a)_theta=-alpha*sin(theta).
    c_r = add(
        add(scale({1: F(1)}, 2 * nu * alpha), n0_r),
        {0: F(1, 2) * alpha**2, 2: -alpha**2},
    )
    c_h = add({0: nu * alpha}, {1: F(-3, 4) * alpha**2})
    expected_c_r = {
        0: F(3, 4) * alpha**2,
        1: 2 * nu * alpha,
        2: F(-9, 4) * alpha**2,
    }
    expected_c_h = {0: nu * alpha, 1: F(-3, 4) * alpha**2}
    assert c_r == expected_c_r, (nu, alpha, c_r)
    assert c_h == expected_c_h, (nu, alpha, c_h)


def check_l1_pressure_harmonic(alpha, gamma):
    # q_h=gamma*r^-2*c is harmonic because (Delta_S+2)c=0.
    q_h = {1: gamma}
    assert add(sphere_laplace_axisymmetric(q_h), scale(q_h, F(2))) == {}

    # Its l=1 gradient contributes C_h=r^-3*(-2*gamma*c e_r
    # - gamma*sin(theta)*e_theta).
    Cr_h = {1: -2 * gamma}
    G_h = {0: -gamma}
    div_h = add(scale(Cr_h, F(-1)),
                scale(deriv(one_minus_c2_times(G_h)), F(-1)))
    assert div_h == {}, (alpha, gamma, div_h)

    Br_h = add(
        scale(mul({1: F(1)}, Cr_h), -4 * alpha),
        scale(mul({0: F(1), 2: F(-1)}, deriv(Cr_h)), alpha / 2),
    )
    H_h = add(
        scale(mul({1: F(1)}, G_h), -3 * alpha),
        scale(mul({0: F(1), 2: F(-1)}, deriv(G_h)), alpha / 2),
    )
    delta_G1 = add(
        scale(Br_h, F(-3)),
        scale(deriv(one_minus_c2_times(H_h)), F(-1)),
    )
    expected = {} if gamma == 0 else {2: -18 * alpha * gamma}
    assert delta_G1 == expected, (alpha, gamma, delta_G1, expected)
    assert F(2, 5) * delta_G1.get(3, F(0)) == 0


def check_for_parameters(nu, alpha):
    # A_r=alpha*c, A_theta=-alpha*sin(theta)/2.
    # C_r=2*nu*alpha*c + alpha^2*(3/4-9*c^2/4);
    # C_theta=sin(theta)*(nu*alpha-3*alpha^2*c/4).
    Cr = {0: F(3, 4) * alpha**2,
          1: 2 * nu * alpha,
          2: F(-9, 4) * alpha**2}
    G = {0: nu * alpha, 1: F(-3, 4) * alpha**2}
    Cr_c = deriv(Cr)
    G_c = deriv(G)

    # Divergence-free check for r^-3 C:
    # -C_r - d_c[(1-c^2)G] = 0.
    divC = add(scale(Cr, F(-1)),
               scale(deriv(one_minus_c2_times(G)), F(-1)))
    assert divC == {}, (nu, alpha, divC)

    # N1 = (a.grad)c1 + (c1.grad)a = r^-5(Br e_r + sin(theta)*H e_theta).
    # Br = -4*alpha*c*Cr + alpha*(1-c^2)*Cr_c/2.
    Br = add(
        scale(mul({1: F(1)}, Cr), -4 * alpha),
        scale(mul({0: F(1), 2: F(-1)}, Cr_c), alpha / 2),
    )
    # H = -3*alpha*c*G + alpha*(1-c^2)*G_c/2.
    H = add(
        scale(mul({1: F(1)}, G), -3 * alpha),
        scale(mul({0: F(1), 2: F(-1)}, G_c), alpha / 2),
    )

    # G1 = -3 Br + (1/sin(theta))*d_theta(sin(theta)^2*H)
    #    = -3 Br - d_c[(1-c^2)H].
    G1 = add(scale(Br, F(-3)),
             scale(deriv(one_minus_c2_times(H)), F(-1)))
    expected = {
        1: F(39, 4) * alpha**3,
        2: 18 * nu * alpha**2,
        3: F(-93, 4) * alpha**3,
    }
    assert G1 == expected, (nu, alpha, G1, expected)

    # c^3 = (2/5) P3 + (3/5)c.
    l3_source = F(2, 5) * G1.get(3, F(0))
    assert l3_source == F(-93, 10) * alpha**3

    # For k=-4,l=3: k(k+1)-l(l+1)=0 and 2k+1=-7.
    k, ell = -4, 3
    assert k * (k + 1) - ell * (ell + 1) == 0
    assert 2 * k + 1 == -7

    # -Delta(r^-4 log(r) L3 P3)=G1_l3*r^-6 P3.
    L3 = l3_source / 7
    assert L3 == F(-93, 70) * alpha**3

    # E = 1/2(-4 L3 e_r + grad_S(L3 P3)).
    assert -2 * L3 == F(93, 35) * alpha**3
    assert L3 / 2 == F(-93, 140) * alpha**3


def check_leading_pressure(alpha):
    # Q0=alpha^2*(c^2/2-1/4); G0=alpha^2*(2*c^2-1/2).
    Q0 = {0: F(-1, 4) * alpha**2, 2: F(1, 2) * alpha**2}
    G0 = {0: F(-1, 2) * alpha**2, 2: F(2) * alpha**2}
    lhs = scale(add(sphere_laplace_axisymmetric(Q0), scale(Q0, F(2))), F(-1))
    assert lhs == G0


def check_log_velocity_coefficients(alpha):
    # P3=(5*c^3-3*c)/2 and grad_S(P3)=-sin(theta)*P3'(c)*e_theta.
    p3 = {1: F(-3, 2), 3: F(5, 2)}
    p3_c = deriv(p3)
    L3 = F(-93, 70) * alpha**3
    er = scale(p3, -2 * L3)
    h = scale(p3_c, -L3 / 2)  # E_theta = sin(theta)*h(c).

    # A degree -5 vector coefficient is divergence-free iff
    # -3*E_r - d_c[(1-c^2)*h] = 0.
    div_e = add(scale(er, F(-3)),
                scale(deriv(one_minus_c2_times(h)), F(-1)))
    assert div_e == {}, (alpha, div_e)

    # The log(r)*r^-5 momentum coefficient is L(E)+grad(q_1)=0.
    # The radial and tangential components are checked separately.
    radial_balance = add(scale(er, F(-2)), scale(p3, -4 * L3))
    tangential_balance = add(scale(h, F(-2)), scale(p3_c, -L3))
    assert radial_balance == {}, (alpha, radial_balance)
    assert tangential_balance == {}, (alpha, tangential_balance)


def main():
    for alpha in (F(1, 2), F(1), F(3, 2), F(-1)):
        check_leading_pressure(alpha)
        check_log_velocity_coefficients(alpha)
        for gamma in (F(-2), F(-1), F(0), F(1, 2), F(3)):
            check_l1_pressure_harmonic(alpha, gamma)
        for nu in (F(1, 2), F(1), F(3, 2), F(2)):
            check_first_correction(nu, alpha)
            check_for_parameters(nu, alpha)
    print("PASS: exact rational first higher pressure resonance")
    print("G1_l=3 = -93/10 * alpha^3 * P3; L3 = -93/70 * alpha^3 * P3")
    print("E = alpha^3 * ((93/35) P3 e_r - (93/140) grad_S(P3))")
    print("Log-velocity divergence and drift/pressure cancellation checked.")
    print("Axisymmetric l=1 pressure-dipole contribution has zero l=3 projection.")
    print("Resonant coefficient is independent of positive viscosity; formal asymptotics only.")


if __name__ == "__main__":
    main()
