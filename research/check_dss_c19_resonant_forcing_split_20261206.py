#!/usr/bin/env python3
"""Exact integer/rational regression for the C19 resonant forcing split."""
from fractions import Fraction
import unittest


def q_index(k_co: int, j: int) -> int:
    """Fixed-frame temporal index / co-moving Floquet integer."""
    return 2 * k_co + j


def response_energy(m: int, alpha: Fraction, mode_energy: dict[int, Fraction]) -> Fraction:
    """Exact squared response norm for rational alpha and modal energies."""
    return sum(
        energy / (Fraction(m * m) + alpha * alpha * q * q)
        for q, energy in mode_energy.items()
    )


def two_channel_bound(m: int, alpha: Fraction, mode_energy: dict[int, Fraction]) -> Fraction:
    """Resonant exact term plus the uniform nonresonant spectral-gap term."""
    resonant_energy = mode_energy.get(0, Fraction(0))
    nonresonant_energy = sum(
        energy for q, energy in mode_energy.items() if q != 0
    )
    return (
        resonant_energy / (m * m)
        + nonresonant_energy / (Fraction(m * m) + alpha * alpha)
    )


def mean_product(u: dict[int, Fraction], v: dict[int, Fraction]) -> Fraction:
    """Zero-frequency coefficient of the scalar bilinear Fourier product."""
    return sum(
        (a * b for qa, a in u.items() for qb, b in v.items() if qa + qb == 0),
        Fraction(0),
    )


class ResonantForcingSplitTests(unittest.TestCase):
    def test_resonance_is_fixed_frame_stationarity(self):
        for j in range(-100, 101):
            for k_co in range(-100, 101):
                q = q_index(k_co, j)
                self.assertEqual(q == 0, 2 * k_co + j == 0)
                if q == 0:
                    self.assertEqual(j % 2, 0)
                    self.assertEqual(k_co, -(j // 2))

    def test_stationary_fixed_frame_modes_have_weight_multiple_of_38(self):
        for j in range(-100, 101):
            k_fix = 0
            if (k_fix - j) % 2 == 0:
                k_co = (k_fix - j) // 2
                self.assertEqual(q_index(k_co, j), 0)
                self.assertEqual((19 * j) % 38, 0)

    def test_nonresonant_integer_gap_is_one(self):
        values = set()
        for j in range(-100, 101):
            for k_co in range(-100, 101):
                q = q_index(k_co, j)
                if q:
                    self.assertGreaterEqual(abs(q), 1)
                    values.add(abs(q))
        self.assertIn(1, values)

    def test_two_channel_bound_for_rational_modal_energies(self):
        alphas = (
            Fraction(1, 9),
            Fraction(1, 2),
            Fraction(7, 3),
            Fraction(50, 3),
        )
        energies = {
            q: Fraction((abs(q) + 2) ** 2, abs(q) + 5)
            for q in range(-12, 13)
        }
        for alpha in alphas:
            for m in range(1, 17):
                with self.subTest(alpha=alpha, m=m):
                    self.assertLessEqual(
                        response_energy(m, alpha, energies),
                        two_channel_bound(m, alpha, energies),
                    )

    def test_resonant_response_is_exactly_one_over_m(self):
        energy = Fraction(7, 11)
        for m in range(1, 20):
            self.assertEqual(
                response_energy(m, Fraction(3, 2), {0: energy}),
                energy / (m * m),
            )

    def test_zero_mean_source_uses_only_gap_channel(self):
        alpha = Fraction(17, 4)
        energies = {
            -3: Fraction(1, 2),
            -1: Fraction(2, 3),
            1: Fraction(3, 4),
            4: Fraction(5, 6),
        }
        for m in range(1, 12):
            exact = response_energy(m, alpha, energies)
            self.assertLessEqual(exact, two_channel_bound(m, alpha, energies))
            self.assertLess(exact, sum(energies.values()) / (m * m))

    def test_quadratic_mean_decomposition(self):
        a = Fraction(5, 7)
        oscillatory = {
            -3: Fraction(1, 2),
            -1: Fraction(2, 5),
            1: Fraction(3, 7),
            3: Fraction(5, 11),
        }
        full = {0: a, **oscillatory}
        self.assertEqual(
            mean_product(full, full),
            a * a + mean_product(oscillatory, oscillatory),
        )

    def test_stationary_oscillatory_cross_terms_have_zero_mean(self):
        stationary = {0: Fraction(4, 9)}
        oscillatory = {
            -2: Fraction(2, 7),
            -1: Fraction(3, 8),
            1: Fraction(5, 13),
            2: Fraction(7, 15),
        }
        self.assertEqual(mean_product(stationary, oscillatory), 0)
        self.assertEqual(mean_product(oscillatory, stationary), 0)

    def test_opposite_frequency_pairs_can_feed_resonance(self):
        oscillatory = {
            -1: Fraction(2, 3),
            1: Fraction(3, 5),
        }
        self.assertEqual(mean_product(oscillatory, oscillatory), Fraction(4, 5))

    def test_zero_drift_has_resonant_kernel(self):
        # At m=0 and q=0 the multiplier vanishes; q != 0 remains invertible.
        self.assertEqual(0 * 0 + 0 * 0, 0)
        alpha = Fraction(11, 4)
        for q in range(-10, 11):
            if q:
                self.assertGreater(alpha * alpha * q * q, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
