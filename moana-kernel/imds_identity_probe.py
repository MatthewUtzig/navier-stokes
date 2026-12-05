#!/usr/bin/env python3
"""Opt-in, untrusted EC2 identity observation using IMDSv2 only.

This module reads a fixed allowlist of non-secret instance metadata. It never
fetches IAM role credentials, user-data, public keys, or identity credentials.
It does not authenticate a worker, verify a VPC route, issue a lease, or enable
dispatch. Importing this module performs no network access.
"""
from __future__ import annotations

import argparse
import datetime as dt
import ipaddress
import json
import math
import platform
import re
import sys
from typing import Any, Callable
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener


class _NoRedirectHandler(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _build_default_imds_opener():
    # IMDSv2 tokens are bearer credentials: never route link-local metadata
    # requests through HTTP_PROXY/HTTPS_PROXY or any other environment proxy.
    return build_opener(ProxyHandler({}), _NoRedirectHandler())


_DEFAULT_IMDS_OPENER = _build_default_imds_opener()


def _open_no_redirect(request: Request, timeout: float):
    return _DEFAULT_IMDS_OPENER.open(request, timeout=timeout)

_IMDS_ROOT = "http://169.254.169.254/latest"
_TOKEN_URL = _IMDS_ROOT + "/api/token"
_TOKEN_TTL_SECONDS = "60"
_MAX_TIMEOUT_SECONDS = 3.0

_INSTANCE_ID_RE = re.compile(r"^i-[0-9a-f]{8,17}$")
_INSTANCE_TYPE_RE = re.compile(r"^[a-z0-9][a-z0-9.-]{1,63}$")
_VPC_ID_RE = re.compile(r"^vpc-[0-9a-f]{8,17}$")
_SUBNET_ID_RE = re.compile(r"^subnet-[0-9a-f]{8,17}$")
_MAC_RE = re.compile(r"^(?:[0-9a-f]{2}:){5}[0-9a-f]{2}$")
_AZ_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,63}$")
_RFC1918 = (
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
)


def _fetch(
    opener: Callable[..., Any],
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    timeout_seconds: float,
) -> str:
    request = Request(url, method=method, headers=headers or {})
    response = opener(request, timeout=timeout_seconds)
    try:
        geturl = getattr(response, "geturl", None)
        if callable(geturl) and geturl() != url:
            raise ValueError("unexpected redirect from metadata endpoint")
        raw = response.read()
    finally:
        close = getattr(response, "close", None)
        if callable(close):
            close()
    return raw.decode("utf-8").strip()


def _private_ipv4(value: str) -> bool:
    try:
        address = ipaddress.ip_address(value)
    except ValueError:
        return False
    return address.version == 4 and any(address in network for network in _RFC1918)


def _valid(value: str | None, pattern: re.Pattern[str]) -> str | None:
    return value if value and pattern.fullmatch(value) else None


def collect_identity(
    *,
    urlopen_fn: Callable[..., Any] | None = None,
    timeout_seconds: float = 1.0,
    observed_at_utc: str | None = None,
) -> dict[str, Any]:
    """Return a sanitized, explicitly unattested IMDSv2 observation."""
    if (
        isinstance(timeout_seconds, bool)
        or not isinstance(timeout_seconds, (int, float))
        or not math.isfinite(timeout_seconds)
        or not 0 < timeout_seconds <= _MAX_TIMEOUT_SECONDS
    ):
        raise ValueError("timeout_seconds must be finite and in (0, 3]")
    opener = urlopen_fn or _open_no_redirect
    errors: list[str] = []
    if observed_at_utc is None:
        observed_at_utc = dt.datetime.now(dt.timezone.utc).isoformat()

    result: dict[str, Any] = {
        "schema": "moana.raw-ec2-identity-observation.v1",
        "trust": "unattested_local_observation",
        "source": "aws_imdsv2",
        "observed_at_utc": observed_at_utc,
        "instance_id_observed": None,
        "instance_type_observed": None,
        "host_architecture_observed": platform.machine().lower() or None,
        "private_ipv4_observed": None,
        "availability_zone_observed": None,
        "network_interfaces_observed": [],
        "vpc_ids_observed": [],
        "subnet_ids_observed": [],
        "errors": errors,
        "admission_decision": "not_authorized",
        "dispatch_authorized": False,
        "attestation_note": (
            "IMDS values and host architecture are local observations only. "
            "They do not establish canonical enrollment, signed heartbeat, private routing, "
            "no-public-egress, scheduler lease, ABI compatibility, or trust."
        ),
    }

    try:
        token = _fetch(
            opener,
            _TOKEN_URL,
            method="PUT",
            headers={"X-aws-ec2-metadata-token-ttl-seconds": _TOKEN_TTL_SECONDS},
            timeout_seconds=float(timeout_seconds),
        )
        if not token:
            raise ValueError("empty IMDSv2 token")
    except (OSError, HTTPError, URLError, TimeoutError, UnicodeError, ValueError):
        errors.append("imds_v2_token_unavailable")
        return result

    token_headers = {"X-aws-ec2-metadata-token": token}

    def metadata(path: str, error_key: str) -> str | None:
        # All callers below use hard-coded paths from the non-secret allowlist.
        try:
            value = _fetch(
                opener,
                _IMDS_ROOT + "/meta-data/" + path,
                headers=token_headers,
                timeout_seconds=float(timeout_seconds),
            )
            if not value:
                raise ValueError("empty metadata value")
            return value
        except (OSError, HTTPError, URLError, TimeoutError, UnicodeError, ValueError):
            errors.append("metadata_unavailable:" + error_key)
            return None

    raw_instance_id = metadata("instance-id", "instance_id")
    raw_instance_type = metadata("instance-type", "instance_type")
    raw_private_ip = metadata("local-ipv4", "private_ipv4")
    raw_az = metadata("placement/availability-zone", "availability_zone")

    result["instance_id_observed"] = _valid(raw_instance_id, _INSTANCE_ID_RE)
    result["instance_type_observed"] = _valid(raw_instance_type, _INSTANCE_TYPE_RE)
    result["availability_zone_observed"] = _valid(raw_az, _AZ_RE)

    if raw_instance_id and result["instance_id_observed"] is None:
        errors.append("invalid_metadata:instance_id")
    if raw_instance_type and result["instance_type_observed"] is None:
        errors.append("invalid_metadata:instance_type")
    if raw_az and result["availability_zone_observed"] is None:
        errors.append("invalid_metadata:availability_zone")
    if raw_private_ip:
        if _private_ipv4(raw_private_ip):
            result["private_ipv4_observed"] = raw_private_ip
        else:
            errors.append("invalid_metadata:private_ipv4")

    raw_macs = metadata("network/interfaces/macs/", "network_interfaces")
    vpc_ids: set[str] = set()
    subnet_ids: set[str] = set()
    interfaces: list[dict[str, str | None]] = []
    if raw_macs:
        for raw_mac in raw_macs.splitlines():
            mac = raw_mac.strip().strip("/").lower()
            if not _MAC_RE.fullmatch(mac):
                errors.append("invalid_metadata:network_interface_mac")
                continue
            prefix = "network/interfaces/macs/" + mac + "/"
            raw_vpc = metadata(prefix + "vpc-id", "vpc_id")
            raw_subnet = metadata(prefix + "subnet-id", "subnet_id")
            vpc_id = _valid(raw_vpc, _VPC_ID_RE)
            subnet_id = _valid(raw_subnet, _SUBNET_ID_RE)
            if raw_vpc and vpc_id is None:
                errors.append("invalid_metadata:vpc_id")
            if raw_subnet and subnet_id is None:
                errors.append("invalid_metadata:subnet_id")
            if vpc_id:
                vpc_ids.add(vpc_id)
            if subnet_id:
                subnet_ids.add(subnet_id)
            if vpc_id or subnet_id:
                interfaces.append({
                    "vpc_id_observed": vpc_id,
                    "subnet_id_observed": subnet_id,
                })

    result["network_interfaces_observed"] = interfaces
    result["vpc_ids_observed"] = sorted(vpc_ids)
    result["subnet_ids_observed"] = sorted(subnet_ids)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--timeout-seconds",
        type=float,
        default=1.0,
        help="per-request timeout, capped at 3 seconds (default: 1)",
    )
    args = parser.parse_args()
    try:
        result = collect_identity(timeout_seconds=args.timeout_seconds)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["instance_id_observed"] else 2


if __name__ == "__main__":
    sys.exit(main())
