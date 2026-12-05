#!/usr/bin/env python3
"""Exact-rational reference checker: real signed-tree sufficient conditions."""
import argparse
import copy
import json
import sys
import unittest
from fractions import Fraction as Q

MAX_N = 32
MAX_NODES = 128
MAX_LEAVES = 256
MAX_COLS = 128
MAX_BYTES = 2_000_000


def require(ok, message):
    if not ok:
        raise ValueError(message)


def integer(x):
    return type(x) is int


def q(x):
    require(integer(x) or isinstance(x, str), "rational must be int/string")
    require(len(str(x)) <= 128, "oversized rational token")
    try:
        return Q(x)
    except (ValueError, ZeroDivisionError):
        raise ValueError("invalid rational") from None


def keys(obj, expected):
    require(isinstance(obj, dict) and set(obj) == set(expected.split()),
            "unexpected or missing fields")


def seq(obj, limit):
    require(isinstance(obj, list) and len(obj) <= limit, "invalid list/size")
    return obj


def vec(obj, n):
    require(isinstance(obj, list) and len(obj) == n, "vector dimension")
    return [q(x) for x in obj]


def mat(obj, n):
    require(isinstance(obj, list) and len(obj) == n, "matrix dimension")
    a = [vec(row, n) for row in obj]
    require(all(a[i][j] == a[j][i] for i in range(n) for j in range(n)),
            "matrix not symmetric")
    return a


def zero(n):
    return [[Q(0) for _ in range(n)] for _ in range(n)]


def add(a, b):
    return [[x+y for x, y in zip(r, s)] for r, s in zip(a, b)]


def gram(cols, n):
    return [[sum((c[i]*c[j] for c in cols), Q(0))
             for j in range(n)] for i in range(n)]


def psd(a):
    """Exact Schur-complement PSD test, including singular matrices."""
    a = [row[:] for row in a]
    while a:
        n = len(a)
        if any(a[i][i] < 0 for i in range(n)):
            return False
        if any(a[i][i] == 0 and any(a[i]) for i in range(n)):
            return False
        p = next((i for i in range(n) if a[i][i] > 0), None)
        if p is None:
            return True
        keep = [i for i in range(n) if i != p]
        a = [[a[i][j] - a[i][p]*a[p][j]/a[p][p] for j in keep]
             for i in keep]
    return True


def assemble_real_point_tree(data):
    """Check local bounds and assemble exact forms, without a dimension claim."""
    keys(data, "n bad_dimension nodes leaves negative_columns")
    n, b = data["n"], data["bad_dimension"]
    require(integer(n) and 1 <= n <= MAX_N, "invalid ambient dimension")
    require(integer(b) and 0 <= b <= n, "invalid bad dimension")
    nodes = {}
    for raw in seq(data["nodes"], MAX_NODES):
        keys(raw, "id parent front input base pivots slack pivot_value weight radius positive_columns")
        ident = raw["id"]
        require(isinstance(ident, str) and 0 < len(ident) <= 100
                and ident not in nodes, "duplicate or invalid node id")
        p = seq(raw["pivots"], n)
        require(all(integer(i) and 0 <= i < n for i in p)
                and len(set(p)) == len(p), "invalid/duplicate pivot")
        parent = raw["parent"]
        require(parent is None or isinstance(parent, str), "invalid parent")
        node = {"parent": parent, "pivots": set(p)}
        for k in ("front", "input", "base"):
            node[k] = mat(raw[k], n)
        for k in ("slack", "pivot_value", "weight", "radius"):
            node[k] = vec(raw[k], n)
        require(all(w > 0 for w in node["weight"]), "nonpositive weight")
        require(all(r >= 0 for r in node["radius"]), "negative radius")
        for i in p:
            require(0 < node["slack"][i] <=
                    node["pivot_value"][i]-node["radius"][i],
                    f"{ident}: invalid pivot slack")
        node["positive"] = [vec(v, n) for v in seq(raw["positive_columns"], MAX_COLS)]
        node["negative"] = []
        node["reconstructed"] = zero(n)
        nodes[ident] = node
    roots = [k for k, v in nodes.items() if v["parent"] is None]
    require(len(roots) == 1, "need exactly one root")
    root = roots[0]
    for ident, node in nodes.items():
        seen = set()
        current = ident
        while current != root:
            require(current not in seen, "parent cycle")
            seen.add(current)
            parent = nodes[current]["parent"]
            require(parent in nodes, "unknown parent")
            current = parent
        if ident != root:
            parent = nodes[node["parent"]]
            parent["reconstructed"] = add(parent["reconstructed"], node["front"])
    total_form = zero(n)
    for leaf in seq(data["leaves"], MAX_LEAVES):
        keys(leaf, "node form")
        ident = leaf["node"]
        require(isinstance(ident, str) and ident in nodes, "unknown leaf owner")
        node = nodes[ident]
        leaf_form = mat(leaf["form"], n)
        node["reconstructed"] = add(node["reconstructed"], leaf_form)
        total_form = add(total_form, leaf_form)
    cols = seq(data["negative_columns"], MAX_COLS)
    global_columns = []
    for col in cols:
        keys(col, "node vector")
        ident = col["node"]
        require(isinstance(ident, str) and ident in nodes, "unknown column owner")
        column = vec(col["vector"], n)
        nodes[ident]["negative"].append(column)
        global_columns.append(column)
    require(psd(nodes[root]["front"]), "root front not PSD")

    slack_sum = [Q(0)]*n
    costs = {}
    for ident, v in nodes.items():
        p = v["pivots"]
        gp, gn = gram(v["positive"], n), gram(v["negative"], n)
        rows = []
        for i in range(n):
            cost = Q(0)
            for j in range(n):
                diag_p = v["pivot_value"][i] if i == j and i in p else Q(0)
                diag_np = v["radius"][i] if i == j and i not in p else Q(0)
                rem = v["input"][i][j] - diag_p - gp[i][j] + gn[i][j] - v["base"][i][j]
                e = abs(v["input"][i][j] - v["reconstructed"][i][j])
                f = abs(v["front"][i][j] - v["base"][i][j] + diag_np)
                cost += (abs(rem)+e+f)*v["weight"][i]/v["weight"][j]
            require(cost <= v["radius"][i], f"{ident}: row {i} exceeds radius")
            rows.append(str(cost))
            if i in p:
                slack_sum[i] += v["slack"][i]
        costs[ident] = rows
    require(all(s > 0 for s in slack_sum), "missing pivot coverage")
    penalty = gram(global_columns, n)
    front = nodes[root]["front"]
    root_form = [[front[i][j] + (slack_sum[i] if i == j else Q(0))
                  - penalty[i][j] for j in range(n)] for i in range(n)]
    return {"n": n, "bad_dimension": b, "slack_sum": slack_sum,
            "global_columns": global_columns, "root_form": root_form,
            "total_form": total_form, "row_costs": costs}


def verify(data):
    """Original column-count acceptance path; unchanged dimension rule."""
    # Keep the legacy count rejection before the more expensive local audit.
    keys(data, "n bad_dimension nodes leaves negative_columns")
    n, b = data["n"], data["bad_dimension"]
    require(integer(n) and 1 <= n <= MAX_N, "invalid ambient dimension")
    require(integer(b) and 0 <= b <= n, "invalid bad dimension")
    cols = seq(data["negative_columns"], MAX_COLS)
    require(len(cols) <= b, "negative column count exceeds bad dimension")
    result = assemble_real_point_tree(data)
    slack_sum = result["slack_sum"]
    return {"status": "verified_real_point_conditions",
            "coercivity_margin": str(min(slack_sum)),
            "slack_sum": [str(s) for s in slack_sum],
            "kernel_dimension_lower_bound": n-len(cols),
            "negative_column_count": len(cols), "row_costs": result["row_costs"],
            "scope": "supplied real point matrices only; not PDE certificate"}


def fixture():
    # One truly negative direction; coercivity holds on ker W^T.
    z = [[0, 0], [0, 0]]
    child_front = [[0, 0], [0, 3]]
    leaf = [[-1, 0], [0, 3]]
    def node(ident, parent, front, inp, base, piv, delta, slack):
        return {"id": ident, "parent": parent, "front": copy.deepcopy(front),
                "input": copy.deepcopy(inp), "base": copy.deepcopy(base),
                "pivots": piv, "pivot_value": delta, "slack": slack,
                "weight": [1,1], "radius": [0,0], "positive_columns": []}
    return {"n": 2, "bad_dimension": 1,
            "nodes": [node("child", "root", child_front, leaf, child_front,
                           [0], [3,0], [3,0]),
                      node("root", None, z, child_front, z, [1], [0,3], [0,3])],
            "leaves": [{"node": "child", "form": leaf}],
            "negative_columns": [{"node": "child", "vector": [2,0]}]}


def weighted_fixture():
    z = [[0,0],[0,0]]
    a = [[3,1],[1,5]]
    return {"n":2, "bad_dimension":0,
            "nodes":[{"id":"r","parent":None,"front":z,"input":a,"base":z,
                      "pivots":[0,1],"pivot_value":[3,5],"slack":[1,"9/2"],
                      "radius":[2,"1/2"],"weight":[2,1],"positive_columns":[]}],
            "leaves":[{"node":"r","form":a}],"negative_columns":[]}


class Tests(unittest.TestCase):
    def rejects(self, f):
        with self.assertRaises(ValueError):
            verify(f)

    def test_signed_tree(self):
        r = verify(fixture())
        self.assertEqual(r["coercivity_margin"], "3")
        self.assertEqual(r["kernel_dimension_lower_bound"], 1)

    def test_weight_orientation(self):
        r = verify(weighted_fixture())
        self.assertEqual(r["row_costs"]["r"], ["2", "1/2"])
        f = weighted_fixture()
        f["nodes"][0]["weight"] = [1,2]
        self.rejects(f)

    def test_missing_negative_column(self):
        f = fixture()
        f["negative_columns"] = []
        self.rejects(f)

    def test_column_budget(self):
        f = fixture()
        f["bad_dimension"] = 0
        self.rejects(f)

    def test_cycle(self):
        f = fixture()
        f["nodes"][0]["parent"] = "child"
        self.rejects(f)

    def test_unknown_parent(self):
        f = fixture()
        f["nodes"][0]["parent"] = "missing"
        self.rejects(f)

    def test_missing_pivot(self):
        f = fixture()
        f["nodes"][1]["pivots"] = []
        f["nodes"][1]["front"] = copy.deepcopy(f["nodes"][1]["input"])
        f["nodes"][1]["base"] = copy.deepcopy(f["nodes"][1]["input"])
        self.rejects(f)

    def test_root_indefinite(self):
        f = fixture()
        f["nodes"][1]["front"] = [[0,0],[0,-1]]
        self.rejects(f)

    def test_leaf_disagreement(self):
        f = fixture()
        f["leaves"][0]["form"][0][0] -= 1
        self.rejects(f)

    def test_slack_overclaim(self):
        f = fixture()
        f["nodes"][0]["slack"][0] = 4
        self.rejects(f)

    def test_psd_singular_and_zero_diagonal(self):
        self.assertTrue(psd([[Q(1),Q(1)],[Q(1),Q(1)]]))
        self.assertTrue(psd([[Q(0),Q(0)],[Q(0),Q(2)]]))
        self.assertFalse(psd([[Q(0),Q(1)],[Q(1),Q(2)]]))
        self.assertFalse(psd([[Q(1),Q(2)],[Q(2),Q(1)]]))

    def test_float_rejected(self):
        f = fixture()
        f["nodes"][0]["weight"][0] = 1.0
        self.rejects(f)

    def test_duplicates(self):
        f = fixture()
        f["nodes"].append(copy.deepcopy(f["nodes"][0]))
        self.rejects(f)

    def test_nonzero_errors_and_nonpivot_radius(self):
        f = fixture()
        c = f["nodes"][0]
        c["radius"] = [1,1]
        c["slack"] = [2,0]
        c["input"][0][0] = "-1/2"  # R and E each 1/2
        c["base"][1][1] = 4       # residual -1; front error zero
        r = verify(f)
        self.assertEqual(r["row_costs"]["child"], ["1","1"])
        self.assertEqual(r["coercivity_margin"], "2")

    def test_positive_columns(self):
        f = fixture()
        f["nodes"][0]["positive_columns"] = [[1,0]]
        f["nodes"][0]["input"][0][0] += 1
        f["leaves"][0]["form"][0][0] += 1
        self.assertEqual(verify(f)["coercivity_margin"], "3")


def unique_object(pairs):
    obj = {}
    for k, v in pairs:
        require(k not in obj, "duplicate JSON key")
        obj[k] = v
    return obj


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", nargs="?")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(Tests)
        return 0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1
    if not args.certificate:
        parser.error("certificate path required")
    try:
        with open(args.certificate, "rb") as f:
            raw = f.read(MAX_BYTES+1)
        require(len(raw) <= MAX_BYTES, "certificate too large")
        data = json.loads(raw, object_pairs_hook=unique_object)
        print(json.dumps(verify(data), sort_keys=True, indent=2))
        return 0
    except (ValueError, OSError, TypeError, KeyError) as exc:
        print(f"REJECTED: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
