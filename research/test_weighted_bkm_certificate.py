import unittest
from fractions import Fraction
from itertools import product

from weighted_bkm_certificate import signed_witness, verify


def row(weights, mass):
    return {"weights": weights, "mass": mass}


class WeightedBKMTests(unittest.TestCase):
    def test_weighted_optimum_and_strict_gain(self):
        rows = [signed_witness([1, "1/4"], 1, 2),
                signed_witness(["1/4", 1], -2, -1)]
        result = verify([0, 1, 3], rows, [], ["4/5", "4/5"], [],
                        kind="optimal", cell_masses=["4/5", "4/5"])
        self.assertEqual(result, {"kind": "optimal", "bound": "8/5"})
        # Exhaustively check the lower bound on a rational grid of masses.
        grid = [Fraction(j, 20) for j in range(41)]
        feasible = [(x, y) for x, y in product(grid, repeat=2)
                    if x + y/4 >= 1 and x/4 + y >= 1]
        self.assertEqual(min(x + y for x, y in feasible), Fraction(8, 5))

    def test_asymmetric_family(self):
        for a, b in product((Fraction(i, 9) for i in range(9)), repeat=2):
            d = 1 - a*b
            x = [(1-a)/d, (1-b)/d]
            result = verify([0, 1, 5], [row([1, str(a)], 1),
                                        row([str(b), 1], 1)], [],
                            [str(x[1]), str(x[0])], [], kind="optimal",
                            cell_masses=[str(v) for v in x])
            self.assertEqual(Fraction(result["bound"]), (2-a-b)/d)

    def test_upper_overlap(self):
        rows = [row([1, 1, 0], 2), row([0, 1, 1], 2)]
        upper = [row([0, 1, 0], 1)]
        self.assertEqual(verify([0, 1, 2, 3], rows, upper, [1, 1], [1],
                                kind="optimal", cell_masses=[1, 1, 1]),
                         {"kind": "optimal", "bound": "3"})

    def test_weighted_inconsistency(self):
        self.assertEqual(verify([0, 1, 2], [row([2, 1], 3)],
                                [row([1, 1], 1)], [1], [2],
                                kind="inconsistent"),
                         {"kind": "inconsistent", "margin": "1"})

    def test_lower_without_primal_and_empty(self):
        self.assertEqual(verify([0, 7], [row([2], 5)], [], ["1/2"], []),
                         {"kind": "lower", "bound": "5/2"})
        self.assertEqual(verify([0, 1], [], [], [], [], kind="optimal",
                                cell_masses=[0]), {"kind": "optimal", "bound": "0"})
        self.assertEqual(verify([0, 1], [], [row([1], 2)], [], [1])["bound"], "0")

    def test_signed_pairing(self):
        self.assertEqual(signed_witness([0, 2], -1, 3), row(["0", "2"], "0"))
        self.assertEqual(signed_witness([1], -4, -3), row(["1"], "3"))
        with self.assertRaises(ValueError):
            signed_witness([1], 1, -1)

    def test_reject_invalid_numeric_and_shape(self):
        for bad in (True, 1.0, "1e0", "01", "1/0", "-1", " "):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                verify([0, 1], [row([bad], 1)], [], [1], [])
        for endpoints in ([0, 0], [1, 0], [-1, 1], [False, 1]):
            with self.subTest(endpoints=endpoints), self.assertRaises(ValueError):
                verify(endpoints, [], [], [], [])
        with self.assertRaises(ValueError):
            verify([0, 1, 2], [row([1], 1)], [], [1], [])
        with self.assertRaises(ValueError):
            verify([0, 1], [row([1], 1)], [], [], [])
        with self.assertRaises(ValueError):
            verify([0, 1], [dict(weights=[1], mass=1, trusted=True)], [], [1], [])

    def test_reject_unsound_certificates(self):
        rows = [row([1], 1)]
        for kwargs in (
            dict(lower_multipliers=["10000000000000001/10000000000000000"]),
            dict(lower_multipliers=[1], kind="optimal", cell_masses=[0]),
            dict(lower_multipliers=[1], kind="optimal", cell_masses=[2]),
            dict(lower_multipliers=[1], kind="optimal"),
            dict(lower_multipliers=[1], cell_masses=[1]),
            dict(lower_multipliers=[1], kind="inconsistent"),
            dict(lower_multipliers=[0], kind="inconsistent"),
            dict(lower_multipliers=[-1]),
        ):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                verify([0, 1], rows, [], upper_multipliers=[], **kwargs)

    def test_zero_envelope_contradiction(self):
        self.assertEqual(verify([0, 1], [row([0], 1)], [], [1], [],
                                kind="inconsistent")["margin"], "1")


if __name__ == "__main__":
    unittest.main()
