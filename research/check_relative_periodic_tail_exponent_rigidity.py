#!/usr/bin/env python3
"""Exact rational bookkeeping for the relative-periodic tail-rigidity note.

This checks exponent ordering and drift coefficients only. The Floquet norm
argument and asymptotic limits are proved analytically in the accompanying
Markdown note; this script is not a Navier-Stokes solver or profile verifier.
"""
from fractions import Fraction as F


def drift_coefficient(alpha: F) -> F:
    """Coefficient of r**(-alpha) in 1/2 (y.grad + 1)."""
    return (F(1) - alpha) / 2


def diffusion_exponent(alpha: F) -> F:
    return alpha + 2


def quadratic_exponent(alpha: F) -> F:
    return 2 * alpha + 1


def floquet_log_multiplier(alpha: F, period: F) -> F:
    """Log of the relative-periodic norm multiplier over one period."""
    return (alpha - 1) * period / 2


def check_leading_power_rigidity() -> None:
    samples = (F(1, 2), F(3, 4), F(1), F(5, 4), F(3, 2), F(2), F(3))
    for alpha in samples:
        assert diffusion_exponent(alpha) > alpha
        assert quadratic_exponent(alpha) > alpha
        if alpha == 1:
            assert drift_coefficient(alpha) == 0
        else:
            assert drift_coefficient(alpha) != 0

    # For alpha=1, both viscous and quadratic terms first enter at r**(-3).
    assert diffusion_exponent(F(1)) == F(3)
    assert quadratic_exponent(F(1)) == F(3)


def check_subleading_gap() -> None:
    period = F(7, 3)
    for beta in (F(5, 4), F(3, 2), F(2), F(5, 2), F(11, 4)):
        assert F(1) < beta < F(3)
        assert drift_coefficient(beta) < 0
        assert floquet_log_multiplier(beta, period) > 0

    # At beta=3 the drift coefficient is -1 and matches the r**(-3) source.
    assert drift_coefficient(F(3)) == F(-1)
    assert diffusion_exponent(F(1)) == F(3)
    assert quadratic_exponent(F(1)) == F(3)
    assert floquet_log_multiplier(F(3), period) == period


def log_drift_coefficient(gamma: F) -> F:
    """Coefficient of r^-1 (log r)^(-gamma-1) from the leading log tail."""
    return -gamma / 2


def log_correction_slope(gamma: F) -> F:
    """The next log coefficient B must satisfy d_s B = gamma*A/2."""
    return gamma / 2


def log_period_pairing_increment(gamma: F, period: F, norm_squared: F) -> F:
    """Change in <B,A> over one period forced by the log-tail coefficient."""
    return log_correction_slope(gamma) * period * norm_squared


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def mat_vec(matrix, vector):
    return tuple(sum(F(matrix[i][j]) * vector[j] for j in range(3)) for i in range(3))


def determinant3(matrix):
    a, b, c = matrix
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def check_logarithmic_tail_rigidity() -> None:
    period = F(7, 3)
    norm_squared = F(11, 5)
    samples = (F(-2), F(-1, 3), F(0), F(1, 2), F(3, 2))
    for gamma in samples:
        drift = log_drift_coefficient(gamma)
        slope = log_correction_slope(gamma)
        increment = log_period_pairing_increment(gamma, period, norm_squared)
        assert slope == -drift
        if gamma == 0:
            assert increment == 0
        else:
            assert increment != 0


def check_orthogonal_pairing_invariance() -> None:
    identity = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    rotation = ((0, -1, 0), (1, 0, 0), (0, 0, 1))
    reflection = ((-1, 0, 0), (0, 1, 0), (0, 0, 1))
    vector_a = (F(1), F(2), F(-1))
    vector_b = (F(3), F(-2), F(4))
    for matrix in (identity, rotation, reflection):
        for i in range(3):
            for j in range(3):
                gram = sum(F(matrix[k][i]) * F(matrix[k][j]) for k in range(3))
                assert gram == (F(1) if i == j else F(0))
        assert dot(mat_vec(matrix, vector_a), mat_vec(matrix, vector_b)) == dot(vector_a, vector_b)
    assert determinant3(reflection) == -1


def main() -> None:
    check_leading_power_rigidity()
    check_subleading_gap()
    check_logarithmic_tail_rigidity()
    check_orthogonal_pairing_invariance()
    print("PASS: exact algebraic/log tail exponents, drift/Floquet coefficients, and O(3) pairing examples")
    print("NOTE: asymptotic hypotheses and the general angular-pairing argument remain analytic")


if __name__ == "__main__":
    main()
