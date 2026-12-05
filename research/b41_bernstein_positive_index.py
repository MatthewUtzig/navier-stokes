"""Bounded exact correlated polynomial positive-index cover.

This supplements, but does not change, the upstream acceptance path.
Nonacceptance is inconclusive. No floating-point or worker admission.
"""
from fractions import Fraction as F
import hashlib
import json
import sys

from bernstein_cell_bound import load, power_to_bernstein, require
from bernstein_matrix_bound import SCHEMA as MATRIX_SCHEMA, parse, split_all
from bernstein_characteristic_bound import characteristic_coefficients
from b41_descartes_index import upper_nonnegative_roots

SCHEMA = "navier_stokes.bernstein_positive_index.v1"


def sign_intervals(grids):
    out = [(F(1), F(1))]
    for grid in grids:
        vals = [c for row in grid for c in row]
        out.append((min(vals), max(vals)))
    return out


def prepare(data):
    require(type(data) is dict and data.get("schema") == SCHEMA
            and "max_nonpositive" in data, "invalid index schema")
    b = data["max_nonpositive"]
    matrix = {k: v for k, v in data.items() if k != "max_nonpositive"}
    matrix["schema"] = MATRIX_SCHEMA
    n, pairs, polys, depth_cap, cell_cap = parse(matrix)
    require(type(b) is int and 0 <= b < n, "invalid nonpositive budget")
    require(all(n*i <= 12 and n*j <= 12
                for p in polys.values() for i, j in p),
            "characteristic polynomial degree cap")
    a = [[polys[tuple(sorted((i, j)))] for j in range(n)] for i in range(n)]
    root = tuple(power_to_bernstein(p) for p in characteristic_coefficients(a))
    return n, b, depth_cap, cell_cap, root


COVER_SCHEMA = "navier_stokes.bernstein_positive_index_cover.v1"


def input_digest(data):
    # Call only after prepare() validates the exact rational input schema.
    payload = json.dumps(data, sort_keys=True, separators=(",", ":"),
                         ensure_ascii=True, allow_nan=False).encode("ascii")
    return hashlib.sha256(payload).hexdigest()


def verify(data):
    n, b, depth_cap, cell_cap, root = prepare(data)
    todo = [(root, "")]
    visited = unresolved = 0
    leaves = []
    worst = 0
    while todo and visited < cell_cap:
        grids, path = todo.pop()
        visited += 1
        upper = upper_nonnegative_roots(sign_intervals(grids))
        if upper <= b:
            leaves.append(path)
            worst = max(worst, upper)
        elif len(path) == depth_cap:
            unresolved += 1
        else:
            todo.extend((child, path+str(i))
                        for i, child in enumerate(split_all(grids)))
    complete = not todo and not unresolved
    receipt = (dict(schema=COVER_SCHEMA, input_sha256=input_digest(data),
                    leaf_paths=sorted(leaves)) if complete else None)
    return dict(status="CERTIFIED" if complete else "INCONCLUSIVE",
                visited=visited, certified_leaves=len(leaves),
                unresolved_cells=unresolved+len(todo),
                max_nonpositive=worst if complete else None,
                positive_index_lower_bound=n-worst if complete else None,
                cover_receipt=receipt,
                upstream_mapping_verified=False, full_certificate_verified=False)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: b41_bernstein_positive_index.py INPUT.json")
    print(json.dumps(verify(load(sys.argv[1])), sort_keys=True))
