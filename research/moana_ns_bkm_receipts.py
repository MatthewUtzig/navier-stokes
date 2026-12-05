"""Pure Moana domain adapter for verified NS physical-time interval receipts."""
import hashlib
import json
import re
from fractions import Fraction

_SHA = re.compile(r"[0-9a-f]{64}", re.ASCII)
_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", re.ASCII)
_RATIONAL = re.compile(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?", re.ASCII)
_SCOPE_KEYS = {
    "schema_version", "equation", "domain", "domain_sha256",
    "initial_data_sha256", "trajectory_sha256", "clock_sha256",
    "time_coordinate", "viscosity", "origin", "terminal",
}
_RECEIPT_KEYS = {
    "schema_version", "scope_sha256", "receipt_id", "kind", "start", "end",
    "mass", "task_manifest_sha256", "result_manifest_sha256",
    "certificate_sha256", "verifier_sha256",
}


def sha(value):
    if not isinstance(value, str) or not _SHA.fullmatch(value):
        raise ValueError("invalid SHA-256 identifier")
    return value


def rational(value):
    if type(value) is int:
        if value.bit_length() > 800:
            raise ValueError("oversized rational")
        value = str(value)
    if type(value) is not str or len(value) > 512 or not _RATIONAL.fullmatch(value):
        raise ValueError("expected bounded exact rational")
    return Fraction(value)


def digest(record):
    encoded = json.dumps(record, sort_keys=True, separators=(",", ":"),
                         ensure_ascii=True).encode("ascii")
    return hashlib.sha256(encoded).hexdigest()


def scope_record(scope):
    if type(scope) is not dict or set(scope) != _SCOPE_KEYS:
        raise ValueError("invalid scope fields")
    if (scope["schema_version"] != "moana-ns-bkm-scope-v1" or
            scope["equation"] != "ns3d-classical-unforced" or
            scope["domain"] not in ("R3", "T3") or
            scope["time_coordinate"] != "physical"):
        raise ValueError("invalid equation, domain or clock convention")
    result = dict(scope)
    for key in ("domain_sha256", "initial_data_sha256", "trajectory_sha256",
                "clock_sha256"):
        result[key] = sha(scope[key])
    nu, origin, terminal = (rational(scope[k]) for k in
                            ("viscosity", "origin", "terminal"))
    if not (nu > 0 and 0 <= origin < terminal):
        raise ValueError("invalid physical trajectory parameters")
    for key, value in zip(("viscosity", "origin", "terminal"), (nu, origin, terminal)):
        result[key] = str(value)
    return result


def scope_digest(scope):
    return digest(scope_record(scope))


def receipt_record(receipt):
    if type(receipt) is not dict or set(receipt) != _RECEIPT_KEYS:
        raise ValueError("invalid receipt fields")
    if (receipt["schema_version"] != "moana-ns-bkm-receipt-v1" or
            receipt["kind"] not in ("lower", "upper") or
            not isinstance(receipt["receipt_id"], str) or
            not _ID.fullmatch(receipt["receipt_id"])):
        raise ValueError("invalid receipt schema, kind or ID")
    result = dict(receipt)
    for key in ("scope_sha256", "task_manifest_sha256", "result_manifest_sha256",
                "certificate_sha256", "verifier_sha256"):
        result[key] = sha(receipt[key])
    a, b, mass = (rational(receipt[k]) for k in ("start", "end", "mass"))
    if not (0 <= a < b and mass >= 0):
        raise ValueError("invalid physical interval or mass")
    for key, value in zip(("start", "end", "mass"), (a, b, mass)):
        result[key] = str(value)
    return result


def receipt_digest(receipt):
    return digest(receipt_record(receipt))


def bind_receipts(scope, receipts, verified_receipt_digests, max_receipts=256):
    """Return a deterministic batch. Verification authority is external."""
    canonical = scope_record(scope)
    scope_sha = digest(canonical)
    if type(max_receipts) is not int or max_receipts < 1:
        raise ValueError("invalid receipt limit")
    if type(receipts) is not list or len(receipts) > max_receipts:
        raise ValueError("invalid receipt array or count limit")
    if type(verified_receipt_digests) not in (list, tuple, set, frozenset):
        raise ValueError("missing externally verified digest collection")
    approved = {sha(value) for value in verified_receipt_digests}
    origin, terminal = (Fraction(canonical[k]) for k in ("origin", "terminal"))
    bound = {}
    ids = set()
    for raw in receipts:
        rec = receipt_record(raw)
        receipt_sha = digest(rec)
        if rec["scope_sha256"] != scope_sha:
            raise ValueError("mixed physical trajectory scopes")
        if receipt_sha not in approved:
            raise ValueError("receipt not externally verified")
        if receipt_sha in bound or rec["receipt_id"] in ids:
            raise ValueError("duplicate receipt digest or ID")
        if not (origin <= Fraction(rec["start"]) < Fraction(rec["end"]) < terminal):
            raise ValueError("receipt outside physical scope")
        bound[receipt_sha] = rec
        ids.add(rec["receipt_id"])
    ordered = sorted(bound)
    intervals = {"lower": [], "upper": []}
    for receipt_sha in ordered:
        rec = bound[receipt_sha]
        intervals[rec["kind"]].append({key: rec[key] for key in ("start", "end", "mass")})
    identity = {"schema_version": "moana-ns-bkm-batch-v1",
                "scope_sha256": scope_sha, "receipt_sha256s": ordered}
    return {**identity, "batch_sha256": digest(identity), "intervals": intervals}
