"""Exact-rational regression checks for the cutoff profile energy note.

These checks validate two algebraic identities used in the note. They are
not a PDE solver, profile existence test, or proof of a Navier--Stokes result.
"""
from fractions import Fraction as F


def add(a, b):
    out = [F(0)] * max(len(a), len(b))
    for i, value in enumerate(a):
        out[i] += value
    for i, value in enumerate(b):
        out[i] += value
    return trim(out)


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def derivative(a):
    return trim([F(i) * a[i] for i in range(1, len(a))] or [F(0)])


def integrate(a, left=F(0), right=F(1)):
    return sum(
        coefficient * (right ** (i + 1) - left ** (i + 1)) / F(i + 1)
        for i, coefficient in enumerate(a)
    )


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def check_homogeneous_tail_cancellation():
    # chi=1 on rho<=1; on rho=1+t, use the C2 quintic smoothstep
    # chi(t)=1-10t^3+15t^4-6t^5; chi=0 for rho>=2.
    chi = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
    chi_sq = mul(chi, chi)
    d_chi_sq = derivative(chi_sq)
    rho_d_chi_sq = add(d_chi_sq, [F(0)] + d_chi_sq)

    energy = F(1) + integrate(chi_sq)
    dilation = integrate(rho_d_chi_sq)
    assert dilation == -energy
    assert energy + dilation == 0
    return energy, dilation


def check_diffusion_integration_by_parts_sign():
    # w=x^2(1-x)^2 and chi=1-x^2 on [0,1].
    # w and w' vanish at both endpoints, so no boundary term remains.
    w = [F(0), F(0), F(1), F(-2), F(1)]
    chi = [F(1), F(0), F(-1)]
    w_prime = derivative(w)
    w_second = derivative(w_prime)
    chi_sq = mul(chi, chi)
    chi_chi_prime = mul(chi, derivative(chi))
    lhs = -integrate(mul(mul(chi_sq, w), w_second))
    rhs = integrate(mul(chi_sq, mul(w_prime, w_prime)))
    rhs += 2 * integrate(mul(chi_chi_prime, mul(w, w_prime)))
    assert lhs == rhs
    assert integrate(mul(chi_sq, mul(w_prime, w_prime))) > 0
    return lhs, rhs


if __name__ == "__main__":
    energy, dilation = check_homogeneous_tail_cancellation()
    diffusion_lhs, diffusion_rhs = check_diffusion_integration_by_parts_sign()
    print({
        "homogeneous_tail_energy_factor": str(energy),
        "homogeneous_tail_dilation_factor": str(dilation),
        "leading_tail_sum": "0",
        "diffusion_ibp_lhs": str(diffusion_lhs),
        "diffusion_ibp_rhs": str(diffusion_rhs),
        "status": "PASS",
        "scope": "exact algebraic regression only",
    })


import unittest


class CutoffProfileEnergyIdentityTests(unittest.TestCase):
    def test_homogeneous_tail_coefficients_cancel_exactly(self):
        energy, dilation = check_homogeneous_tail_cancellation()
        self.assertEqual(energy, F(643, 462))
        self.assertEqual(dilation, F(-643, 462))
        self.assertEqual(energy + dilation, F(0))

    def test_diffusion_integration_by_parts_has_positive_dissipation(self):
        lhs, rhs = check_diffusion_integration_by_parts_sign()
        self.assertEqual(lhs, F(37, 3465))
        self.assertEqual(lhs, rhs)
        self.assertGreater(lhs, F(0))

    def test_quintic_cutoff_is_exactly_zero_at_outer_endpoint(self):
        chi = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
        self.assertEqual(sum(chi), F(0))
        self.assertEqual(sum(F(i) * chi[i] for i in range(1, len(chi))), F(0))

    def test_cutoff_transition_matches_constant_inner_region(self):
        chi = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
        self.assertEqual(chi[0], F(1))
        self.assertEqual(derivative(chi)[0], F(0))
        self.assertEqual(derivative(derivative(chi))[0], F(0))


if __name__ == "__main__":
    unittest.main()
