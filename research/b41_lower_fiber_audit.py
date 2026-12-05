"""Exact pointwise B.41 lower-form state-fiber consistency audit.

For H >= D-YY^T and x=(z+Lu,u), a finite state upper bound for
every u must dominate the supremum of the lower form. This module
does not prove that H or any actual state satisfies the assumptions.
"""
from fractions import Fraction as F

from b41_adaptive_index_cover import normalize, rational, bounded, inertia


def lower_fiber_audit(d,y,l):
    """Return base obstruction, reachable-state constraints and lower metric.

    All inputs are exact rational point data. If the free block has a
    positive direction, the base state z=0 is impossible. Otherwise
    constraints R z=0 are necessary for any reachable state with finite Q;
    on that set Q must be at least z^T metric z. This is the exact
    supremum for the LOWER form, not necessarily for the actual H.
    """
    d,y,_,_ = normalize(d,[[(v,v) for v in row] for row in y],1,0)
    n,m = len(d),len(y[0])
    a = len(l)
    b = n-a
    if not 1 <= a <= n or any(len(row)!=b for row in l):
        raise ValueError("invalid free graph dimensions")
    l = [list(map(rational,row)) for row in l]
    y = [[v[0] for v in row] for row in y]
    try:
        h = [[bounded(d[i]*(i==j)-sum((y[i][k]*y[j][k] for k in range(m)),F(0)))
              for j in range(n)] for i in range(n)]
        k = l+[[F(i==j) for j in range(b)] for i in range(b)]
        hk = [[bounded(sum((h[i][p]*k[p][j] for p in range(n)),F(0)))
               for j in range(b)] for i in range(n)]
        c = [[bounded(sum((k[p][i]*hk[p][j] for p in range(n)),F(0)))
              for j in range(b)] for i in range(b)]
        signs = inertia(c)
        if signs[0]:
            return {"status":"BASE_CONTRADICTION","free_inertia":signs}
        A = [row[:a] for row in h[:a]]
        B = [row[:] for row in hk[:a]]
        # Eliminate strictly negative free pivots by completing squares.
        # The remaining negative-semidefinite block with all diagonals
        # zero is identically zero; its coupling yields linear conditions.
        while c:
            p = next((i for i in range(len(c)) if c[i][i]<0),None)
            if p is None:
                if any(v for row in c for v in row):
                    raise ArithmeticError("unexpected nonzero residual")
                break
            pivot = c[p][p]
            rest = [i for i in range(len(c)) if i!=p]
            A = [[bounded(A[i][j]-B[i][p]*B[j][p]/pivot)
                  for j in range(a)] for i in range(a)]
            B = [[bounded(B[i][j]-B[i][p]*c[p][j]/pivot)
                  for j in rest] for i in range(a)]
            c = [[bounded(c[i][j]-c[i][p]*c[p][j]/pivot)
                  for j in rest] for i in rest]
        constraints = tuple(tuple(B[i][j] for i in range(a))
                            for j in range(len(c)) if any(B[i][j] for i in range(a)))
        return {"status":"LOWER_FORM_RESTRICTIONS" if constraints else "LOWER_FORM_FINITE",
                "free_inertia":signs,"constraints":constraints,
                "metric":tuple(tuple(row) for row in A)}
    except ArithmeticError:
        return {"status":"INCONCLUSIVE"}
