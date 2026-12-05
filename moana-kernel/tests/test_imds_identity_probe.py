import json
import platform
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import URLError
from urllib.parse import urlparse
from urllib.request import ProxyHandler, build_opener

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from imds_identity_probe import _build_default_imds_opener, collect_identity


TOKEN_URL = "http://169.254.169.254/latest/api/token"
MAC = "02:00:00:00:00:01"
BASE = "/latest/meta-data/"


class FakeResponse:
    def __init__(self, body: str):
        self.body = body.encode("utf-8")
        self.closed = False

    def read(self) -> bytes:
        return self.body

    def close(self) -> None:
        self.closed = True


class RedirectResponse(FakeResponse):
    def geturl(self) -> str:
        return "http://example.invalid/redirected-metadata"


class FakeIMDS:
    def __init__(self, metadata: dict[str, str], token: str = "test-token"):
        self.metadata = metadata
        self.token = token
        self.requests = []
        self.responses = []

    def __call__(self, request, timeout: float):
        self.requests.append((request, timeout))
        if request.full_url == TOKEN_URL:
            if request.get_method() != "PUT":
                raise AssertionError("IMDSv2 token must use PUT")
            headers = {key.lower(): value for key, value in request.header_items()}
            if headers.get("x-aws-ec2-metadata-token-ttl-seconds") != "60":
                raise AssertionError("token TTL must be bounded")
            response = FakeResponse(self.token)
            self.responses.append(response)
            return response

        if request.get_method() != "GET":
            raise AssertionError("metadata reads must use GET")
        headers = {key.lower(): value for key, value in request.header_items()}
        if headers.get("x-aws-ec2-metadata-token") != self.token:
            raise AssertionError("every metadata GET must carry the IMDSv2 token")
        path = urlparse(request.full_url).path
        if path not in self.metadata:
            raise URLError("metadata path not present in fake")
        response = FakeResponse(self.metadata[path])
        self.responses.append(response)
        return response


def valid_metadata() -> dict[str, str]:
    prefix = BASE + "network/interfaces/macs/" + MAC + "/"
    return {
        BASE + "instance-id": "i-0123456789abcdef0",
        BASE + "instance-type": "m8gd.24xlarge",
        BASE + "local-ipv4": "10.0.0.10",
        BASE + "placement/availability-zone": "us-east-2b",
        BASE + "network/interfaces/macs/": MAC + "/\n",
        prefix + "vpc-id": "vpc-0123456789abcdef0",
        prefix + "subnet-id": "subnet-0123456789abcdef0",
    }


class IMDSIdentityProbeTests(unittest.TestCase):
    def test_default_opener_bypasses_environment_configured_proxies(self):
        proxy_environment = {
            "http_proxy": "http://proxy.invalid:3128",
            "https_proxy": "http://proxy.invalid:3128",
            "HTTP_PROXY": "http://proxy.invalid:3128",
            "HTTPS_PROXY": "http://proxy.invalid:3128",
            "all_proxy": "http://proxy.invalid:3128",
            "ALL_PROXY": "http://proxy.invalid:3128",
        }
        with patch.dict("os.environ", proxy_environment, clear=True):
            default_opener = build_opener()
            isolated_opener = _build_default_imds_opener()
        default_proxy_handlers = [
            handler for handler in default_opener.handlers if isinstance(handler, ProxyHandler)
        ]
        isolated_proxy_handlers = [
            handler for handler in isolated_opener.handlers if isinstance(handler, ProxyHandler)
        ]
        self.assertEqual(len(default_proxy_handlers), 1)
        self.assertEqual(
            default_proxy_handlers[0].proxies.get("http"),
            "http://proxy.invalid:3128",
        )
        self.assertEqual(isolated_proxy_handlers, [])

    def test_collects_untrusted_identity_with_imdsv2_only(self):
        opener = FakeIMDS(valid_metadata())
        result = collect_identity(
            urlopen_fn=opener,
            timeout_seconds=1.0,
            observed_at_utc="2026-12-05T00:00:00Z",
        )
        self.assertEqual(result["schema"], "moana.raw-ec2-identity-observation.v1")
        self.assertEqual(result["trust"], "unattested_local_observation")
        self.assertEqual(result["instance_id_observed"], "i-0123456789abcdef0")
        self.assertEqual(result["instance_type_observed"], "m8gd.24xlarge")
        self.assertEqual(result["host_architecture_observed"], platform.machine().lower())
        self.assertEqual(result["private_ipv4_observed"], "10.0.0.10")
        self.assertEqual(result["availability_zone_observed"], "us-east-2b")
        self.assertEqual(result["vpc_ids_observed"], ["vpc-0123456789abcdef0"])
        self.assertEqual(result["subnet_ids_observed"], ["subnet-0123456789abcdef0"])
        self.assertEqual(result["network_interfaces_observed"], [{
            "vpc_id_observed": "vpc-0123456789abcdef0",
            "subnet_id_observed": "subnet-0123456789abcdef0",
        }])
        self.assertEqual(result["admission_decision"], "not_authorized")
        self.assertIs(result["dispatch_authorized"], False)
        self.assertEqual(result["errors"], [])
        self.assertNotIn("test-token", json.dumps(result))
        self.assertTrue(all(response.closed for response in opener.responses))

        requested = [request.full_url for request, _ in opener.requests]
        self.assertIn(TOKEN_URL, requested)
        self.assertFalse(any("/iam/" in url or "user-data" in url or "public-keys" in url
                             for url in requested))
        self.assertTrue(all(timeout <= 1.0 for _, timeout in opener.requests))

    def test_multiple_interfaces_are_reported_as_observations(self):
        metadata = valid_metadata()
        mac2 = "02:00:00:00:00:02"
        prefix2 = BASE + "network/interfaces/macs/" + mac2 + "/"
        metadata[BASE + "network/interfaces/macs/"] = MAC + "/\n" + mac2 + "/\n"
        metadata[prefix2 + "vpc-id"] = "vpc-abcdef01234567890"
        metadata[prefix2 + "subnet-id"] = "subnet-abcdef01234567890"
        result = collect_identity(urlopen_fn=FakeIMDS(metadata))
        self.assertEqual(
            result["vpc_ids_observed"],
            ["vpc-0123456789abcdef0", "vpc-abcdef01234567890"],
        )
        self.assertEqual(
            result["subnet_ids_observed"],
            ["subnet-0123456789abcdef0", "subnet-abcdef01234567890"],
        )
        self.assertEqual(len(result["network_interfaces_observed"]), 2)
        self.assertIs(result["dispatch_authorized"], False)

    def test_invalid_or_public_identity_values_fail_closed(self):
        metadata = valid_metadata()
        metadata[BASE + "instance-id"] = "i-not-hex"
        metadata[BASE + "instance-type"] = "bad instance type"
        metadata[BASE + "local-ipv4"] = "8.8.8.8"
        metadata[BASE + "placement/availability-zone"] = "bad/zone"
        prefix = BASE + "network/interfaces/macs/" + MAC + "/"
        metadata[prefix + "vpc-id"] = "vpc-not-hex"
        metadata[prefix + "subnet-id"] = "subnet-not-hex"
        result = collect_identity(urlopen_fn=FakeIMDS(metadata))
        self.assertIsNone(result["instance_id_observed"])
        self.assertIsNone(result["instance_type_observed"])
        self.assertIsNone(result["private_ipv4_observed"])
        self.assertIsNone(result["availability_zone_observed"])
        self.assertEqual(result["vpc_ids_observed"], [])
        self.assertEqual(result["subnet_ids_observed"], [])
        self.assertGreaterEqual(len(result["errors"]), 6)
        self.assertEqual(result["admission_decision"], "not_authorized")
        self.assertIs(result["dispatch_authorized"], False)

    def test_token_failure_returns_unattested_blocked_observation(self):
        def fail_token(request, timeout):
            raise URLError("IMDSv2 disabled")

        result = collect_identity(urlopen_fn=fail_token)
        self.assertIn("imds_v2_token_unavailable", result["errors"])
        self.assertIsNone(result["instance_id_observed"])
        self.assertEqual(result["trust"], "unattested_local_observation")
        self.assertEqual(result["admission_decision"], "not_authorized")
        self.assertIs(result["dispatch_authorized"], False)

    def test_redirected_metadata_response_is_rejected(self):
        def redirected_token(request, timeout):
            return RedirectResponse("must-not-be-used")

        result = collect_identity(urlopen_fn=redirected_token)
        self.assertIn("imds_v2_token_unavailable", result["errors"])
        self.assertIsNone(result["instance_id_observed"])
        self.assertEqual(result["admission_decision"], "not_authorized")
        self.assertIs(result["dispatch_authorized"], False)

    def test_timeout_is_bounded_and_validated(self):
        for timeout in (0, -1, 3.01, float("inf"), True):
            with self.subTest(timeout=timeout):
                with self.assertRaises(ValueError):
                    collect_identity(urlopen_fn=FakeIMDS(valid_metadata()),
                                     timeout_seconds=timeout)


if __name__ == "__main__":
    unittest.main()
