"""Fail-closed EC2 instance identity collection through IMDSv2.

Only the link-local EC2 metadata service is queried. Proxy environment variables
are deliberately ignored. The result is observation, not authorization: callers
must still compare every field with a separately pinned roster.
"""
from __future__ import annotations

import json
import math
import re
import sys
from dataclasses import asdict
from typing import Callable, Mapping
from urllib.error import HTTPError, URLError
from urllib.request import ProxyHandler, Request, build_opener

from .fleet_identity_guard import InstanceIdentity

IMDS_BASE_URL = "http://169.254.169.254"
TOKEN_PATH = "/latest/api/token"
IDENTITY_DOCUMENT_PATH = "/latest/dynamic/instance-identity/document"
MACS_PATH = "/latest/meta-data/network/interfaces/macs/"
LOCAL_IPV4_PATH = "/latest/meta-data/local-ipv4"
DEFAULT_TIMEOUT_SECONDS = 1.0
MAC_PATTERN = re.compile(r"^[0-9a-fA-F]{2}(?::[0-9a-fA-F]{2}){5}$")

Requester = Callable[[str, str, Mapping[str, str], float], str]


class ImdsNotFound(RuntimeError):
    def __init__(self, method: str, path: str):
        self.method = method
        self.path = path
        super().__init__(f"IMDS {method} {path} returned HTTP 404")


def _http_request(
    method: str,
    path: str,
    headers: Mapping[str, str],
    timeout: float,
) -> str:
    if not path.startswith("/") or path.startswith("//"):
        raise ValueError("IMDS path must be absolute and local")
    request = Request(
        IMDS_BASE_URL + path,
        headers=dict(headers),
        method=method,
    )
    # Disable proxies so link-local metadata can never be sent to an HTTP proxy.
    opener = build_opener(ProxyHandler({}))
    try:
        with opener.open(request, timeout=timeout) as response:
            return response.read().decode("utf-8")
    except HTTPError as exc:
        if exc.code == 404:
            raise ImdsNotFound(method, path) from exc
        raise RuntimeError(f"IMDS {method} {path} returned HTTP {exc.code}") from exc
    except URLError as exc:
        raise RuntimeError(f"IMDS {method} {path} failed: {exc.reason}") from exc


def fetch_instance_identity(
    *,
    timeout: float = DEFAULT_TIMEOUT_SECONDS,
    requester: Requester = _http_request,
) -> InstanceIdentity:
    """Fetch instance + primary-ENI identity using a short-lived IMDSv2 token."""
    if not math.isfinite(timeout) or not 0.1 <= timeout <= 5.0:
        raise ValueError("IMDS timeout must be between 0.1 and 5.0 seconds")

    token = requester(
        "PUT",
        TOKEN_PATH,
        {"X-aws-ec2-metadata-token-ttl-seconds": "60"},
        timeout,
    ).strip()
    if not token:
        raise RuntimeError("IMDSv2 returned an empty session token")
    headers = {"X-aws-ec2-metadata-token": token}

    try:
        identity_document = json.loads(
            requester("GET", IDENTITY_DOCUMENT_PATH, headers, timeout)
        )
    except json.JSONDecodeError as exc:
        raise RuntimeError("IMDS identity document is not valid JSON") from exc
    if not isinstance(identity_document, dict):
        raise RuntimeError("IMDS identity document must be a JSON object")

    mac_text = requester("GET", MACS_PATH, headers, timeout)
    macs = [line.strip().rstrip("/") for line in mac_text.splitlines() if line.strip()]
    if not macs:
        raise RuntimeError("IMDS returned no network interfaces")

    primary_macs: list[str] = []
    for mac in macs:
        if not MAC_PATTERN.fullmatch(mac):
            raise RuntimeError("IMDS returned a malformed network-interface MAC")
        device_number = requester(
            "GET", f"{MACS_PATH}{mac}/device-number", headers, timeout
        ).strip()
        if device_number == "0":
            primary_macs.append(mac)
    if len(primary_macs) != 1:
        raise RuntimeError("IMDS must identify exactly one primary network interface")

    primary = primary_macs[0]
    network = {
        "vpc-id": requester(
            "GET", f"{MACS_PATH}{primary}/vpc-id", headers, timeout
        ).strip(),
        "subnet-id": requester(
            "GET", f"{MACS_PATH}{primary}/subnet-id", headers, timeout
        ).strip(),
    }
    local_ipv4s_path = f"{MACS_PATH}{primary}/local-ipv4s"
    try:
        local_ips = {
            item.strip()
            for item in requester("GET", local_ipv4s_path, headers, timeout).splitlines()
            if item.strip()
        }
    except ImdsNotFound as exc:
        if exc.path != local_ipv4s_path:
            raise
        # Some metadata configurations expose only the global primary-IPv4 key.
        try:
            global_ip = requester("GET", LOCAL_IPV4_PATH, headers, timeout).strip()
        except ImdsNotFound as global_exc:
            if global_exc.path != LOCAL_IPV4_PATH:
                raise
            # The IMDS identity document is itself the authoritative source
            # for the instance primary private IP when optional address-list
            # metadata is disabled.
            local_ips = None
        else:
            local_ips = {global_ip}
    document_private_ip = identity_document.get("privateIp")
    if not document_private_ip:
        raise RuntimeError("IMDS identity document has no private IP")
    if local_ips is not None and document_private_ip not in local_ips:
        raise RuntimeError(
            "identity-document private IP does not match the primary ENI metadata"
        )

    identity = InstanceIdentity.from_imds(identity_document, network)
    missing = identity.missing_fields()
    if missing:
        raise RuntimeError("IMDS identity is incomplete: " + ", ".join(missing))
    return identity


def main() -> int:
    try:
        identity = fetch_instance_identity()
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"IMDSv2 identity probe failed closed: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(asdict(identity), sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
