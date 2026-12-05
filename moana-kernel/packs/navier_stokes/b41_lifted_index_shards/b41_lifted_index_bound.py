"""Conditional B.41 adaptive index certificate with a centered column lift.

Exact rational reference implementation. Reuses the bounded inertia and
partition primitives of b41_adaptive_index_cover (PR #585). No PDE or
upstream numerical certificate is established by this module.
"""
from fractions import Fraction as F

from b41_adaptive_index_cover import (
    MAX_NODES, MAX_DEPTH, normalize, bounded, inertia, split, lower_matrix,
)


def lifted_factors(d, y, tau):
    """Return diagonal, nonzero center columns, and positive weights."""
    n, m = len(d), len(y[0])
    alpha = [bounded(tau*di) for di in d]
    centers = [[] for _ in d]
    weights = []
    for j in range(m):
        c = [bounded((y[i][j][0]+y[i][j][1])/2) for i in range(n)]
        r = [bounded((y[i][j][1]-y[i][j][0])/2) for i in range(n)]
        s = F(0)
        for ri in r:
            s = bounded(s+ri)
        nonzero_center = any(c)
        factor = bounded(s+1) if nonzero_center else s
        for i in range(n):
            alpha[i] = bounded(alpha[i]-bounded(r[i]*factor))
        if nonzero_center:
            weights.append(factor)
            for i in range(n):
                centers[i].append(c[i])
    return alpha, centers, weights


def _dense_lift(alpha, centers, weights):
    n = len(alpha)
    L = [[alpha[i] if i == k else F(0) for k in range(n)] for i in range(n)]
    for j, w in enumerate(weights):
        for i in range(n):
            for k in range(i, n):
                cost = bounded(bounded(centers[i][j]*centers[k][j])*w)
                L[i][k] = L[k][i] = bounded(L[i][k]-cost)
    return L


def lifted_lower_matrix(d, y, tau):
    """Loewner lower bound for tau*D-YY^T on a normalized rational box."""
    return _dense_lift(*lifted_factors(d, y, tau))


def lifted_positive_index(d, y, tau):
    """Evaluate the same matrix using a small signed Gram when possible."""
    from b41_signed_diagonal_lowrank_inertia import _signed_diagonal_inertia
    factors = lifted_factors(d, y, tau)
    if len(factors[2]) < len(d):
        try:
            return _signed_diagonal_inertia(*factors)[0]
        except ArithmeticError:
            pass
    return inertia(_dense_lift(*factors))[0]


def _leaf_method(d, y, tau, b):
    """Either exact lower bound suffices; failures are inconclusive."""
    target = len(d)-b
    try:
        if inertia(lower_matrix(d, y, tau))[0] >= target:
            return "gram"
    except ArithmeticError:
        pass
    try:
        if lifted_positive_index(d, y, tau) >= target:
            return "lift"
    except ArithmeticError:
        pass
    return None


def certify(d, y, tau, b, max_nodes=MAX_NODES, max_depth=MAX_DEPTH):
    """Search with the same deterministic split as PR #585."""
    d, y, tau, b = normalize(d, y, tau, b)
    if (type(max_nodes) is not int or not 1 <= max_nodes <= MAX_NODES or
            type(max_depth) is not int or not 0 <= max_depth <= MAX_DEPTH):
        raise ValueError("invalid search budget")
    stack, leaves = [("", y)], []
    nodes = depth = lift_only = 0
    status = "INCONCLUSIVE"
    try:
        while stack and nodes < max_nodes:
            path, box = stack.pop()
            nodes += 1
            depth = max(depth, len(path))
            method = _leaf_method(d, box, tau, b)
            if method:
                leaves.append(path)
                lift_only += int(method == "lift")
                continue
            if len(path) == max_depth:
                break
            children = split(box)
            if children is None:
                break
            stack.extend(((path+"1", children[1]), (path+"0", children[0])))
        else:
            if not stack:
                status = "CERTIFIED"
    except ArithmeticError:
        pass
    return {"status": status, "nodes": nodes, "depth": depth,
            "lift_only_leaves": lift_only if status == "CERTIFIED" else 0,
            "leaves": tuple(leaves) if status == "CERTIFIED" else ()}


def verify_cover(d, y, tau, b, leaves):
    """Replay a complete partition, recomputing either lower bound."""
    d, y, tau, b = normalize(d, y, tau, b)
    if not isinstance(leaves, (tuple, list)) or not 1 <= len(leaves) <= MAX_NODES:
        return False
    if any(type(p) is not str or len(p) > MAX_DEPTH or
           set(p)-{"0", "1"} for p in leaves):
        return False
    leaf_set = set(leaves)
    if len(leaf_set) != len(leaves):
        return False
    prefixes = {p[:k] for p in leaf_set for k in range(len(p))}
    if leaf_set & prefixes or len(prefixes)+len(leaf_set) > MAX_NODES:
        return False
    stack, seen = [("", y)], set()
    try:
        while stack:
            path, box = stack.pop()
            if path in leaf_set:
                if _leaf_method(d, box, tau, b) is None:
                    return False
                seen.add(path)
            elif path in prefixes:
                children = split(box)
                if children is None:
                    return False
                stack.extend(((path+"1", children[1]), (path+"0", children[0])))
            else:
                return False
    except ArithmeticError:
        return False
    return seen == leaf_set
