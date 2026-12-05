from fractions import Fraction as F

def padd(a, b):
    n = max(len(a), len(b))
    out = [F(0) for _ in range(n)]
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += x
    return out

def pmul(a, b):
    out = [F(0) for _ in range(len(a) + len(b) - 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out

def pscale(c, a):
    return [c * x for x in a]

def pint_m1_1(a):
    return sum((c * F(2, n + 1) for n, c in enumerate(a) if n % 2 == 0), F(0))

def check_exact_pressure_dipole_example():
    mu = [F(0), F(1)]
    one_minus_mu2 = [F(1), F(0), F(-1)]
    ar = [F(-3), F(2), F(9)]
    h = [F(1), F(3)]
    ar2 = pmul(ar, ar)
    tangential_sq = pmul(one_minus_mu2, pmul(h, h))
    a_sq = padd(ar2, tangential_sq)
    moment_integrand = padd(
        pmul(mu, a_sq),
        pscale(F(2), pmul(ar, pmul(one_minus_mu2, h))),
    )
    assert pint_m1_1(a_sq) == F(104, 5)
    assert pint_m1_1(moment_integrand) == F(8)
    assert 2 * pint_m1_1(a_sq) == F(208, 5)  # L_A / pi
    assert -2 * pint_m1_1(moment_integrand) == F(-16)  # m_z / pi

    # l=1 and l=2 poloidal modes: ||P_l||_2^2 = 4*pi/(2*l+1).
    l_mass_over_pi = F(8) + F(168, 5)
    v_mass_over_pi = F(32, 3) + F(864, 5)
    defect_over_pi = v_mass_over_pi - F(4, 3) * l_mass_over_pi
    assert l_mass_over_pi == F(208, 5)
    assert v_mass_over_pi == F(2752, 15)
    assert defect_over_pi == F(128)

    # d_z = m_z/(4*pi) = -4; theorem lower bound D_A/pi >= 40/351.
    d_z = F(-4)
    lower_bound_over_pi = F(8, 27) * d_z * d_z / l_mass_over_pi
    assert lower_bound_over_pi == F(40, 351)
    assert defect_over_pi >= lower_bound_over_pi

def check_stokeslet_pressure_dipole_vanishes():
    mu = [F(0), F(1)]
    ar = [F(0), F(2)]
    a_sq = [F(1), F(0), F(3)]
    at_z = [F(1), F(0), F(-1)]
    moment_integrand = padd(pmul(mu, a_sq), pscale(F(2), pmul(ar, at_z)))
    assert pint_m1_1(moment_integrand) == 0

def check_constant_conversion():
    assert F(3, 1) ** 2 * 6 == F(54)
    assert F(3, 1) ** 2 * 6 / 16 == F(27, 8)
    assert F(8, 27) * F(27, 8) == 1


def pderiv(a):
    return [F(i) * a[i] for i in range(1, len(a))]


def check_homogeneous_source_has_zero_dipole_mode():
    # For psi(mu)=mu+P2(mu), compute h4=div((a.grad)a)*r^4.
    # Its l=1 coefficient is the exact integral of mu*h4 over [-1,1].
    mu = [F(0), F(1)]
    one_minus_mu2 = [F(1), F(0), F(-1)]
    h = [F(1), F(3)]  # psi'(mu)
    ar = [F(-3), F(2), F(9)]
    ar_prime = pderiv(ar)
    h_prime = pderiv(h)

    ar_squared = pmul(ar, ar)
    at_squared = pmul(one_minus_mu2, pmul(h, h))
    br = padd(
        pscale(F(-1), ar_squared),
        padd(
            pmul(one_minus_mu2, pmul(h, ar_prime)),
            pscale(F(-1), at_squared),
        ),
    )

    # b_theta = sin(theta) * G(mu), where
    # G = mu*h^2 - (1-mu^2)*h*h'.
    G = padd(
        pmul(mu, pmul(h, h)),
        pscale(F(-1), pmul(one_minus_mu2, pmul(h, h_prime))),
    )
    div_tangent = padd(
        pscale(F(2), pmul(mu, G)),
        pscale(F(-1), pmul(one_minus_mu2, pderiv(G))),
    )
    h4 = padd(pscale(F(-1), br), div_tangent)
    assert pint_m1_1(pmul(mu, h4)) == 0


if __name__ == "__main__":
    check_exact_pressure_dipole_example()
    check_stokeslet_pressure_dipole_vanishes()
    check_constant_conversion()
    check_homogeneous_source_has_zero_dipole_mode()
    print("PASS: exact-rational pressure-dipole/Hodge-defect regression")
    print("PASS: leading homogeneous r^-4 source has zero l=1 moment")
