import random
import unittest

from actuator_lattice_avoidance_audit import (
    SCHEMA, forbidden_witness, harmonic, lattice_preimage, verify_actuator,
)
from test_weight_system_symmetry_audit import system


def cert(J=1):
    w = system()
    for piece in w["eps"] + w["mu"]:
        piece["modes"] = {"default": False, "exceptions": []}
    return {"schema": SCHEMA, "weight_system": w, "azimuth_order": 19,
            "jmax": J, "actuator_modes": [[[0, 0]]]}


def H(m, J):
    return {harmonic(m, (p,q)) for p in range(-J,J+1) for q in range(-J,J+1)}


class ActuatorLatticeTests(unittest.TestCase):
    def test_exact_inverse_and_cardinality(self):
        for m in (1, 2, 19):
            for J in range(5):
                points = H(m,J)
                self.assertEqual(len(points), (2*J+1)**2)
                for xi in points:
                    pq = lattice_preimage(m,J,xi)
                    self.assertEqual(harmonic(m,pq), xi)
                    self.assertIn((-xi[0],-xi[1]), points)
                    self.assertIn((xi[0],-xi[1]), points)

    def test_parity_divisibility_and_boundary(self):
        self.assertIsNone(lattice_preimage(19, 1, (0,19)))
        self.assertIsNone(lattice_preimage(19, 1, (1,20)))
        self.assertIsNone(lattice_preimage(19, 1, (3,19)))
        self.assertEqual(lattice_preimage(19,1,(0,38)), (1,-1))
        self.assertEqual(lattice_preimage(19,1,(-2,0)), (-1,-1))

    def test_exhaustive_small_set_oracle(self):
        rng = random.Random(20261205)
        for m in (1,2,19):
            for J in range(4):
                points = H(m,J)
                population = sorted(points | {(0,1),(1,0),(101,101)})
                for _ in range(35):
                    exc = frozenset(rng.sample(population, rng.randrange(len(population)+1)))
                    for default in (False, True):
                        actual = {xi for xi in points if default != (xi in exc)}
                        # Also compare the exact signed PieceWeights.inPiece predicate.
                        signed = {xi for xi in points if default != (xi in exc)
                                  or default != ((-xi[0],-xi[1]) in exc)}
                        self.assertEqual(bool(actual), bool(signed))
                        witness = forbidden_witness(m,J,(default,exc))
                        self.assertEqual(witness is None, not actual)
                        if witness is not None:
                            self.assertIn(witness, actual)

    def test_large_cutoff_no_quadratic_search(self):
        J = 10**9
        exc = frozenset({harmonic(19,(-J,-J)), harmonic(19,(-J,-J+1))})
        self.assertEqual(forbidden_witness(19,J,(True,exc)),
                         harmonic(19,(-J,-J+2)))
        self.assertIsNone(forbidden_witness(19,J,(False,frozenset())))
        c = cert(J)
        self.assertEqual(verify_actuator(c)["harmonic_count"], (2*J+1)**2)

    def test_full_normalized_system(self):
        r = verify_actuator(cert())
        self.assertTrue(r["normalized_mode_avoidance_verified"])
        self.assertEqual(r["harmonic_count"],9)
        self.assertEqual(r["pieces_checked"],3)
        self.assertFalse(r["full_actuator_instance_verified"])
        self.assertFalse(r["full_certificate_verified"])

    def test_cofinite_complete_exclusion(self):
        c = cert()
        c["weight_system"]["mu"][0]["modes"] = {
            "default": True, "exceptions": [list(x) for x in sorted(H(19,1))]}
        self.assertTrue(verify_actuator(c)["normalized_mode_avoidance_verified"])
        c["weight_system"]["mu"][0]["modes"]["exceptions"].remove([0,0])
        with self.assertRaisesRegex(ValueError, "forbidden harmonic"):
            verify_actuator(c)

    def test_finite_negative_label_forbidden(self):
        c = cert()
        c["weight_system"]["mu"][0]["modes"]["exceptions"] = [[-2,0]]
        with self.assertRaisesRegex(ValueError, r"forbidden harmonic \(-2, 0\)"):
            verify_actuator(c)

    def test_off_lattice_modes_do_not_interfere(self):
        c = cert()
        c["weight_system"]["mu"][0]["modes"]["exceptions"] = [[0,1],[0,-1],[0,19],[0,-19]]
        self.assertTrue(verify_actuator(c)["normalized_mode_avoidance_verified"])

    def test_actuator_diamond_not_square_in_original_coordinates(self):
        c = cert()
        c["actuator_modes"] = [[[2,1]]]
        self.assertTrue(verify_actuator(c)["normalized_actuator_mode_bounds_verified"])
        c["actuator_modes"] = [[[1,-1]]]
        with self.assertRaisesRegex(ValueError,"outside cutoff"):
            verify_actuator(c)

    def test_invalid_parameters(self):
        for k,v in (("azimuth_order",0),("jmax",-1),("jmax",True)):
            c = cert()
            c[k]=v
            with self.assertRaises(ValueError):
                verify_actuator(c)

    def test_zero_cutoff_origin(self):
        c = cert(0)
        self.assertEqual(verify_actuator(c)["harmonic_count"],1)
        c["weight_system"]["mu"][0]["modes"] = {"default":True,"exceptions":[[0,0]]}
        self.assertTrue(verify_actuator(c)["normalized_mode_avoidance_verified"])


if __name__ == "__main__":
    unittest.main()
