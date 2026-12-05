"""Synthetic exact-rational regressions, no external dependencies."""
import itertools
import random
import unittest
from fractions import Fraction as F
from b41_spectral_moment_bound import certify


def diagonal_box(centers, radii):
    return [[(c-r, c+r) if i == j else (0, 0)
             for j in range(len(centers))]
            for i, (c, r) in enumerate(zip(centers, radii))]


def exact_moment(d, y, p):
    # Independent cycle expansion, not the checker's matrix powers.
    m = len(y[0])
    def gram(j, k):
        return sum((row[j]*row[k]/di for row, di in zip(y, d)), F(0))
    total = F(0)
    for cycle in itertools.product(range(m), repeat=p):
        term = F(1)
        for j in range(p):
            term *= gram(cycle[j], cycle[(j+1) % p])
        total += term
    return total


class TestSpectralMoment(unittest.TestCase):
    def test_full_rank_box(self):
        box = diagonal_box([F(101,100), F(84,100), F(84,100)], [F(1,100)]*3)
        for p in (1, 2):
            self.assertFalse(certify([1]*3, box, 1, p, "1/100")["pass"])
        r = certify([1]*3, box, 1, 3, "1/100")
        self.assertTrue(r["pass"])
        self.assertEqual(r["upper"], F(51,50)**6 + 2*F(17,20)**6)
        self.assertEqual(r["threshold"], 2*F(99,100)**3)

    def test_equality_rejected(self):
        box = diagonal_box([F(1,2), F(1,2), F(0)], [F(0)]*3)
        for p in range(1, 5):
            r = certify([1]*3, box, 1, p, "3/4")
            self.assertEqual(r["upper"], r["threshold"])
            self.assertFalse(r["pass"])

    def test_signed_cancellation(self):
        box = [[(F(1,2),F(1,2)), (F(1,2),F(1,2))],
               [(F(1,2),F(1,2)), (F(-1,2),F(-1,2))]]
        self.assertEqual(certify([1,1], box, 0, 2, "1/10")["upper"], F(1,2))

    def test_no_columns(self):
        self.assertTrue(certify([1,2], [[],[]], 0, 3, "1/2")["pass"])

    def test_interval_sample_dominance(self):
        rng = random.Random(20261205)
        for _ in range(18):
            d = [F(rng.randint(1,4)) for _ in range(3)]
            box = []
            for i in range(3):
                row = []
                for j in range(2):
                    c, r = F(rng.randint(-5,5),4), F(rng.randint(0,3),4)
                    row.append((c-r,c+r))
                box.append(row)
            bounds = {p:certify(d,box,1,p,"1/8")["upper"] for p in (1,2,3)}
            # All 64 corners, plus center, of each 3x2 independent box.
            for signs in itertools.product((0,1), repeat=6):
                y = [[box[i][j][signs[2*i+j]] for j in range(2)] for i in range(3)]
                for p in (1,2,3):
                    self.assertLessEqual(exact_moment(d,y,p), bounds[p])
            y = [[sum(pair)/2 for pair in row] for row in box]
            for p in (1,2,3):
                self.assertLessEqual(exact_moment(d,y,p),bounds[p])

    def test_bad_inputs(self):
        for args in [
            ([0], [[(0,1)]], 0, 1, "1/2"),
            ([1], [[(1,0)]], 0, 1, "1/2"),
            ([1], [[(0.0,1)]], 0, 1, "1/2"),
            ([1], [[(0,1)]], 0, 0, "1/2"),
            ([1], [[(0,1)]], 0, 1, 1),
            ([1], [[(0,1)]], True, 1, "1/2"),
            ([1], [[(0,1)]], 1, 1, "1/2"),
            ([1], [[(0,1)]*100], 0, 8, "1/2"),
        ]:
            with self.assertRaises(ValueError):
                certify(*args)


if __name__ == "__main__":
    unittest.main()
