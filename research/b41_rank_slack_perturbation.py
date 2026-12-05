"""Low-rank and norm perturbation of a verified B.41 index margin.

Standalone exact-rational sufficient receipt. Unbounded perturbations are
allowed only in explicitly selected rows/columns paid for by index slack.
No numerical certificate, upstream proof, or runtime dispatch is asserted.
"""
from fractions import Fraction as F

from b41_adaptive_index_cover import normalize, inertia, bounded, rational
from b41_adaptive_cover_margin import exact_work, verify_margin


def selected(values, size):
    if not isinstance(values, (tuple, list)) or len(values) > size:
        raise ValueError("invalid selected indices")
    if any(type(v) is not int or not 0 <= v < size for v in values):
        raise ValueError("invalid selected index")
    if len(set(values)) != len(values):
        raise ValueError("duplicate selected index")
    return set(values)


def verify_perturbation(d, y, tau, b0, leaves, eta, b, expansion, mu,
                        ignored_rows=(), ignored_cols=(), beta=None):
    """Certify H' >= D-Y'Y'^T has >= n-b directions strictly above mu D.

    Y' is in the componentwise expanded old box off the selected rows and
    columns; entries in the selected rows or columns are unrestricted.
    Nonacceptance is inconclusive. Malformed input raises ValueError.
    """
    d, y, tau, b0 = normalize(d, y, tau, b0)
    n, m = len(d), len(y[0])
    if type(b) is not int or not b0 <= b < n:
        raise ValueError("invalid new index budget")
    rows, cols = selected(ignored_rows, n), selected(ignored_cols, m)
    rank_cost = min(n, m, len(rows)+len(cols))
    if len(expansion) != n or any(len(row) != m for row in expansion):
        raise ValueError("invalid expansion dimensions")
    e = [[rational(v) for v in row] for row in expansion]
    if any(v < 0 for row in e for v in row):
        raise ValueError("negative expansion")
    eta, mu = exact_work(eta), rational(mu)
    if not 0 < mu <= 1:
        raise ValueError("invalid requested positive margin")
    if beta is not None:
        beta = exact_work(beta)
        if beta < 0:
            raise ValueError("negative norm bound")
    if rank_cost > b-b0 or not 0 < eta < tau:
        return False
    for i in range(n):
        for j in range(m):
            if i in rows or j in cols:
                e[i][j] = F(0)
    try:
        if not verify_margin(d, y, tau, b0, leaves, eta):
            return False
        # Entrywise nonnegative Gram of the residual magnitude bound.
        w = [[bounded(sum((e[i][j]*e[i][k]/d[i] for i in range(n)), F(0)))
              for k in range(m)] for j in range(m)]
        if beta is None:
            beta = min(bounded(sum((w[j][j] for j in range(m)), F(0))),
                       max((bounded(sum(row, F(0))) for row in w), default=F(0)))
        else:
            shifted = [[bounded((beta if j == k else F(0))-w[j][k])
                        for k in range(m)] for j in range(m)]
            if inertia(shifted)[1]:
                return False
        a = bounded(tau-eta)
        gap = bounded(1-mu-a-beta)
        return gap >= 0 and bounded(gap*gap) >= bounded(4*a*beta)
    except ArithmeticError:
        return False
