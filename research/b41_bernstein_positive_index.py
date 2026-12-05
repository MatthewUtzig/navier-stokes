"""Bounded exact correlated polynomial positive-index cover.

This supplements, but does not change, the upstream acceptance path.
Nonacceptance is inconclusive. No floating-point or worker admission.
"""
from fractions import Fraction as F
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


def verify(data):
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
    todo = [(root, 0)]
    visited = leaves = unresolved = 0
    worst = 0
    while todo and visited < cell_cap:
        grids, depth = todo.pop()
        visited += 1
        upper = upper_nonnegative_roots(sign_intervals(grids))
        if upper <= b:
            leaves += 1
            worst = max(worst, upper)
        elif depth == depth_cap:
            unresolved += 1
        else:
            todo.extend((child, depth+1) for child in split_all(grids))
    complete = not todo and not unresolved
    return dict(status="CERTIFIED" if complete else "INCONCLUSIVE",
                visited=visited, certified_leaves=leaves,
                unresolved_cells=unresolved+len(todo),
                max_nonpositive=worst if complete else None,
                positive_index_lower_bound=n-worst if complete else None,
                upstream_mapping_verified=False, full_certificate_verified=False)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: b41_bernstein_positive_index.py INPUT.json")
    print(json.dumps(verify(load(sys.argv[1])), sort_keys=True))
