"""Quantitative B.41 margin and box perturbation receipt for a verified cover."""
from fractions import Fraction as F
from math import lcm

from b41_adaptive_index_cover import (
    normalize, verify_cover, split, lower_matrix, inertia, bounded, WORK_BITS,
)


def exact_work(x):
    if type(x) not in (int, F):
        raise ValueError("expected an exact rational")
    return bounded(F(x))


def lower_leaves(d, y, tau, b, leaves):
    d, y, tau, b = normalize(d, y, tau, b)
    if not verify_cover(d, y, tau, b, leaves):
        return None
    mats = []
    for path in leaves:
        box = y
        for bit in path:
            box = split(box)[int(bit)]
        mats.append(lower_matrix(d, box, tau))
    return d, y, tau, b, mats


def normalized_norm(d, a):
    return max(bounded(sum((abs(v)/di for v in row), F(0)))
               for di, row in zip(d, a))


def leaf_floor(d, a):
    """Half an exact lower bound for every nonzero normalized eigenvalue."""
    pos, neg, _ = inertia(a)
    if pos == 0:
        return F(0)
    entries = [[bounded(v/di) for v in row] for di, row in zip(d, a)]
    q = 1
    for row in entries:
        for v in row:
            q = lcm(q, v.denominator)
            if q.bit_length() > WORK_BITS:
                raise ArithmeticError("common denominator exceeds cap")
    norm = max(sum(abs(v.numerator)*(q//v.denominator) for v in row)
               for row in entries)
    exponent = pos+neg-1
    if q.bit_length()+exponent*norm.bit_length()+1 > WORK_BITS:
        raise ArithmeticError("spectral floor exceeds cap")
    return bounded(F(1, 2*q*norm**exponent))


def shifted_positive(d, a, k, eta):
    # The analytic floor avoids large-rational elimination for tiny margins.
    if inertia(a)[0] < k:
        return False
    try:
        if eta <= leaf_floor(d, a):
            return True
    except ArithmeticError:
        pass
    shifted = [[bounded(v-eta*d[i] if i == j else v)
                for j, v in enumerate(row)] for i, row in enumerate(a)]
    return inertia(shifted)[0] >= k


def verify_margin(d, y, tau, b, leaves, eta):
    eta = exact_work(eta)
    if eta <= 0:
        return False
    try:
        data = lower_leaves(d, y, tau, b, leaves)
        if data is None:
            return False
        d, _, _, b, mats = data
        return all(shifted_positive(d, a, len(d)-b, eta) for a in mats)
    except ArithmeticError:
        return False


def extract_margin(d, y, tau, b, leaves, steps=12):
    """Return an exact positive margin or zero (inconclusive)."""
    if type(steps) is not int or not 0 <= steps <= 32:
        raise ValueError("invalid refinement budget")
    try:
        data = lower_leaves(d, y, tau, b, leaves)
        if data is None:
            return F(0)
        d, _, _, b, mats = data
        hi = min(normalized_norm(d, a) for a in mats)
        try:
            lo = min(leaf_floor(d, a) for a in mats)
        except ArithmeticError:
            lo = F(0)
        for _ in range(steps):
            mid = bounded((lo+hi)/2)
            try:
                if all(shifted_positive(d, a, len(d)-b, mid) for a in mats):
                    lo = mid
                else:
                    hi = mid
            except ArithmeticError:
                break
        return lo
    except ArithmeticError:
        return F(0)


def expansion_debt(d, y, expansion):
    """Relative D Loewner debt for componentwise entry-box expansion."""
    n, m = len(d), len(y[0])
    if len(expansion) != n or any(len(row) != m for row in expansion):
        raise ValueError("invalid expansion dimensions")
    e = [[exact_work(v) for v in row] for row in expansion]
    if any(v < 0 for row in e for v in row):
        raise ValueError("negative expansion")
    a = [[max(abs(lo), abs(hi)) for lo, hi in row] for row in y]
    a_col = [sum((a[j][k] for j in range(n)), F(0)) for k in range(m)]
    e_col = [sum((e[j][k] for j in range(n)), F(0)) for k in range(m)]
    return max(bounded(sum((a[i][k]*e_col[k]+e[i][k]*a_col[k]+
                            e[i][k]*e_col[k] for k in range(m)), F(0))/d[i])
               for i in range(n))


def expanded_margin(d, y, tau, b, leaves, eta, expansion):
    """Positive relative H-margin for the expanded box; zero if inconclusive."""
    d, y, tau, b = normalize(d, y, tau, b)
    eta = exact_work(eta)
    if not verify_margin(d, y, tau, b, leaves, eta):
        return F(0)
    try:
        return max(F(0), bounded(1-tau+eta-expansion_debt(d, y, expansion)))
    except ArithmeticError:
        return F(0)
