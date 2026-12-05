"""Conditional anisotropic B.41 terminal metric from verified local covers."""
from fractions import Fraction as F

from b41_adaptive_index_cover import rational, bounded, inertia
from b41_support_grouped_index import grouped_load_receipt, _matching_bound


def _inverse_spd(g):
    k = len(g)
    if inertia(g)[0] != k:
        return None
    a = [list(row)+[F(i == j) for j in range(k)] for i,row in enumerate(g)]
    for i in range(k):
        p = a[i][i]
        if p <= 0:
            return None
        a[i] = [bounded(v/p) for v in a[i]]
        for j in range(k):
            if j == i:
                continue
            t = a[j][i]
            a[j] = [bounded(x-t*y) for x,y in zip(a[j],a[i])]
    inv = tuple(tuple(row[k:]) for row in a)
    if any(inv[i][j] != inv[j][i] for i in range(k) for j in range(k)):
        return None
    if any(bounded(sum((g[i][l]*inv[l][j] for l in range(k)), F(0))) != (i == j)
           for i in range(k) for j in range(k)):
        return None
    return inv


def grouped_terminal_metric(d, y, groups, j, excluded=()):
    """Verify local covers and return a conditional quotient metric.

    J=j has a nonzero number of rows, n columns and b=n-a free directions.
    Caller must establish H>=D-YY^T, H nonpositive on ker(J), and
    Q(z)>=x^T H x for every state x with Jx=z. None is inconclusive.
    The returned metric does not establish these external hypotheses.
    """
    n, a = len(d), len(j)
    if not 1 <= a <= n or any(len(row) != n for row in j):
        raise ValueError("invalid terminal dimensions")
    j = tuple(tuple(rational(v) for v in row) for row in j)
    if (not isinstance(excluded,(list,tuple)) or len(excluded)>n or
            any(type(i) is not int or not 0 <= i < n for i in excluded) or
            len(set(excluded)) != len(excluded)):
        raise ValueError("invalid excluded coordinates")
    excluded = set(excluded)
    b = n-a
    keep = tuple(i for i in range(n) if i not in excluded)
    try:
        receipt = grouped_load_receipt(d,y,groups)
        if receipt is None:
            return None
        d, loads, supports, budgets = receipt
        # Coordinate exclusions are additional singleton-supported constraints.
        supports = supports+tuple((i,) for i in sorted(excluded))
        budgets = budgets+(1,)*len(excluded)
        rank_bound = _matching_bound(supports,budgets,n)
        if rank_bound > b:
            return None
        weights = tuple(bounded((1-loads[i])*d[i]) for i in keep)
        if any(v <= 0 for v in weights):
            return None
        g = [[bounded(sum((j[p][i]*j[q][i]/w for i,w in zip(keep,weights)), F(0)))
              for q in range(a)] for p in range(a)]
        metric = _inverse_spd(g)
        if metric is None:
            return None
        return {"metric":metric,"row_metric":tuple(zip(keep,weights)),
                "rank_bound":rank_bound,"loads":loads}
    except ArithmeticError:
        return None
