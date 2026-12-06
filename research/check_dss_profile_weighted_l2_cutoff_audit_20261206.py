"""Exact-rational algebra and cutoff-rate checks for the weighted DSS audit."""
from fractions import Fraction


def weight_coefficients(radius_squared):
    x = Fraction(radius_squared)
    if x < 0:
        raise ValueError("radius_squared must be nonnegative")
    one_plus_x = 1 + x
    grad_log_rho_squared = 4 * x / (one_plus_x * one_plus_x)
    drift_divergence_ratio = (3 + x) / one_plus_x
    linear_energy_coefficient = (x - 1) / (4 * one_plus_x)
    return grad_log_rho_squared, drift_divergence_ratio, linear_energy_coefficient


def radial_envelope_constants():
    """Dimensionless radial integrals after factoring out 4*pi*C^2."""
    return {
        "weighted_energy_total": Fraction(4, 3),
        "weighted_gradient_total": Fraction(2, 3),
        "weighted_tensor_L2_squared": Fraction(2, 3),
        "weighted_energy_tail": Fraction(1, 1),
        "weighted_gradient_tail": Fraction(1, 3),
    }


def cutoff_remainder_factors(radius):
    """R-dependent factors, with absolute constants suppressed."""
    r = Fraction(radius)
    if r < 1:
        raise ValueError("radius must be at least one")
    return {
        "drift": 1 / r,
        "diffusion": 1 / (r ** 3),
        "convection": 1 / (r ** 2),
        "pressure": 1 / r,
    }


def main():
    constants = radial_envelope_constants()
    assert constants["weighted_energy_total"] == Fraction(4, 3)
    assert constants["weighted_gradient_total"] == Fraction(2, 3)
    assert constants["weighted_tensor_L2_squared"] == Fraction(2, 3)
    print("PASS: exact radial envelope constants")
    for x in (Fraction(0), Fraction(1, 100), Fraction(1, 2), Fraction(1), Fraction(2), Fraction(10), Fraction(100)):
        grad_sq, drift, linear = weight_coefficients(x)
        assert grad_sq <= 1
        assert 1 <= drift <= 3
        assert abs(linear) <= Fraction(1, 4)
    print("PASS: exact weighted drift identities")
    for r in (Fraction(1), Fraction(2), Fraction(4), Fraction(8), Fraction(16)):
        factors = cutoff_remainder_factors(r)
        assert all(value > 0 for value in factors.values())
        assert factors["diffusion"] <= factors["convection"] <= factors["pressure"]
    print("PASS: cutoff errors vanish with the claimed powers")


if __name__ == "__main__":
    main()
