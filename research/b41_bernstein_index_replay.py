"""Replay an untrusted, complete B.41 Bernstein index cover.

A digest binds data, not authenticity. No dispatch or upstream verification.
"""
import json
import sys

from bernstein_cell_bound import load, require
from bernstein_matrix_bound import split_all
from b41_descartes_index import upper_nonnegative_roots
from b41_bernstein_positive_index import (
    COVER_SCHEMA, input_digest, prepare, sign_intervals,
)


def validate_paths(paths, depth_cap, cell_cap):
    require(type(paths) is list and 1 <= len(paths) <= cell_cap,
            "invalid leaf list")
    for path in paths:
        require(type(path) is str and len(path) <= depth_cap
                and all(c in "0123" for c in path), "invalid leaf path")
    ordered = sorted(paths)
    require(all(not q.startswith(p) for p, q in zip(ordered, ordered[1:])),
            "duplicate or overlapping leaves")
    depth = max(map(len, paths))
    require(sum(4**(depth-len(p)) for p in paths) == 4**depth,
            "incomplete cover")
    # A full four-ary tree with L leaves has (4L-1)/3 total nodes.
    require((4*len(paths)-1)//3 <= cell_cap, "cover exceeds node budget")
    return frozenset(paths)


def replay(data, receipt):
    n, b, depth_cap, cell_cap, root = prepare(data)
    require(type(receipt) is dict and set(receipt) ==
            {"schema", "input_sha256", "leaf_paths"}
            and receipt["schema"] == COVER_SCHEMA, "invalid cover schema")
    require(receipt["input_sha256"] == input_digest(data), "input digest mismatch")
    leaves = validate_paths(receipt["leaf_paths"], depth_cap, cell_cap)
    prefixes = {p[:i] for p in leaves for i in range(len(p))}
    todo = [(root, "")]
    visited = checked = worst = 0
    while todo:
        grids, path = todo.pop()
        visited += 1
        require(visited <= cell_cap, "replay node budget exhausted")
        if path in leaves:
            upper = upper_nonnegative_roots(sign_intervals(grids))
            if upper > b:
                return dict(status="INCONCLUSIVE", failed_leaf=path,
                            visited=visited, certified_leaves=checked,
                            upstream_mapping_verified=False,
                            full_certificate_verified=False,
                            dispatch_authorized=False)
            checked += 1
            worst = max(worst, upper)
        else:
            require(path in prefixes and len(path) < depth_cap,
                    "missing replay branch")
            todo.extend((child, path+str(i))
                        for i, child in enumerate(split_all(grids)))
    require(checked == len(leaves), "leaf accounting failure")
    return dict(status="CERTIFIED", visited=visited, certified_leaves=checked,
                max_nonpositive=worst, positive_index_lower_bound=n-worst,
                input_sha256=receipt["input_sha256"],
                upstream_mapping_verified=False, full_certificate_verified=False,
                dispatch_authorized=False)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: b41_bernstein_index_replay.py INPUT.json COVER.json")
    print(json.dumps(replay(load(sys.argv[1]), load(sys.argv[2])), sort_keys=True))
