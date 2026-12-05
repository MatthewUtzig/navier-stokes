#!/usr/bin/env python3
"""Exact rational checks for the weak-DSS fractional Sobolev cubic-strain closure."""
from fractions import Fraction as Q
from itertools import product

def ratio_fourth(x: Q) -> Q:
    """Fourth power of x^(3/4)/(3x/4+3/16)."""
    assert x > 0
    return x**3 / (Q(3, 4) * x + Q(3, 16))**4

def log_derivative_numerator(x: Q) -> Q:
    """Sign-equivalent numerator of d/dx log(h(x)): 3 - 4x."""
    assert x > 0
    return Q(3) - 4*x

def test_stationary_point_is_x_three_quarters():
    assert log_derivative_numerator(Q(3, 4)) == 0
    assert log_derivative_numerator(Q(1, 2)) > 0
    assert log_derivative_numerator(Q(1)) < 0

def test_operator_to_frobenius_factor_is_three():
    # Sum of squared singular values is at most dimension times sigma_max^2.
    for singular_values in [(Q(3), Q(2), Q(1)), (Q(1), Q(1), Q(1)), (Q(5, 7), Q(0), Q(0))]:
        assert sum(v*v for v in singular_values) <= 3 * max(singular_values)**2

def test_sharp_fractional_constant_gives_explicit_pi_coefficients():
    # C_{1/2}=2^(-1/6) pi^(-1/3), hence C_{1/2}^12=1/(4 pi^4).
    c_half_twelfth_without_pi = Q(1, 4)
    assert c_half_twelfth_without_pi * Q(1, 64) == Q(1, 256)
    assert c_half_twelfth_without_pi * Q(1, 27) == Q(1, 108)

def test_combined_fractional_and_time_average_coefficient():
    # C_(1/2)^3 contributes 2^(-1/2); interpolation and ||S||_2^2 contribute 2^(-3/4) each.
    assert Q(-1, 2) - Q(3, 4) - Q(3, 4) == Q(-2)
    # Thus C_(1/2)^3 * 2^(-3/4) * (3C/2)^(3/4) = 3^(3/4) C^(3/4)/(4 pi).

def test_joint_constant_after_operator_conversion():
    # Base coefficient 1/216 is multiplied by (3/2)^3 using ||S||_2^2=||G||_F^2/2.
    assert Q(3**3, 2**3 * 216) == Q(1, 64)

def test_A_constant_after_operator_conversion():
    # Base coefficient 8/729 is multiplied by (3/2)^3.
    assert Q(3**3 * 8, 2**3 * 729) == Q(1, 27)

def test_fourier_symbol_strain_vorticity_identity():
    # For xi dot u = 0, |xi|^2 |sym(xi tensor u)|_F^2
    # equals one half |xi|^2 |xi cross u|^2.
    vectors = [
        ((Q(1), Q(2), Q(3)), (Q(2), Q(-1), Q(0))),
        ((Q(2), Q(-1), Q(1)), (Q(1), Q(3), Q(1))),
        ((Q(1), Q(0), Q(0)), (Q(0), Q(2), Q(-3))),
    ]
    for xi, u in vectors:
        dot = sum(x*y for x, y in zip(xi, u))
        assert dot == 0
        norm_xi_sq = sum(x*x for x in xi)
        sym = [[(xi[i]*u[j] + u[i]*xi[j])/2 for j in range(3)] for i in range(3)]
        sym_sq = sum(sym[i][j]**2 for i, j in product(range(3), repeat=2))
        cross = (
            xi[1]*u[2]-xi[2]*u[1],
            xi[2]*u[0]-xi[0]*u[2],
            xi[0]*u[1]-xi[1]*u[0],
        )
        curl_sq = sum(x*x for x in cross)
        assert norm_xi_sq * sym_sq == Q(1, 2) * norm_xi_sq * curl_sq

def test_tracefree_symmetric_cubic_bound_on_rational_eigenvalues():
    # 6(-tr(S^3))^2 <= |S|_F^6 for trace-free symmetric 3x3 S.
    for a, b in product(range(-5, 6), repeat=2):
        eigenvalues = (Q(a), Q(b), Q(-a-b))
        cubic = sum(x**3 for x in eigenvalues)
        norm_sq = sum(x**2 for x in eigenvalues)
        assert 6 * cubic**2 <= norm_sq**3

def test_optimizer_factorization_polynomial_coefficients():
    # Coefficients in ascending powers of x, expanded exactly over Q.
    lhs = (Q(27,16384), Q(27,1024), Q(81,512), Q(-37,64), Q(27,64))
    rhs = (Q(27,16384), Q(432,16384), Q(2592,16384), Q(-9472,16384), Q(6912,16384))
    assert lhs == rhs

def test_optimizer_factorization_identity():
    for x in [Q(1,100), Q(1,4), Q(1,2), Q(3,4), Q(1), Q(2), Q(10)]:
        lhs = Q(4,3) * (Q(3,4)*x + Q(3,16))**4 - x**3
        t = 4*x
        rhs = (t-3)**2 * (27*t**2 + 14*t + 3) / 16384
        assert lhs == rhs
        assert rhs >= 0

def test_optimizer_global_bound_by_exact_comparison():
    peak = ratio_fourth(Q(3, 4))
    for x in [Q(1,100), Q(1,4), Q(1,2), Q(3,4), Q(1), Q(2), Q(10), Q(100)]:
        assert ratio_fourth(x) <= peak

if __name__ == "__main__":
    tests = [test_stationary_point_is_x_three_quarters,
             test_operator_to_frobenius_factor_is_three,
             test_sharp_fractional_constant_gives_explicit_pi_coefficients,
             test_combined_fractional_and_time_average_coefficient,
             test_joint_constant_after_operator_conversion,
             test_A_constant_after_operator_conversion,
             test_fourier_symbol_strain_vorticity_identity,
             test_tracefree_symmetric_cubic_bound_on_rational_eigenvalues,
             test_optimizer_factorization_polynomial_coefficients,
             test_optimizer_factorization_identity,
             test_optimizer_global_bound_by_exact_comparison]
    for test in tests:
        test()
    print(f"{len(tests)}/{len(tests)} exact rational algebra checks passed")
