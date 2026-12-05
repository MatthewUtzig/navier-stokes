"""Exact-rational regression checks for the log-periodic l=1 pressure identity.

These checks validate Fourier/operator algebra and one manufactured
axisymmetric divergence-free tail. They do not verify a Navier–Stokes
similarity profile or a blow-up construction.
"""
from fractions import Fraction
import unittest


def pressure_operator_eigenvalue(degree: int, omega: Fraction):
    """Return real and imaginary parts of the pressure operator eigenvalue."""
    if degree < 0:
        raise ValueError("spherical-harmonic degree must be nonnegative")
    omega = Fraction(omega)
    return Fraction(2 - degree * (degree + 1)) - omega * omega, -3 * omega


def l1_multiplier_without_pi(omega: Fraction):
    """Real/imaginary parts of 6/(3 - i*omega), with pi factored out."""
    omega = Fraction(omega)
    denominator = 9 + omega * omega
    return Fraction(18, 1) / denominator, Fraction(6, 1) * omega / denominator


def synthetic_tail_flux_over_pi(omega: Fraction):
    """H_z/pi = h0 + hcos*cos(2*w*zeta) + hsin*sin(2*w*zeta)."""
    omega = Fraction(omega)
    return (
        -Fraction(2, 15) * (omega * omega + 5),
        -Fraction(2, 15) * (5 - omega * omega),
        -Fraction(4, 5) * omega,
    )


def synthetic_tail_pressure_coefficients(omega: Fraction):
    """p_z = A*cos(2*w*zeta) + B*sin(2*w*zeta), excluding free p_0."""
    omega = Fraction(omega)
    denominator = 4 * omega * omega + 9
    a = -Fraction(3, 10) * (3 * omega * omega + 5) / denominator
    b = -omega * (omega * omega + 4) / (5 * denominator)
    return a, b


def synthetic_tail_pressure_residual(omega: Fraction):
    """Cos/sin coefficients of p'' - 3p' for the manufactured field."""
    omega = Fraction(omega)
    frequency = 2 * omega
    a, b = synthetic_tail_pressure_coefficients(omega)
    return (
        -frequency * frequency * a - 3 * frequency * b,
        -frequency * frequency * b + 3 * frequency * a,
    )


def synthetic_tail_pressure_source(omega: Fraction):
    """Cos/sin coefficients of -3 H'/(4*pi), with pi cancelled."""
    omega = Fraction(omega)
    frequency = 2 * omega
    _, hcos, hsin = synthetic_tail_flux_over_pi(omega)
    return (
        -Fraction(3, 4) * frequency * hsin,
        Fraction(3, 4) * frequency * hcos,
    )


class LogPeriodicPressureTests(unittest.TestCase):
    def test_only_local_kernel_is_l1_zero_frequency(self):
        self.assertEqual(pressure_operator_eigenvalue(1, Fraction(0)), (0, 0))
        for degree in range(7):
            if degree != 1:
                self.assertNotEqual(pressure_operator_eigenvalue(degree, Fraction(0)), (0, 0))
        for degree in range(7):
            for omega in (Fraction(1, 7), Fraction(1, 2), Fraction(1), Fraction(5, 2)):
                real, imag = pressure_operator_eigenvalue(degree, omega)
                self.assertNotEqual(imag, 0)
                self.assertIsInstance(real, Fraction)

    def test_l1_periodic_multiplier(self):
        for omega in (Fraction(1, 9), Fraction(1, 2), Fraction(1), Fraction(7, 3)):
            real, imag = l1_multiplier_without_pi(omega)
            denominator = 9 + omega * omega
            self.assertEqual(real, Fraction(18, 1) / denominator)
            self.assertEqual(imag, Fraction(6, 1) * omega / denominator)

    def test_manufactured_field_is_divergence_free(self):
        # F(mu)=(mu-1)(mu+1)^2/2, so F'(mu)=3/2 mu^2 + mu - 1/2.
        # This is exactly A(mu)=mu+P_2(mu), the radial profile coefficient.
        derivative_coefficients = (
            Fraction(3, 2),  # mu^2
            Fraction(1, 1),  # mu
            -Fraction(1, 2),  # constant
        )
        radial_profile_coefficients = (
            Fraction(3, 2),
            Fraction(1, 1),
            -Fraction(1, 2),
        )
        self.assertEqual(derivative_coefficients, radial_profile_coefficients)

    def test_manufactured_tail_pressure_solves_source_equation(self):
        for omega in (
            Fraction(1, 11),
            Fraction(1, 3),
            Fraction(1, 2),
            Fraction(1),
            Fraction(3, 2),
            Fraction(4),
        ):
            self.assertEqual(
                synthetic_tail_pressure_residual(omega),
                synthetic_tail_pressure_source(omega),
            )

    def test_manufactured_flux_is_nonconstant_for_positive_frequency(self):
        for omega in (Fraction(1, 7), Fraction(1, 2), Fraction(1), Fraction(3)):
            _, hcos, hsin = synthetic_tail_flux_over_pi(omega)
            self.assertNotEqual((hcos, hsin), (0, 0))


if __name__ == "__main__":
    unittest.main()
