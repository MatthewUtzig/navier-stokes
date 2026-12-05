import os
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from moana_readonly_fleet_audit import (
    configured_region,
    summarize_host_identity,
)


class MoanaReadOnlyFleetAuditTests(unittest.TestCase):
    def test_summary_preserves_region_and_aws_availability_zone_id(self):
        row = {
            "InstanceType": "i8g.48xlarge",
            "State": {"Name": "running"},
            "Region": None,
            "Placement": {
                "AvailabilityZone": "us-east-2b",
                "AvailabilityZoneId": "use2-az2",
            },
            "VpcId": "vpc-private",
        }
        summary = summarize_host_identity("X48", {}, row, "us-east-2")
        self.assertEqual(summary["region"], "us-east-2")
        self.assertEqual(summary["availability_zone"], "us-east-2b")
        self.assertEqual(summary["availability_zone_id"], "use2-az2")
        self.assertEqual(summary["actual_instance_type"], "i8g.48xlarge")
        self.assertEqual(summary["private_tcp22_from_hub"], "hub")

    def test_missing_az_id_remains_missing_instead_of_being_inferred(self):
        row = {
            "State": {"Name": "running"},
            "Placement": {"AvailabilityZone": "us-east-2b"},
            "VpcId": "vpc-private",
        }
        summary = summarize_host_identity("x24-01", {}, row, None)
        self.assertEqual(summary["availability_zone"], "us-east-2b")
        self.assertIsNone(summary["availability_zone_id"])
        self.assertIsNone(summary["region"])
        self.assertEqual(summary["private_tcp22_from_hub"], "no_private_ip")

    def test_configured_region_prefers_the_aws_cli_environment_setting(self):
        env = {
            "AWS_DEFAULT_REGION": "us-east-1",
            "AWS_REGION": "us-east-2",
            "AWS_PROFILE": "research",
        }
        with patch.dict(os.environ, env, clear=True):
            self.assertEqual(configured_region(), "us-east-1")

    def test_configured_region_uses_the_selected_profile(self):
        result = SimpleNamespace(returncode=0, stdout="us-east-2\n")
        with (
            patch.dict(os.environ, {"AWS_PROFILE": "research"}, clear=True),
            patch("moana_readonly_fleet_audit.shutil.which", return_value="/usr/bin/aws"),
            patch("moana_readonly_fleet_audit.subprocess.run", return_value=result) as run,
        ):
            self.assertEqual(configured_region(), "us-east-2")
        run.assert_called_once_with(
            ["aws", "configure", "get", "region", "--profile", "research"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )


if __name__ == "__main__":
    unittest.main()
