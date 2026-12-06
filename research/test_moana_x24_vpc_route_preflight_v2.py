import unittest

from moana_x24_readonly_mount_cgroup_preflight_v2 import (
    compare_subnet, compare_vpc_ids, parse_route_output,
)


class NetworkPreflightTests(unittest.TestCase):
    def test_cross_vpc_relation(self):
        self.assertEqual(compare_vpc_ids("vpc-a", "vpc-b"), "cross_vpc")
        self.assertEqual(compare_vpc_ids("vpc-a", "vpc-a"), "same_vpc")
        self.assertEqual(compare_vpc_ids("vpc-a", None), "unknown")

    def test_subnet_membership_is_independent_of_route_status(self):
        self.assertEqual(compare_subnet("10.74.16.125", "10.74.16.0/24"), "same_subnet")
        self.assertEqual(compare_subnet("10.75.48.125", "10.74.16.0/24"), "different_subnet")
        self.assertEqual(compare_subnet("10.74.16.125", None), "unknown")
        self.assertEqual(compare_subnet("not-an-ip", "10.74.16.0/24"), "unknown")
        # An unreachable route remains unreachable even if the address is in
        # the configured subnet; membership is not a successful route lookup.
        route = parse_route_output("unreachable 10.74.16.125")
        self.assertEqual(route["route_class"], "unreachable")

    def test_gateway_route_is_not_misclassified_as_on_link(self):
        route = parse_route_output(
            "10.75.48.125 via 10.74.16.1 dev ens69 src 10.74.16.24 uid 1000"
        )
        self.assertEqual(route["route_class"], "via_gateway")
        self.assertEqual(route["next_hop"], "10.74.16.1")
        self.assertEqual(route["device"], "ens69")
        self.assertEqual(route["source_ip"], "10.74.16.24")

    def test_direct_subnet_route(self):
        route = parse_route_output("10.74.16.152 dev ens69 src 10.74.16.24 uid 1000")
        self.assertEqual(route["route_class"], "on_link")
        self.assertNotIn("next_hop", route)

    def test_local_and_unavailable_routes(self):
        self.assertEqual(
            parse_route_output("local 10.75.48.125 dev lo src 10.75.48.125")["route_class"],
            "local_host",
        )
        self.assertEqual(parse_route_output(None)["route_class"], "unknown")
        self.assertEqual(
            parse_route_output("unreachable 10.0.0.1")["route_class"], "unreachable"
        )


if __name__ == "__main__":
    unittest.main()
