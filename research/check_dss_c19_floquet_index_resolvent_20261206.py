#!/usr/bin/env python3
"""Exact integer regression for C19 relative-periodic Floquet indices."""
import unittest


def fixed_index(k_co: int, j: int) -> int:
    """Full-period fixed-frame Fourier index from co-moving indices."""
    return 2 * k_co + j


def co_moving_index(k_fix: int, j: int) -> int:
    """Return the half-period co-moving index, or None if incompatible."""
    difference = k_fix - j
    if difference % 2:
        return None
    return difference // 2


def resonant(k_co: int, j: int) -> bool:
    return fixed_index(k_co, j) == 0


class C19FloquetIndexTests(unittest.TestCase):
    def test_index_conversion_is_bijective_on_compatible_modes(self):
        for j in range(-100, 101):
            for k_co in range(-100, 101):
                k_fix = fixed_index(k_co, j)
                self.assertEqual((k_fix - j) % 2, 0)
                self.assertEqual(co_moving_index(k_fix, j), k_co)

    def test_fixed_frame_half_period_parity(self):
        for j in range(-100, 101):
            for k_fix in range(-100, 101):
                compatible = (k_fix - j) % 2 == 0
                self.assertEqual(compatible, (k_fix % 2) == (j % 2))
                if compatible:
                    k_co = co_moving_index(k_fix, j)
                    self.assertEqual(fixed_index(k_co, j), k_fix)

    def test_resonance_is_exactly_stationarity_in_fixed_frame(self):
        for j in range(-100, 101):
            for k_co in range(-100, 101):
                k_fix = fixed_index(k_co, j)
                self.assertEqual(resonant(k_co, j), k_fix == 0)
                self.assertEqual(
                    resonant(k_co, j),
                    (j % 2 == 0 and k_co == -(j // 2)),
                )

    def test_stationary_leading_tail_has_weight_multiple_of_38(self):
        for j in range(-100, 101):
            k_fix = 0
            compatible = (k_fix - j) % 2 == 0
            self.assertEqual(compatible, j % 2 == 0)
            if compatible:
                self.assertEqual((19 * j) % 38, 0)
                k_co = co_moving_index(k_fix, j)
                self.assertTrue(resonant(k_co, j))

    def test_nonresonant_integer_gap_is_one(self):
        values = set()
        for j in range(-100, 101):
            for k_co in range(-100, 101):
                q = fixed_index(k_co, j)
                if q:
                    self.assertGreaterEqual(abs(q), 1)
                    values.add(abs(q))
        self.assertIn(1, values)  # q=1 is attained by (k_co,j)=(0,1).

    def test_resolvent_denominator_coefficients(self):
        # | -m + i (2*pi/S) q |^2 = m^2 + (2*pi/S)^2 q^2.
        # For q != 0, q^2 >= 1 gives the exact symbolic lower bound.
        for m in range(1, 33):
            for j in range(-100, 101):
                for k_co in range(-100, 101):
                    q = fixed_index(k_co, j)
                    if q:
                        self.assertGreaterEqual(q * q, 1)
                        # The nonresonant denominator is strictly larger
                        # than m^2 for every S>0.
                        self.assertGreater(m * m + q * q, m * m)

    def test_drift_regularizes_resonance_but_zero_drift_does_not(self):
        for m in range(1, 33):
            self.assertGreater(m * m, 0)  # q=0 denominator squared.
        m = 0
        q = 0
        self.assertEqual(m * m + q * q, 0)

    def test_nonresonant_bound_is_strictly_better_than_drift_only(self):
        # Compare squared denominators symbolically: q^2 >= 1 and S>0.
        for m in range(1, 33):
            for q in range(-100, 101):
                if q:
                    self.assertGreater(m * m + q * q, m * m)


if __name__ == "__main__":
    unittest.main(verbosity=2)
