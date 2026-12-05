"""Square-root-free weighted B.41 index enclosure; reference diagnostic."""
from b41_descartes_index import (
    rat, add, gram_shift_intervals, coeff_intervals, upper_nonnegative_roots,
)
from b41_interval_schur_inertia import _bound


def weighted_shift_intervals(diagonal, box, weights, tau):
    """Enclose tau*diag(1/w_upper)-Z^T D^-1 Z on active columns."""
    tau = rat(tau)
    # Validate the complete original box, including zero-weight columns.
    C0 = gram_shift_intervals(diagonal, box, tau)
    m = len(C0)
    if len(weights) != m:
        raise ValueError("weight count must match columns")
    upper = []
    for pair in weights:
        if len(pair) != 2:
            raise ValueError("weight interval needs two endpoints")
        lo, hi = map(rat, pair)
        if lo < 0 or hi < lo:
            raise ValueError("nonnegative ordered weight interval required")
        upper.append(hi)
    active = [j for j in range(m) if upper[j] > 0]
    C = [[C0[j][k] for k in active] for j in active]
    for i, j in enumerate(active):
        delta = tau * (1/upper[j] - 1)
        C[i][i] = add(C[i][i], (delta, delta))
    return C, active


def certify_weighted(diagonal, box, weights, b, tau):
    """For H >= D-Z diag(w) Z^T, w in nonnegative interval box.

    On success every realization has a (possibly varying) n-b dimensional
    subspace on which H > (1-tau) D in the quadratic form sense.
    Zero eigenvalues of the shifted matrix count as bad.
    """
    if type(b) is not int or not 0 <= b < len(diagonal):
        raise ValueError("invalid index")
    C, active = weighted_shift_intervals(diagonal, box, weights, tau)
    raw = upper_nonnegative_roots(coeff_intervals(C))
    result = _bound(C)
    result["schur_bad_upper"] = result["bad_index_upper"]
    result["direct_bad_upper"] = raw
    result["bad_index_upper"] = min(raw, result["bad_index_upper"])
    result["active_columns"] = active
    result["pass"] = result["bad_index_upper"] <= b
    return result
