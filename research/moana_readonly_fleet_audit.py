#!/usr/bin/env python3
"""Read-only AWS/VPC audit for Moana candidate workers.

Reads a local candidate inventory, queries AWS EC2 metadata, probes private
TCP/22 reachability from the X48 hub, and writes a sanitized summary to RAM.
It never changes AWS resources, opens ports, starts workers, or enables dispatch.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import pathlib
import shutil
import socket
import subprocess
from typing import Any


def aws_json(args: list[str], timeout: int = 30) -> tuple[Any | None, str | None]:
    if shutil.which("aws") is None:
        return None, "aws_cli_missing"
    command = ["aws", *args, "--output", "json"]
    try:
        run = subprocess.run(command, capture_output=True, text=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        return None, "aws_cli_timeout"
    if run.returncode:
        return None, (run.stderr.strip() or f"aws_exit_{run.returncode}")[:500]
    try:
        return json.loads(run.stdout), None
    except json.JSONDecodeError:
        return None, "aws_invalid_json"


def configured_region() -> str | None:
    """Return the region used by the AWS CLI query, or None if unknown."""
    # AWS_DEFAULT_REGION is the AWS CLI override; AWS_REGION is a fallback
    # used by some SDK/container environments.
    for key in ("AWS_DEFAULT_REGION", "AWS_REGION"):
        value = os.environ.get(key)
        if value and value.strip():
            return value.strip()
    if shutil.which("aws") is None:
        return None
    command = ["aws", "configure", "get", "region"]
    profile = os.environ.get("AWS_PROFILE")
    if profile and profile.strip():
        command.extend(["--profile", profile.strip()])
    try:
        run = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
    except (subprocess.TimeoutExpired, OSError):
        return None
    value = run.stdout.strip()
    return value if run.returncode == 0 and value else None


def summarize_host_identity(
    label: str,
    item: dict[str, Any],
    row: dict[str, Any],
    query_region: str | None,
) -> dict[str, Any]:
    placement = row.get("Placement", {}) if isinstance(row, dict) else {}
    if not isinstance(placement, dict):
        placement = {}
    state = row.get("State", {}) if isinstance(row, dict) else {}
    if not isinstance(state, dict):
        state = {}
    return {
        "label": label,
        "inventory_instance_type": item.get("instance_type"),
        "actual_instance_type": row.get("InstanceType") if row else None,
        "state": state.get("Name") if row else "not_verified",
        "region": row.get("Region") or item.get("region") or query_region,
        "availability_zone": placement.get("AvailabilityZone") or item.get("availability_zone"),
        "availability_zone_id": placement.get("AvailabilityZoneId") or item.get("availability_zone_id"),
        "vpc_id_present": bool(row.get("VpcId") or item.get("vpc_id")),
        "private_tcp22_from_hub": "hub" if label == "X48" else probe_tcp(
            row.get("PrivateIpAddress") or item.get("private_ip")
        ),
    }


def probe_tcp(host: str | None, port: int = 22, timeout: float = 2.0) -> str:
    if not host:
        return "no_private_ip"
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return "reachable"
    except TimeoutError:
        return "timeout"
    except OSError as exc:
        return f"unreachable:{exc.__class__.__name__}"


def flatten_instances(payload: dict[str, Any] | None) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    if not payload:
        return rows
    for reservation in payload.get("Reservations", []):
        rows.extend(reservation.get("Instances", []))
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--inventory", required=True)
    parser.add_argument("--output", default="/dev/shm/MOANA_NS_RESEARCH_20261205_HOUR_01/FLEET_NETWORK_AUDIT.json")
    args = parser.parse_args()

    inventory = json.loads(pathlib.Path(args.inventory).read_text())
    hub = inventory.get("hub", {})
    candidates = inventory.get("candidates", [])
    entries = [("X48", hub)] + [
        (str(c.get("label") or c.get("name") or f"x24-{i+1}"), c)
        for i, c in enumerate(candidates)
    ]
    ids = [
        str(item.get("instance_id") or item.get("InstanceId") or item.get("instanceId") or item.get("id"))
        for _, item in entries
        if item.get("instance_id") or item.get("InstanceId") or item.get("instanceId") or item.get("id")
    ]
    vpcs = sorted({str(item.get("vpc_id")) for _, item in entries if item.get("vpc_id")})
    sg_set: set[str] = set()
    for _, item in entries:
        for key in ("security_groups", "security_group_ids", "SecurityGroups"):
            values = item.get(key, [])
            if isinstance(values, (str, dict)):
                values = [values]
            for sg in values:
                if isinstance(sg, dict):
                    value = sg.get("GroupId") or sg.get("group_id") or sg.get("id")
                else:
                    value = sg
                if value:
                    sg_set.add(str(value))
    sg_ids = sorted(sg_set)

    query_region = configured_region()
    identity, identity_error = aws_json(["sts", "get-caller-identity"])
    instances, instances_error = aws_json(
        ["ec2", "describe-instances", "--instance-ids", *ids]
    ) if ids else (None, "inventory_has_no_instance_ids")
    peerings, peering_error = aws_json(
        ["ec2", "describe-vpc-peering-connections", "--filters", "Name=status-code,Values=active"]
    )
    tgw, tgw_error = aws_json(
        ["ec2", "describe-transit-gateway-attachments", "--filters", "Name=state,Values=available"]
    )
    routes_by_vpc: dict[str, Any] = {}
    endpoints_by_vpc: dict[str, Any] = {}
    for vpc in vpcs:
        routes_by_vpc[vpc], _ = aws_json(
            ["ec2", "describe-route-tables", "--filters", f"Name=vpc-id,Values={vpc}"]
        )
        endpoints_by_vpc[vpc], _ = aws_json(
            ["ec2", "describe-vpc-endpoints", "--filters", f"Name=vpc-id,Values={vpc}"]
        )
    security_groups, sg_error = aws_json(
        ["ec2", "describe-security-groups", "--group-ids", *sg_ids]
    ) if sg_ids else (None, "inventory_has_no_security_group_ids")

    actual = {
        str(row.get("InstanceId")): row
        for row in flatten_instances(instances)
        if row.get("InstanceId")
    }
    peering_rows = (peerings or {}).get("VpcPeeringConnections", [])
    tgw_rows = (tgw or {}).get("TransitGatewayAttachments", [])

    host_summaries = []
    for label, item in entries:
        instance_id = str(item.get("instance_id") or item.get("InstanceId") or item.get("instanceId") or item.get("id") or "")
        row = actual.get(instance_id, {})
        host_summaries.append(summarize_host_identity(label, item, row, query_region))

    vpc_summaries = []
    for vpc in vpcs:
        route_payload = routes_by_vpc.get(vpc) or {}
        endpoint_payload = endpoints_by_vpc.get(vpc) or {}
        route_types = set()
        for table in route_payload.get("RouteTables", []):
            for route in table.get("Routes", []):
                if route.get("VpcPeeringConnectionId"):
                    route_types.add("vpc_peering")
                if route.get("TransitGatewayId"):
                    route_types.add("transit_gateway")
                if route.get("NatGatewayId"):
                    route_types.add("nat_gateway")
                if route.get("GatewayId") == "local":
                    route_types.add("local")
        s3_gateway_endpoints = [
            ep for ep in endpoint_payload.get("VpcEndpoints", [])
            if ep.get("ServiceName", "").endswith(".s3")
            and ep.get("VpcEndpointType") == "Gateway"
            and ep.get("State") == "available"
        ]
        vpc_summaries.append({
            "route_table_query_succeeded": bool(route_payload),
            "route_types_observed": sorted(route_types),
            "available_s3_gateway_endpoint_count": len(s3_gateway_endpoints),
        })

    report = {
        "observed_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "mode": "read_only",
        "aws_identity_verified": identity is not None,
        "aws_identity_error": identity_error,
        "instances_query_error": instances_error,
        "peering_query_error": peering_error,
        "transit_gateway_query_error": tgw_error,
        "security_group_query_error": sg_error,
        "active_peering_count": len(peering_rows),
        "available_transit_gateway_attachment_count": len(tgw_rows),
        "hosts": host_summaries,
        "vpcs": vpc_summaries,
        "billing_path_verified": False,
        "bulk_artifact_sync_allowed": False,
        "dispatch_enabled": False,
        "decision": "inventory_and_connectivity_audit_only",
        "note": "AWS route metadata and TCP probes do not establish billing treatment. Dispatch stays disabled until authenticated worker registration, private application handshake, and transfer-cost verification.",
    }
    output = pathlib.Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({
        "output": str(output),
        "aws_identity_verified": report["aws_identity_verified"],
        "host_count": len(host_summaries),
        "vpc_group_count": len(vpc_summaries),
        "dispatch_enabled": False,
        "billing_path_verified": False,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
