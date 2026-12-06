import unittest

from moana_contracts import (
    classify_claim,
    validate_result_manifest,
    validate_task_manifest,
)


SHA_A = "a" * 64
SHA_B = "b" * 64
SHA_C = "c" * 64
SHA_D = "d" * 64

TASK = {
    "schema_version": "moana-task-v1",
    "task_id": "ns-pressure-check-001",
    "domain": "navier-stokes",
    "question": "Verify the pressure resonance coefficient.",
    "git_commit": "a" * 40,
    "kernel": {
        "name": "pressure-resonance",
        "version": "1.0.0",
        "sha256": SHA_B,
        "abi_version": "1",
        "target_arch": "aarch64-linux-gnu",
    },
    "inputs": [{
        "name": "profile-coefficients",
        "location": "s3://private-bucket/task-001/input.json",
        "sha256": SHA_C,
        "size_bytes": 128,
    }],
    "budgets": {
        "cpu_slots": 1,
        "memory_gib": 4,
        "wall_seconds": 300,
        "output_bytes": 4096,
    },
    "deterministic_seed": 12345,
    "proof_obligations": ["exact coefficient identity"],
    "result_schema_version": "moana-result-v1",
    "transport": {
        "public_egress": False,
        "path_kind": "same_vpc",
        "transfer_cost_path_verified": True,
        "route_evidence_sha256": SHA_A,
    },
}

POLICY = {
    "worker_pool": {"max_cpu_slots_per_worker": 1},
    "runtime": {"max_wall_seconds": 3600},
}

RESULT = {
    "schema_version": "moana-result-v1",
    "task_id": TASK["task_id"],
    "worker_id": "x24-worker-1",
    "kernel_sha256": SHA_B,
    "input_sha256": [SHA_C],
    "outputs": [{
        "name": "exact-check-report",
        "location": "s3://private-bucket/task-001/result.json",
        "sha256": SHA_D,
        "size_bytes": 256,
    }],
    "exit_code": 0,
    "elapsed_seconds": 12.5,
    "cpu_seconds": 10.0,
    "peak_rss_bytes": 1_000_000,
    "tests": [{"name": "exact-rational-check", "status": "pass"}],
    "proof_status": "numerical",
    "proof_artifacts": {},
}


class MoanaContractTests(unittest.TestCase):
    def test_valid_task_manifest(self):
        self.assertEqual(validate_task_manifest(TASK, POLICY), [])

    def test_task_rejects_bad_commit_and_public_input_url(self):
        task = dict(TASK)
        task["git_commit"] = "not-a-commit"
        task["inputs"] = [dict(TASK["inputs"][0], location="https://example.invalid/input")]
        errors = validate_task_manifest(task, POLICY)
        self.assertIn("invalid:git_commit", errors)
        self.assertIn("public_url_forbidden:inputs[0].location", errors)

    def test_task_rejects_budget_over_policy(self):
        task = dict(TASK)
        task["budgets"] = dict(TASK["budgets"], cpu_slots=2, wall_seconds=4000)
        errors = validate_task_manifest(task, POLICY)
        self.assertIn("budget_exceeds_policy:cpu_slots", errors)
        self.assertIn("budget_exceeds_policy:wall_seconds", errors)

    def test_task_requires_explicit_private_transport_evidence(self):
        task = dict(TASK)
        del task["transport"]
        self.assertIn("missing:transport", validate_task_manifest(task, POLICY))

        task = dict(TASK)
        task["transport"] = {"public_egress": False}
        errors = validate_task_manifest(task, POLICY)
        self.assertIn("transport_path_not_verified_same_vpc", errors)
        self.assertIn("transport_cost_path_not_verified", errors)
        self.assertIn("transport_route_evidence_missing_or_invalid", errors)

    def test_task_rejects_cross_vpc_or_public_transport(self):
        for transport, expected in (
            (
                {
                    "public_egress": True,
                    "path_kind": "same_vpc",
                    "transfer_cost_path_verified": True,
                    "route_evidence_sha256": SHA_A,
                },
                "public_egress_forbidden",
            ),
            (
                {
                    "public_egress": False,
                    "path_kind": "vpc_peering",
                    "transfer_cost_path_verified": True,
                    "route_evidence_sha256": SHA_A,
                },
                "transport_path_not_verified_same_vpc",
            ),
            (
                {
                    "public_egress": False,
                    "path_kind": "same_vpc",
                    "transfer_cost_path_verified": False,
                    "route_evidence_sha256": SHA_A,
                },
                "transport_cost_path_not_verified",
            ),
        ):
            with self.subTest(transport=transport):
                task = dict(TASK)
                task["transport"] = transport
                self.assertIn(expected, validate_task_manifest(task, POLICY))

    def test_task_rejects_secret_fields(self):
        task = dict(TASK)
        task["metadata"] = {"api_token": "must-not-be-present"}
        errors = validate_task_manifest(task, POLICY)
        self.assertTrue(any(x.startswith("secret_field_forbidden:") for x in errors))

    def test_valid_numerical_result_is_not_a_theorem(self):
        errors = validate_result_manifest(RESULT, TASK)
        self.assertEqual(errors, [])
        self.assertEqual(classify_claim(RESULT, errors), "numerical-only")

    def test_numerical_result_with_failed_test_stays_numerical_only(self):
        result = dict(RESULT)
        result["tests"] = [{"name": "exploratory-check", "status": "fail"}]
        errors = validate_result_manifest(result, TASK)
        self.assertEqual(errors, [])
        self.assertEqual(classify_claim(result, errors), "numerical-only")

    def test_claim_classification_requires_explicit_validation(self):
        with self.assertRaises(TypeError):
            classify_claim({"proof_status": "lean-kernel-checked"})

    def test_result_rejects_mismatched_task_kernel_and_input(self):
        result = dict(RESULT)
        result["task_id"] = "different-task"
        result["kernel_sha256"] = SHA_A
        result["input_sha256"] = [SHA_D]
        errors = validate_result_manifest(result, TASK)
        self.assertIn("task_id_mismatch", errors)
        self.assertIn("kernel_digest_mismatch", errors)
        self.assertIn("input_digest_mismatch", errors)

    def test_result_rejects_nonzero_exit_code(self):
        result = dict(RESULT, exit_code=1)
        errors = validate_result_manifest(result, TASK)
        self.assertIn("execution_failed:exit_code", errors)
        self.assertEqual(classify_claim(result, errors), "rejected")

    def test_proof_grade_result_requires_nonempty_passing_tests(self):
        for tests in (
            [],
            [{"name": "certificate-check", "status": "fail"}],
            [{"name": "certificate-check", "status": "skip"}],
        ):
            with self.subTest(tests=tests):
                result = dict(RESULT)
                result["proof_status"] = "interval-validated"
                result["proof_artifacts"] = {
                    "interval_certificate_sha256": SHA_D,
                    "interval_precision_bits": 256,
                }
                result["tests"] = tests
                errors = validate_result_manifest(result, TASK)
                self.assertTrue(errors)
                self.assertEqual(classify_claim(result, errors), "rejected")

    def test_non_mapping_records_fail_closed(self):
        self.assertEqual(validate_result_manifest(None, TASK), ["invalid:result"])
        self.assertEqual(validate_result_manifest(RESULT, None), ["invalid:task"])
        self.assertEqual(validate_task_manifest(None), ["invalid:task"])
        self.assertEqual(validate_task_manifest(TASK, []), ["invalid:policy"])

    def test_malformed_nested_task_and_policy_records_fail_closed(self):
        task = dict(TASK, inputs=42)
        errors = validate_result_manifest(RESULT, task)
        self.assertTrue(any(error.startswith("invalid_task:invalid:inputs") for error in errors))
        policy = dict(POLICY, worker_pool=[])
        self.assertIn("invalid:policy.worker_pool", validate_task_manifest(TASK, policy))

    def test_unhashable_proof_and_test_statuses_fail_closed(self):
        result = dict(RESULT, proof_status=[])
        result["tests"] = [{"name": "bad-status", "status": []}]
        errors = validate_result_manifest(result, TASK)
        self.assertIn("invalid:proof_status", errors)
        self.assertIn("invalid:tests[0].status", errors)
        self.assertEqual(classify_claim(result, errors), "rejected")

    def test_lean_result_requires_kernel_checked_artifacts(self):
        result = dict(RESULT)
        result["proof_status"] = "lean-kernel-checked"
        result["proof_artifacts"] = {
            "lean_version": "4.x",
            "theorem_statement_sha256": SHA_A,
            "proof_artifact_sha256": SHA_D,
        }
        errors = validate_result_manifest(result, TASK)
        self.assertEqual(errors, [])
        self.assertEqual(classify_claim(result, errors), "lean-kernel-checked")

    def test_independent_proof_requires_review_and_artifact(self):
        result = dict(RESULT)
        result["proof_status"] = "independently-proved"
        result["proof_artifacts"] = {"proof_artifact_sha256": SHA_D}
        errors = validate_result_manifest(result, TASK)
        self.assertIn("independent_review_not_recorded", errors)
        self.assertEqual(classify_claim(result, errors), "rejected")

    def test_interval_result_requires_certificate_and_precision(self):
        result = dict(RESULT)
        result["proof_status"] = "interval-validated"
        result["proof_artifacts"] = {
            "interval_certificate_sha256": SHA_D,
            "interval_precision_bits": 256,
        }
        self.assertEqual(validate_result_manifest(result, TASK), [])

    def test_result_rejects_nonfinite_or_boolean_timing_metrics(self):
        for value in (float("nan"), float("inf"), float("-inf"), True, False):
            for field in ("elapsed_seconds", "cpu_seconds"):
                with self.subTest(field=field, value=value):
                    result = dict(RESULT)
                    result[field] = value
                    errors = validate_result_manifest(result, TASK)
                    self.assertIn(f"invalid:{field}", errors)


if __name__ == "__main__":
    unittest.main()
