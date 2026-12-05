import unittest

from moana_admission import _check_metric, _finite_number


class StrictAdmissionNumericTests(unittest.TestCase):
    def test_numeric_strings_and_booleans_are_rejected(self):
        self.assertIsNone(_finite_number("0.25"))
        self.assertIsNone(_finite_number(True))
        self.assertEqual(_finite_number(0.25), 0.25)

    def test_nonfinite_and_huge_integer_telemetry_are_rejected(self):
        self.assertIsNone(_finite_number(float("nan")))
        self.assertIsNone(_finite_number(float("inf")))
        self.assertIsNone(_finite_number(10 ** 10000))

    def test_negative_policy_limit_fails_closed(self):
        reasons = []
        _check_metric(
            {"load1_per_vcpu": 0.1},
            "load1_per_vcpu",
            {"max_load1_per_vcpu": -1},
            "max_load1_per_vcpu",
            reasons,
        )
        self.assertIn("invalid_policy_limit:max_load1_per_vcpu", reasons)

    def test_psi_limit_above_100_fails_closed(self):
        reasons = []
        _check_metric(
            {"cpu_psi_some_avg10_percent": 1},
            "cpu_psi_some_avg10_percent",
            {"max_cpu_psi_some_avg10_percent": 101},
            "max_cpu_psi_some_avg10_percent",
            reasons,
        )
        self.assertIn(
            "invalid_policy_limit:max_cpu_psi_some_avg10_percent", reasons
        )

    def test_psi_metric_above_100_is_rejected(self):
        reasons = []
        _check_metric(
            {"cpu_psi_some_avg10_percent": 101},
            "cpu_psi_some_avg10_percent",
            {"max_cpu_psi_some_avg10_percent": 100},
            "max_cpu_psi_some_avg10_percent",
            reasons,
        )
        self.assertIn("out_of_range:cpu_psi_some_avg10_percent", reasons)


if __name__ == "__main__":
    unittest.main()
