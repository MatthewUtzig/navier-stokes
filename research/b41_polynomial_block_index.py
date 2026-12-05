"""Exact rectangular polynomial frame and block positive-index lower bound."""
import json
import sys
from bernstein_cell_bound import load, rat, require
from bernstein_characteristic_bound import add_scaled
from b41_parametric_signed_tree import pairs, matrix_input
from b41_polynomial_state_maps import keys, parse_map, pullback
from b41_bernstein_positive_index import verify as verify_index
from b41_bernstein_index_replay import replay

SCHEMA = "navier_stokes.polynomial_block_index.v1"


def verify(data):
    keys(data, "schema dimension frame_dimension form_terms frame_terms threshold blocks max_depth max_cells")
    require(data["schema"] == SCHEMA, "invalid block index schema")
    n, k, depth, cells = (data[x] for x in ("dimension", "frame_dimension", "max_depth", "max_cells"))
    require(type(n) is int and 1 <= n <= 16 and type(k) is int and 1 <= k <= n,
            "invalid frame dimensions")
    require(type(depth) is int and 0 <= depth <= 6 and type(cells) is int and 1 <= cells <= 256,
            "invalid global budget")
    raw = data["form_terms"]
    M = parse_map(n, n, raw)
    require(all(t[0] <= t[1] for t in raw), "not upper triangle")
    C = {(i,j): dict(M[i][j]) for i,j in pairs(n)}
    threshold = rat(data["threshold"])
    for i in range(n):
        add_scaled(C[i,i], {(0,0): threshold}, -1)
    P = parse_map(n, k, data["frame_terms"])
    blocks = data["blocks"]
    require(type(blocks) is list and 1 <= len(blocks) <= k, "invalid block list")
    sizes, minima = [], []
    for block in blocks:
        require(type(block) is list and len(block) == 2, "invalid block")
        w, r = block
        require(type(w) is int and 1 <= w <= 4 and type(r) is int and 0 <= r <= w,
                "invalid block size or requested index")
        sizes.append(w)
        minima.append(r)
    require(sum(sizes) == k and sum(minima) > 0, "invalid block partition or total index")
    R = pullback(C, P)
    owners = [j for j,w in enumerate(sizes) for _ in range(w)]
    visited = lower = offset = 0
    receipts = []
    def report(status, reason):
        return dict(status=status, reason=reason, visited_cells=visited,
                    verified_block_receipts=receipts,
                    positive_index_lower_bound=lower if status == "CERTIFIED" else None,
                    upstream_mapping_verified=False, full_certificate_verified=False,
                    dispatch_authorized=False)
    if any(p and owners[i] != owners[j] for (i,j),p in R.items()):
        return report("INCONCLUSIVE", "OFF_BLOCK_COUPLING")
    for w,r in zip(sizes,minima):
        start = offset
        offset += w
        if not r:
            continue
        if visited >= cells:
            return report("INCONCLUSIVE", "CELL_CAP")
        block = {(i,j): R[i+start,j+start] for i,j in pairs(w)}
        if any(a > 6 or b > 6 or w*a > 12 or w*b > 12 or len(str(v)) > 96
               for p in block.values() for (a,b),v in p.items()):
            return report("INCONCLUSIVE", "BLOCK_ARITHMETIC_CAP")
        cert = matrix_input(w, block, depth, cells-visited, "0", w-r)
        found = verify_index(cert)
        visited += found["visited"]
        if found["status"] != "CERTIFIED":
            return report("INCONCLUSIVE", "BLOCK_INDEX_NOT_CERTIFIED")
        checked = replay(cert, found["cover_receipt"])
        require(checked["status"] == "CERTIFIED" and checked["visited"] == found["visited"],
                "internal cover replay failed")
        lower += checked["positive_index_lower_bound"]
        receipts.append(dict(offset=start, input=cert, cover=found["cover_receipt"],
                             positive_index_lower_bound=checked["positive_index_lower_bound"]))
    return report("CERTIFIED", "EXACT_BLOCK_FRAME")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: b41_polynomial_block_index.py INPUT.json")
    print(json.dumps(verify(load(sys.argv[1])), sort_keys=True))
