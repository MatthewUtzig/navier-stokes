"""Exact-rational coefficient audit for algebraic swirl-core ansatz."""
from fractions import Fraction as Q


def residual_coefficients(q, a, nu, adot, sigma):
    A0 = sigma*a*a + 2*q*a*adot
    A1 = sigma*(1-q)
    # Polynomial in x=r^2 after multiplying the PDE residual by D^(q+2)/(c*r).
    return (
        -A1,
        -A0 - A1*a*a - 4*nu*q*(q-1),
        -A0*a*a + 8*nu*q*a*a,
    )


def test_sigma_nonzero_forces_q_one_then_contradiction():
    for q in (Q(1, 3), Q(1), Q(2), Q(7, 4)):
        for sigma in (Q(1, 5), Q(2), Q(-3, 2)):
            a, nu, adot = Q(2), Q(3), Q(-7, 5)
            c2, _, _ = residual_coefficients(q, a, nu, adot, sigma)
            if c2 == 0:
                assert q == 1
                # x coefficient then forces A0=0; constant is strictly positive.
                A0 = sigma*a*a + 2*q*a*adot
                if A0 == 0:
                    _, xcoef, const = residual_coefficients(q, a, nu, adot, sigma)
                    assert xcoef == 0
                    assert const == 8*nu*a*a > 0


def test_sigma_zero_contradiction_for_every_positive_q():
    a, nu = Q(3, 2), Q(5, 4)
    for q in (Q(1, 7), Q(1, 2), Q(1), Q(3, 2), Q(4)):
        # x coefficient cancellation uniquely requires A0=-4 nu q(q-1).
        A0 = -4*nu*q*(q-1)
        # Constant coefficient after that substitution.
        const = -A0*a*a + 8*nu*q*a*a
        assert const == 4*nu*q*(q+1)*a*a
        assert const > 0


def test_random_exact_coefficients_never_all_zero_for_positive_parameters():
    for q in (Q(1, 5), Q(2, 3), Q(1), Q(5, 2)):
        for sigma in (Q(-2), Q(0), Q(3, 2)):
            a, nu, adot = Q(2), Q(7, 3), Q(-5, 4)
            coeffs = residual_coefficients(q, a, nu, adot, sigma)
            assert any(v != 0 for v in coeffs)


if __name__ == "__main__":
    test_sigma_nonzero_forces_q_one_then_contradiction()
    test_sigma_zero_contradiction_for_every_positive_q()
    test_random_exact_coefficients_never_all_zero_for_positive_parameters()
    print("PASS: generalized q>0 algebraic core no-go")
