#!/usr/bin/env python3
"""Exact-rational audit of swirl-dependent axisymmetric DSS pressure resonance.

The calculation is conditional on a stationary homogeneous r^-1 leading
tail and a differentiated coefficient expansion. It checks coefficient
matching only; it does not construct a DSS profile or prove blow-up.
"""
from __future__ import annotations

from fractions import Fraction as F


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


def sphere_laplace_axisymmetric(a):
    # Delta_S f(c) = (1-c^2) f''(c) - 2c f'(c).
    return add(
        mul({0: F(1), 2: F(-1)}, deriv(deriv(a))),
        scale({i + 1: v for i, v in deriv(a).items()}, F(-2)),
    )


def check_parameters(nu: F, alpha: F, tau: F, beta: F):
    """Check one exact-rational parameter tuple; tau is sigma**2 >= 0."""
    for name, value in (("nu", nu), ("alpha", alpha), ("tau", tau), ("beta", beta)):
        if isinstance(value, bool) or not isinstance(value, (int, F)):
            raise TypeError(f"{name} must be an exact integer or Fraction")
    if tau < 0:
        raise ValueError("tau=sigma^2 must be nonnegative")

    # Leading tail:
    # a = r^-1 [alpha(c e_r - sin(theta)e_theta/2)
    #           + sigma sin(theta)e_phi].
    # Its divergence vanishes and its similarity drift is zero.
    leading_div = add(
        {1: alpha},
        scale(deriv(one_minus_c2_times({0: -alpha / 2})), F(-1)),
    )
    assert leading_div == {}, leading_div

    # N0=(a.grad)a has r^-3 components (Fr0, sin(theta)*G0,
    # sin(theta)*J0). Only the first two enter div(N0).
    n0_r = {
        0: alpha**2 / 4 - tau,
        2: -5 * alpha**2 / 4 + tau,
    }
    n0_g = {1: alpha**2 / 4 - tau}
    source0 = add(
        scale(n0_r, F(-1)),
        scale(deriv(one_minus_c2_times(n0_g)), F(-1)),
    )
    expected_source0 = {
        0: -alpha**2 / 2 + 2 * tau,
        2: 2 * alpha**2 - 4 * tau,
    }
    assert source0 == trim(expected_source0), (source0, expected_source0)

    # q0 = A0 + B0*P2(c) + beta*c, with the l=1 pressure
    # dipole beta allowed.  -Delta(r^-2 q0)=div(N0)*r^4.
    p2 = {0: F(-1, 2), 2: F(3, 2)}
    a0 = -alpha**2 / 12 - tau / 3
    b0 = alpha**2 / 3 - 2 * tau / 3
    q0 = add(add({0: a0}, scale(p2, b0)), {1: beta})
    pressure_lhs = scale(
        add(sphere_laplace_axisymmetric(q0), scale(q0, F(2))),
        F(-1),
    )
    assert pressure_lhs == source0, (pressure_lhs, source0)

    # C=-nu*Delta(a)+(a.grad)a+grad(q0) has components
    # r^-3*(F, sin(theta)*G, sin(theta)*J).
    F_r = add(
        add(scale({1: F(1)}, 2 * nu * alpha), n0_r),
        scale(q0, F(-2)),
    )
    G = add(
        add({0: nu * alpha}, n0_g),
        scale(deriv(q0), F(-1)),
    )
    # sigma*J is all that enters the radial/theta cross-interaction.
    sigma_J = {0: 2 * nu * tau, 1: -alpha * tau}

    # Divergence-free check for r^-3 C.
    div_c = add(
        scale(F_r, F(-1)),
        scale(deriv(one_minus_c2_times(G)), F(-1)),
    )
    assert div_c == {}, (nu, alpha, tau, beta, div_c)

    # N1=(a.grad)C+(C.grad)a has r^-5 radial/theta coefficients.
    # The sigma*J terms retain the centrifugal/swirl interactions.
    B_r = add(
        add(
            scale(mul({1: F(1)}, F_r), -4 * alpha),
            scale(
                mul({0: F(1), 2: F(-1)}, deriv(F_r)),
                alpha / 2,
            ),
        ),
        scale(mul({0: F(1), 2: F(-1)}, sigma_J), F(-2)),
    )
    H = add(
        add(
            scale(mul({1: F(1)}, G), -3 * alpha),
            scale(
                mul({0: F(1), 2: F(-1)}, deriv(G)),
                alpha / 2,
            ),
        ),
        scale(mul({1: F(1)}, sigma_J), F(-2)),
    )
    source1 = add(
        scale(B_r, F(-3)),
        scale(deriv(one_minus_c2_times(H)), F(-1)),
    )
    expected_source1 = {
        0: 16 * nu * tau,
        1: F(39, 4) * alpha**3 - 23 * alpha * tau,
        2: 18 * alpha**2 * nu - 18 * alpha * beta - 24 * nu * tau,
        3: F(-93, 4) * alpha**3 + 45 * alpha * tau,
    }
    assert source1 == trim(expected_source1), (source1, expected_source1)

    # c^3=(2/5)P3+(3/5)c, so the P3 coefficient is 2/5
    # of the c^3 coefficient.  For k=-4,l=3, -Delta(r^-4 log r P3)
    # contributes +7*r^-6*P3.
    source_l3 = F(2, 5) * source1.get(3, F(0))
    expected_l3 = -F(93, 10) * alpha**3 + 18 * alpha * tau
    assert source_l3 == expected_l3
    k, ell = -4, 3
    assert k * (k + 1) - ell * (ell + 1) == 0
    assert 2 * k + 1 == -7
    L3 = source_l3 / 7
    assert L3 == F(3, 70) * alpha * (60 * tau - 31 * alpha**2)

    # The forced log-velocity coefficient is
    # E=(L3/2)*(-4 P3 e_r + grad_S P3).  Check divergence and
    # the leading log(r) drift/pressure balance.
    p3 = {1: F(-3, 2), 3: F(5, 2)}
    E_r = scale(p3, -2 * L3)
    E_theta_over_sin = scale(deriv(p3), -L3 / 2)
    div_e = add(
        scale(E_r, F(-3)),
        scale(deriv(one_minus_c2_times(E_theta_over_sin)), F(-1)),
    )
    assert div_e == {}, (alpha, tau, div_e)
    radial_balance = add(scale(E_r, F(-2)), scale(p3, -4 * L3))
    theta_balance = add(
        scale(E_theta_over_sin, F(-2)),
        scale(deriv(p3), -L3),
    )
    assert radial_balance == {}, radial_balance
    assert theta_balance == {}, theta_balance

    return {
        "source_l3": source_l3,
        "L3": L3,
        "source": source1,
    }


def main():
    cases = 0
    for alpha in (F(-2), F(-1), F(1), F(2)):
        for tau in (F(0), alpha**2 / 4, F(31, 60) * alpha**2,
                    alpha**2, 2 * alpha**2):
            for nu in (F(1, 3), F(1), F(2), F(5, 2)):
                for beta in (F(-2), F(0), F(1, 3)):
                    result = check_parameters(nu, alpha, tau, beta)
                    assert result["L3"] == (
                        F(3, 70) * alpha * (60 * tau - 31 * alpha**2)
                    )
                    cases += 1

    print(f"PASS: {cases} exact-rational axisymmetric swirl cases")
    print("P3 pressure source = -93/10*alpha^3 + 18*alpha*sigma^2")
    print("L3 = 3*alpha*(60*sigma^2 - 31*alpha^2)/70")
    print("The l=3 logarithmic resonance cancels at sigma^2=31*alpha^2/60.")
    print("Coefficient is independent of viscosity and the l=1 pressure dipole.")
    print("Scope: differentiated asymptotic coefficient matching only; no profile or blow-up proof.")


if __name__ == "__main__":
    main()
