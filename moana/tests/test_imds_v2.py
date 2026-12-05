import json
import unittest

from moana.imds_v2 import (
    IDENTITY_DOCUMENT_PATH,
    LOCAL_IPV4_PATH,
    MACS_PATH,
    TOKEN_PATH,
    ImdsNotFound,
    fetch_instance_identity,
)


class FakeImds:
    def __init__(
        self,
        *,
        primary_ip="10.0.0.10",
        primary_device="0",
        token="test-token",
        local_ipv4s_missing=False,
        global_ipv4_missing=False,
    ):
        self.token = token
        self.local_ipv4s_missing = local_ipv4s_missing
        self.global_ipv4_missing = global_ipv4_missing
        self.primary_ip = primary_ip
        self.primary_device = primary_device
        self.calls = []
        self.doc = {
            "instanceId": "i-pinned",
            "instanceType": "m8gd.24xlarge",
            "availabilityZone": "us-east-2b",
            "privateIp": "10.0.0.10",
        }
        self.responses = {
            ("GET", IDENTITY_DOCUMENT_PATH): json.dumps(self.doc),
            ("GET", MACS_PATH): "02:00:00:00:00:01/\n",
            ("GET", f"{MACS_PATH}02:00:00:00:00:01/device-number"): primary_device,
            ("GET", f"{MACS_PATH}02:00:00:00:00:01/vpc-id"): "vpc-pinned",
            ("GET", f"{MACS_PATH}02:00:00:00:00:01/subnet-id"): "subnet-pinned",
            ("GET", f"{MACS_PATH}02:00:00:00:00:01/local-ipv4s"): primary_ip,
            ("GET", LOCAL_IPV4_PATH): primary_ip,
        }

    def __call__(self, method, path, headers, timeout):
        self.calls.append((method, path, dict(headers), timeout))
        if method == "PUT" and path == TOKEN_PATH:
            return self.token
        if path.endswith("/local-ipv4s") and self.local_ipv4s_missing:
            raise ImdsNotFound(method, path)
        if path == LOCAL_IPV4_PATH and self.global_ipv4_missing:
            raise ImdsNotFound(method, path)
        return self.responses[(method, path)]


class ImdsV2Tests(unittest.TestCase):
    def test_fetches_token_then_exact_primary_eni_identity(self):
        fake = FakeImds()
        identity = fetch_instance_identity(requester=fake)
        self.assertEqual(identity.instance_id, "i-pinned")
        self.assertEqual(identity.vpc_id, "vpc-pinned")
        self.assertEqual(identity.subnet_id, "subnet-pinned")
        self.assertEqual(identity.private_ip, "10.0.0.10")
        self.assertEqual(fake.calls[0][0:2], ("PUT", TOKEN_PATH))
        self.assertEqual(
            fake.calls[0][2]["X-aws-ec2-metadata-token-ttl-seconds"], "60"
        )
        self.assertTrue(
            all(
                call[2].get("X-aws-ec2-metadata-token") == "test-token"
                for call in fake.calls[1:]
            )
        )

    def test_empty_token_fails_closed(self):
        with self.assertRaisesRegex(RuntimeError, "empty session token"):
            fetch_instance_identity(requester=FakeImds(token=""))

    def test_non_primary_eni_fails_closed(self):
        with self.assertRaisesRegex(RuntimeError, "exactly one primary"):
            fetch_instance_identity(requester=FakeImds(primary_device="1"))

    def test_primary_ip_mismatch_fails_closed(self):
        with self.assertRaisesRegex(RuntimeError, "does not match"):
            fetch_instance_identity(requester=FakeImds(primary_ip="10.0.0.99"))

    def test_global_primary_ipv4_fallback_is_checked_against_identity_doc(self):
        identity = fetch_instance_identity(
            requester=FakeImds(local_ipv4s_missing=True)
        )
        self.assertEqual(identity.private_ip, "10.0.0.10")

    def test_global_primary_ipv4_fallback_mismatch_fails_closed(self):
        with self.assertRaisesRegex(RuntimeError, "does not match"):
            fetch_instance_identity(
                requester=FakeImds(
                    primary_ip="10.0.0.99", local_ipv4s_missing=True
                )
            )

    def test_identity_document_private_ip_is_used_if_optional_address_keys_are_absent(self):
        identity = fetch_instance_identity(
            requester=FakeImds(
                local_ipv4s_missing=True,
                global_ipv4_missing=True,
            )
        )
        self.assertEqual(identity.private_ip, "10.0.0.10")

    def test_timeout_is_bounded(self):
        with self.assertRaises(ValueError):
            fetch_instance_identity(timeout=10.0, requester=FakeImds())


if __name__ == "__main__":
    unittest.main()
