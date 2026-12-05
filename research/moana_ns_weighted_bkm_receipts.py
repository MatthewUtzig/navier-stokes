"""Pure Moana adapter: bind weighted BKM receipts to one physical trajectory.

The supplied approved digests MUST come from an independent trusted verifier.
This adapter does not verify PDE origin, signatures, admission or envelopes.
"""
import re
from bisect import bisect_right
from fractions import Fraction

from moana_ns_bkm_receipts import digest, rational, scope_record, sha
from weighted_bkm_certificate import verify

_SCHEMA = "moana-ns-weighted-bkm-receipt-v1"
_BATCH = "moana-ns-weighted-bkm-batch-v1"
_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", re.ASCII)
_MAX_CELLS = 64
_MAX_ROWS = 64
_HASHES = ("scope_sha256", "task_manifest_sha256", "result_manifest_sha256",
           "certificate_sha256", "verifier_sha256", "mass_proof_sha256")
_KEYS = set(_HASHES) | {"schema_version", "receipt_id", "kind", "endpoints",
                        "weights", "mass", "cell_proof_sha256s"}


def _bounded_q(value):
    result = rational(value)
    if len(str(result)) > 128:
        raise ValueError("rational exceeds weighted checker limit")
    return result


def weighted_receipt_record(raw):
    if type(raw) is not dict or set(raw) != _KEYS:
        raise ValueError("invalid weighted receipt fields")
    if (raw["schema_version"] != _SCHEMA or raw["kind"] not in ("lower", "upper")
            or type(raw["receipt_id"]) is not str
            or not _ID.fullmatch(raw["receipt_id"])):
        raise ValueError("invalid weighted receipt schema, kind or ID")
    rec = dict(raw)
    for key in _HASHES:
        rec[key] = sha(raw[key])
    if type(raw["endpoints"]) is not list or not 2 <= len(raw["endpoints"]) <= 65:
        raise ValueError("invalid receipt partition")
    t = tuple(_bounded_q(v) for v in raw["endpoints"])
    n = len(t) - 1
    if t[0] < 0 or any(a >= b for a, b in zip(t, t[1:])):
        raise ValueError("non-increasing or negative endpoints")
    for key in ("weights", "cell_proof_sha256s"):
        if type(raw[key]) is not list or len(raw[key]) != n:
            raise ValueError("one weight and proof hash required per cell")
    weights = tuple(_bounded_q(v) for v in raw["weights"])
    mass = _bounded_q(raw["mass"])
    if mass < 0 or any(v < 0 for v in weights):
        raise ValueError("negative weight or mass")
    rec["endpoints"] = [str(v) for v in t]
    rec["weights"] = [str(v) for v in weights]
    rec["mass"] = str(mass)
    rec["cell_proof_sha256s"] = [sha(v) for v in raw["cell_proof_sha256s"]]
    return rec


def weighted_receipt_digest(raw):
    return digest(weighted_receipt_record(raw))


def bind_weighted_receipts(scope, receipts, approved_digests):
    """Canonical common refinement, without extrapolation outside a receipt."""
    canon = scope_record(scope)
    scope_sha = digest(canon)
    origin, terminal = (Fraction(canon[k]) for k in ("origin", "terminal"))
    if type(receipts) is not list or not 1 <= len(receipts) <= _MAX_ROWS:
        raise ValueError("invalid weighted receipt count")
    if type(approved_digests) not in (list, tuple, set, frozenset) or len(approved_digests) > 4096:
        raise ValueError("invalid externally approved digest collection")
    approved = {sha(v) for v in approved_digests}
    bound, ids, points = {}, set(), set()
    for raw in receipts:
        rec = weighted_receipt_record(raw)
        key = digest(rec)
        t = tuple(Fraction(v) for v in rec["endpoints"])
        if rec["scope_sha256"] != scope_sha or key not in approved:
            raise ValueError("receipt has wrong scope or lacks external verification")
        if key in bound or rec["receipt_id"] in ids:
            raise ValueError("duplicate receipt digest or ID")
        if not origin <= t[0] < t[-1] < terminal:
            raise ValueError("receipt outside physical trajectory scope")
        ids.add(rec["receipt_id"])
        bound[key] = (rec, t)
        points.update(t)
        if len(points) > _MAX_CELLS + 1:
            raise ValueError("common partition exceeds checker capacity")
    grid = sorted(points)
    rows = {"lower": [], "upper": []}
    keys = {"lower": [], "upper": []}
    for key in sorted(bound):
        rec, t = bound[key]
        weights = []
        for a, b in zip(grid, grid[1:]):
            i = bisect_right(t, a) - 1
            if 0 <= i < len(t)-1:
                if b > t[i+1]:
                    raise ValueError("invalid refinement")
                weights.append(rec["weights"][i])
            else:
                weights.append("0")
        kind = rec["kind"]
        rows[kind].append({"weights": weights, "mass": rec["mass"]})
        keys[kind].append(key)
    identity = {"schema_version": _BATCH, "scope_sha256": scope_sha,
                "receipt_sha256s": sorted(bound)}
    return {**identity, "batch_sha256": digest(identity),
            "endpoints": [str(v) for v in grid],
            "lower": rows["lower"], "upper": rows["upper"],
            "lower_keys": keys["lower"], "upper_keys": keys["upper"]}


def verify_bound(scope, receipts, approved_digests, expected_batch_sha256,
                 lower_by_digest, upper_by_digest, *, kind="lower", cell_masses=None):
    """Rebuild the batch; bind dual multipliers by digest, not arrival order."""
    batch = bind_weighted_receipts(scope, receipts, approved_digests)
    if sha(expected_batch_sha256) != batch["batch_sha256"]:
        raise ValueError("unexpected batch identity")
    def ordered(mapping, keys):
        if type(mapping) is not dict or set(mapping) != set(keys):
            raise ValueError("multipliers must match exact receipt digests")
        return [mapping[k] for k in keys]
    result = verify(batch["endpoints"], batch["lower"], batch["upper"],
                    ordered(lower_by_digest, batch["lower_keys"]),
                    ordered(upper_by_digest, batch["upper_keys"]),
                    kind=kind, cell_masses=cell_masses)
    return {**result, "scope_sha256": batch["scope_sha256"],
            "batch_sha256": batch["batch_sha256"]}
