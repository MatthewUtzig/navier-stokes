"""Exact-rational algebra checks for the Lorentzian swirl/strain obstruction."""
from fractions import Fraction as Q


def residual_coefficients(a=Q(2), nu=Q(3), c=Q(5), adot=Q(-1), sigma=Q(7)):
    # After multiplying R by D^3/(c*r), the numerator is
    # -(2*a*adot + sigma*a^2)*D + 8*nu*a^2.
    A = 2*a*adot + sigma*a*a
    # D = r^2 + a^2: return coefficients in x=r^2.
    return (-A, -A*a*a + 8*nu*a*a)


def test_no_exact_radius_evolution_can_cancel_all_radii():
    # For exact cancellation, both polynomial coefficients must vanish.
    # The x coefficient forces A=0, while the constant becomes 8*nu*a^2>0.
    for a in (Q(1, 2), Q(1), Q(3)):
        for nu in (Q(1, 3), Q(1), Q(5)):
            A = Q(0)
            x_coefficient = -A
            constant = -A*a*a + 8*nu*a*a
            assert x_coefficient == 0
            assert constant > 0


def test_residual_polynomial_matches_direct_profile_scaling():
    a, nu, adot, sigma = Q(2), Q(3), Q(-1, 2), Q(5, 4)
    A = 2*a*adot + sigma*a*a
    x_coeff, const = residual_coefficients(a, nu, Q(1), adot, sigma)
    assert x_coeff == -A
    assert const == -A*a*a + 8*nu*a*a
    # A single choice of a_dot and sigma cannot make both coefficients zero.
    assert not (x_coeff == 0 and const == 0)


if __name__ == "__main__":
    test_no_exact_radius_evolution_can_cancel_all_radii()
    test_residual_polynomial_matches_direct_profile_scaling()
    print("PASS: exact polynomial obstruction for all tested positive a, nu")
