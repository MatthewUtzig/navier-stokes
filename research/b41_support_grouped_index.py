"""Support-aware modular B.41 positive-index certificates.

Disjoint column groups may have overlapping row supports. Local covers
are combined by a weighted row load and an exact structural rank bound.
Conditional reference only; no upstream data, dispatch, or native build.
"""
from fractions import Fraction as F
from b41_adaptive_index_cover import normalize, rational, bounded, verify_cover, MAX_NODES


def _matching_bound(supports, budgets, n):
    """Maximum matching of constraint slots to permitted row coordinates."""
    slots = [support for support, budget in zip(supports, budgets)
             for _ in range(budget)]
    owner = [-1]*n

    def augment(slot, seen):
        for i in slots[slot]:
            if i not in seen:
                seen.add(i)
                if owner[i] == -1 or augment(owner[i], seen):
                    owner[i] = slot
                    return True
        return False

    return sum(augment(slot, set()) for slot in range(len(slots)))


def _prepare_groups(d, y, groups):
    """Validate the column partition and local receipt structure."""
    d, y, _, _ = normalize(d, y, 1, 0)
    n, m = len(d), len(y[0])
    if not isinstance(groups, (tuple, list)) or len(groups) > m:
        raise ValueError("invalid groups")
    used = set()
    supports, budgets, prepared = [], [], []
    loads = [F(0)]*n
    nodes = 0
    for group in groups:
        if type(group) is not dict or set(group) != {"columns", "tau", "bad", "leaves"}:
            raise ValueError("malformed group")
        cols = group["columns"]
        if not isinstance(cols, (tuple, list)) or not 1 <= len(cols) <= m:
            raise ValueError("invalid columns")
        for j in cols:
            if type(j) is not int or not 0 <= j < m or j in used:
                raise ValueError("invalid or duplicate column")
            used.add(j)
        support = tuple(i for i in range(n)
                        if any(y[i][j] != (0, 0) for j in cols))
        tau = rational(group["tau"])
        bad = group["bad"]
        leaves = group["leaves"]
        if type(bad) is not int or not 0 <= bad <= len(support):
            raise ValueError("invalid local bad index")
        if not 0 <= tau <= 1 or not isinstance(leaves, (tuple, list)):
            raise ValueError("invalid local threshold or cover")
        if tau == 0:
            if leaves or bad < min(len(support), len(cols)):
                return None
        else:
            if bad == len(support) or not 1 <= len(leaves) <= MAX_NODES:
                return None
            # A complete binary cover with L leaves has exactly 2L-1 nodes.
            nodes += 2*len(leaves)-1
            if nodes > MAX_NODES:
                return None
            prepared.append(([d[i] for i in support],
                             [[y[i][j] for j in cols] for i in support],
                             tau, bad, leaves))
            for i in support:
                loads[i] = bounded(loads[i]+tau)
        supports.append(support)
        budgets.append(bad)
    if used != set(range(m)):
        raise ValueError("column partition incomplete")
    return d, tuple(loads), tuple(supports), tuple(budgets), prepared


def grouped_load_receipt(d, y, groups):
    """Return verified row loads and constraint supports, or None.

    This does not yet establish a global positive margin or index budget.
    It is an intermediate receipt for composing the local inequalities.
    """
    data = _prepare_groups(d, y, groups)
    if data is None or not all(verify_cover(*p) for p in data[4]):
        return None
    return data[:4]


def verify_grouped_index(d, y, b, mu, groups):
    """Verify H >= D-YY^T has n-b directions strictly above mu D.

    Each group has exactly columns, tau, bad, leaves. Positive tau uses
    a complete local cover; zero tau uses a local kernel/rank bound.
    The row support is derived from the intervals, never trusted input.
    False means inconclusive; no global fixed positive basis is asserted.
    """
    n = len(d)
    if type(b) is not int or not 0 <= b < n:
        raise ValueError("invalid index budget")
    mu = rational(mu)
    if not 0 < mu < 1:
        raise ValueError("requested margin must be in (0,1)")
    data = _prepare_groups(d, y, groups)
    if data is None:
        return False
    _, loads, supports, budgets, prepared = data
    if max(loads) > 1-mu or _matching_bound(supports, budgets, n) > b:
        return False
    return all(verify_cover(*p) for p in prepared)
