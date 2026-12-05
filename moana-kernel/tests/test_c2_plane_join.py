import importlib.util
import unittest
from pathlib import Path


PACK = (
    Path(__file__).resolve().parents[1]
    / "packs"
    / "navier_stokes"
    / "c2_plane_join"
    / "verify.py"
)
SPEC = importlib.util.spec_from_file_location("c2_plane_join_verify", PACK)
VERIFY = importlib.util.module_from_spec(SPEC)
assert SPEC is not None and SPEC.loader is not None
SPEC.loader.exec_module(VERIFY)


class C2PlaneJoinTests(unittest.TestCase):
    def test_reference_example_passes(self):
        report = VERIFY.verify_certificate(VERIFY.example_certificate())
        self.assertEqual(report["status"], "reference-only-verified")
        self.assertFalse(report["upstream_mapping_verified"])
        self.assertEqual(report["join_order"], 2)
        self.assertEqual(report["function_count"], 2)

    def test_reflected_coordinate_flips_only_first_derivative(self):
        report = VERIFY.verify_certificate(VERIFY.example_certificate())
        z0 = next(item for item in report["functions"] if item["name"] == "Z_0")
        self.assertEqual(z0["left_global_eta_jet"], ["2", "1", "5"])
        self.assertEqual(z0["right_global_eta_jet"], ["2", "1", "5"])

    def test_value_mismatch_is_rejected(self):
        cert = VERIFY.example_certificate()
        cert["functions"][0]["right_jet"][0] = "2"
        with self.assertRaisesRegex(VERIFY.JoinCertificateError, "derivative order 0"):
            VERIFY.verify_certificate(cert)

    def test_first_derivative_mismatch_is_rejected(self):
        cert = VERIFY.example_certificate()
        cert["functions"][0]["right_jet"][1] = "3"
        with self.assertRaisesRegex(VERIFY.JoinCertificateError, "derivative order 1"):
            VERIFY.verify_certificate(cert)

    def test_second_derivative_mismatch_is_rejected(self):
        cert = VERIFY.example_certificate()
        cert["functions"][0]["right_jet"][2] = "4"
        with self.assertRaisesRegex(VERIFY.JoinCertificateError, "derivative order 2"):
            VERIFY.verify_certificate(cert)

    def test_reflected_coordinate_wrong_sign_is_rejected(self):
        cert = VERIFY.example_certificate()
        cert["functions"][1]["left_jet"][1] = "1"
        with self.assertRaisesRegex(VERIFY.JoinCertificateError, "derivative order 1"):
            VERIFY.verify_certificate(cert)

    def test_noncanonical_rational_is_rejected(self):
        cert = VERIFY.example_certificate()
        cert["functions"][0]["left_jet"][0] = "2/2"
        with self.assertRaisesRegex(VERIFY.JoinCertificateError, "not canonical"):
            VERIFY.verify_certificate(cert)

    def test_wrong_jet_length_is_rejected(self):
        cert = VERIFY.example_certificate()
        cert["functions"][0]["left_jet"] = ["1", "2"]
        with self.assertRaisesRegex(VERIFY.JoinCertificateError, "must contain"):
            VERIFY.verify_certificate(cert)

    def test_duplicate_function_names_are_rejected(self):
        cert = VERIFY.example_certificate()
        cert["functions"][1]["name"] = cert["functions"][0]["name"]
        with self.assertRaisesRegex(VERIFY.JoinCertificateError, "unique"):
            VERIFY.verify_certificate(cert)

    def test_unknown_coordinate_convention_is_rejected(self):
        cert = VERIFY.example_certificate()
        cert["functions"][0]["left_coordinate"] = "local_guess"
        with self.assertRaisesRegex(VERIFY.JoinCertificateError, "left_coordinate"):
            VERIFY.verify_certificate(cert)

    def test_non_string_coordinate_is_rejected(self):
        cert = VERIFY.example_certificate()
        cert["functions"][0]["left_coordinate"] = []
        with self.assertRaisesRegex(VERIFY.JoinCertificateError, "left_coordinate"):
            VERIFY.verify_certificate(cert)

    def test_empty_function_list_is_rejected(self):
        cert = VERIFY.example_certificate()
        cert["functions"] = []
        with self.assertRaisesRegex(VERIFY.JoinCertificateError, "nonempty"):
            VERIFY.verify_certificate(cert)

    def test_noninteger_join_order_is_rejected(self):
        cert = VERIFY.example_certificate()
        cert["join_order"] = 2.0
        with self.assertRaisesRegex(VERIFY.JoinCertificateError, "join_order"):
            VERIFY.verify_certificate(cert)


if __name__ == "__main__":
    unittest.main(verbosity=2)
