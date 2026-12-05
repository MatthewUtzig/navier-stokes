#!/usr/bin/env python3
"""Offline JSON adapter for a bounded B.41 Bernstein index cover receipt."""
import json
import sys

from bernstein_cell_bound import unique_keys
from b41_bernstein_index_replay import replay

MAX_INPUT = 65536
KEYS = {"example_only", "matrix", "cover"}


def verify(raw):
    if type(raw) is not bytes or len(raw) > MAX_INPUT:
        raise ValueError("input exceeds byte cap")
    data = json.loads(raw, object_pairs_hook=unique_keys)
    if type(data) is not dict or set(data) != KEYS:
        raise ValueError("unexpected input fields")
    if type(data["example_only"]) is not bool:
        raise ValueError("expected boolean example_only")
    result = replay(data["matrix"], data["cover"])
    certified = result["status"] == "CERTIFIED"
    status = ("example-only-positive-index-certified" if data["example_only"]
              else "conditional-positive-index-certified") if certified else "inconclusive"
    return dict(status=status, example_only=data["example_only"],
                visited=result["visited"], certified_leaves=result["certified_leaves"],
                positive_index_lower_bound=result.get("positive_index_lower_bound"),
                max_nonpositive=result.get("max_nonpositive"),
                failed_leaf=result.get("failed_leaf"),
                input_sha256=data["cover"]["input_sha256"],
                input_bounds_independently_validated=False,
                upstream_certificate_verified=False,
                dispatch_authorized=False)


def main():
    try:
        result = verify(sys.stdin.buffer.read(MAX_INPUT+1))
    except (ValueError, TypeError, ArithmeticError, RecursionError) as exc:
        print(f"rejected: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
