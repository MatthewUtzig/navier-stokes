"""Weighted adaptive B.41 index cover, exact rational reference."""
from fractions import Fraction as F

from b41_descartes_index import rat
from b41_adaptive_index_cover import (
    normalize, bounded, inertia, split, square_range, product_range,
    MAX_DIM, MAX_NODES, MAX_DEPTH,
)
from b41_lifted_index_bound import _dense_lift
from b41_signed_diagonal_lowrank_inertia import _signed_diagonal_inertia


def normalize_weighted(diagonal, box, weights, b, tau):
    d, y, tau, b = normalize(
        [rat(x) for x in diagonal],
        [[tuple(map(rat, a)) for a in row] for row in box],
        rat(tau), b)
    if len(weights) != len(y[0]):
        raise ValueError("weight count must match columns")
    u = []
    for a in weights:
        if len(a) != 2:
            raise ValueError("weight interval needs two endpoints")
        lo, hi = map(rat, a)
        if lo < 0 or hi < lo:
            raise ValueError("nonnegative ordered weight interval required")
        u.append(hi)
    return d, y, tuple(u), b, tau


def weighted_lower_matrix(d, y, u, tau):
    """Midpoint/radius Loewner lower bound after freezing upper weights."""
    n = len(d)
    L = [[F(0) for _ in d] for _ in d]
    radii = [F(0) for _ in d]
    for i in range(n):
        for k in range(i,n):
            lo = hi = tau*d[i] if i == k else F(0)
            for j,w in enumerate(u):
                if not w:
                    continue
                a,b = square_range(y[i][j]) if i == k else product_range(y[i][j],y[k][j])
                lo = bounded(lo-bounded(w*b))
                hi = bounded(hi-bounded(w*a))
            L[i][k] = L[k][i] = bounded((lo+hi)/2)
            r = bounded((hi-lo)/2)
            radii[i] = bounded(radii[i]+r)
            if i != k:
                radii[k] = bounded(radii[k]+r)
    for i in range(n):
        L[i][i] = bounded(L[i][i]-radii[i])
    return L


def weighted_lift_factors(d, y, u, tau):
    """Weighted version of PR #595 without square-root inflation."""
    alpha = [bounded(tau*x) for x in d]
    centers = [[] for _ in d]
    weights = []
    for j,w in enumerate(u):
        if not w:
            continue
        c = [bounded((row[j][0]+row[j][1])/2) for row in y]
        r = [bounded((row[j][1]-row[j][0])/2) for row in y]
        s = F(0)
        for x in r:
            s = bounded(s+x)
        nonzero = any(c)
        factor = bounded(w*bounded(s+1 if nonzero else s))
        for i in range(len(d)):
            alpha[i] = bounded(alpha[i]-bounded(r[i]*factor))
        if nonzero:
            weights.append(factor)
            for i in range(len(d)):
                centers[i].append(c[i])
    return alpha, centers, weights


def _leaf(d, y, u, b, tau):
    target = len(d)-b
    try:
        if inertia(weighted_lower_matrix(d,y,u,tau))[0] >= target:
            return True
    except ArithmeticError:
        pass
    try:
        factors = weighted_lift_factors(d,y,u,tau)
        if len(factors[2]) < len(d):
            try:
                return _signed_diagonal_inertia(*factors)[0] >= target
            except ArithmeticError:
                pass
        return inertia(_dense_lift(*factors))[0] >= target
    except ArithmeticError:
        return False


def certify_weighted_adaptive(diagonal, box, weights, b, tau,
                              max_nodes=MAX_NODES,max_depth=MAX_DEPTH):
    d,y,u,b,tau = normalize_weighted(diagonal,box,weights,b,tau)
    if (type(max_nodes) is not int or not 1 <= max_nodes <= MAX_NODES or
            type(max_depth) is not int or not 0 <= max_depth <= MAX_DEPTH):
        raise ValueError("invalid search budget")
    stack,leaves=[("",y)],[]
    nodes=depth=0
    status="INCONCLUSIVE"
    try:
        while stack and nodes < max_nodes:
            path,sub=stack.pop()
            nodes+=1
            depth=max(depth,len(path))
            if _leaf(d,sub,u,b,tau):
                leaves.append(path)
                continue
            children=split(sub) if len(path)<max_depth else None
            if children is None:
                break
            stack.extend(((path+"1",children[1]),(path+"0",children[0])))
        else:
            if not stack:
                status="CERTIFIED"
    except ArithmeticError:
        pass
    return {"status":status,"nodes":nodes,"depth":depth,
            "leaves":tuple(leaves) if status=="CERTIFIED" else ()}


def verify_weighted_cover(diagonal,box,weights,b,tau,leaves):
    d,y,u,b,tau=normalize_weighted(diagonal,box,weights,b,tau)
    if not isinstance(leaves,(tuple,list)) or not 1<=len(leaves)<=MAX_NODES:
        return False
    if any(type(p) is not str or len(p)>MAX_DEPTH or set(p)-{"0","1"}
           for p in leaves):
        return False
    leaf_set=set(leaves)
    if len(leaf_set)!=len(leaves):
        return False
    prefixes={p[:k] for p in leaf_set for k in range(len(p))}
    if leaf_set & prefixes or len(prefixes)+len(leaf_set)>MAX_NODES:
        return False
    stack,seen=[("",y)],set()
    try:
        while stack:
            path,sub=stack.pop()
            if path in leaf_set:
                if not _leaf(d,sub,u,b,tau):
                    return False
                seen.add(path)
            elif path in prefixes:
                children=split(sub)
                if children is None:
                    return False
                stack.extend(((path+"1",children[1]),(path+"0",children[0])))
            else:
                return False
    except ArithmeticError:
        return False
    return seen==leaf_set


def adaptive_terminal_fallback(diagonal,box,weights,b,tau):
    """Return a replayed receipt or None, preserving the older larger row cap."""
    if len(diagonal)>MAX_DIM:
        return None
    result=certify_weighted_adaptive(diagonal,box,weights,b,tau)
    if result["status"]=="CERTIFIED" and verify_weighted_cover(
            diagonal,box,weights,b,tau,result["leaves"]):
        return result
    return None
