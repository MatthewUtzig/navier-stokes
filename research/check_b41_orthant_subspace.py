#!/usr/bin/env python3
"""Exact sign-orthant certificate for the symmetric projected interval box."""
from fractions import Fraction as F
from itertools import product
from check_b41_interval_positive_subspace import projection_data, positive_pivots


def certify_orthants(diagonal, basis, columns, max_patterns=256):
    """Certify the symmetric projected-box relaxation, without Young weights.

    Returns (number of LDL checks, minimum LDL pivot). The pivot is not
    an eigenvalue bound. Exceeding the pattern cap or any failed SPD test
    is inconclusive for the original (possibly correlated) intervals.
    """
    if type(max_patterns) is not int or max_patterns < 1:
        raise ValueError("invalid pattern cap")
    G, R = projection_data(diagonal, basis, columns)
    k = len(G)
    B = [[sum((row[i]*row[j] for row in R), F(0))
          for j in range(k)] for i in range(k)]
    if all(G[i][j] == 0 for i in range(k) for j in range(i)):
        # G commutes with all sign matrices; all cases are congruent.
        H = [[G[i][j]-B[i][j] for j in range(k)] for i in range(k)]
        return 1, min(positive_pivots(H))
    # Flipping every sign in a connected component of the off-diagonal
    # support of B does not change S B S. Fix one sign per component.
    seen = set()
    free = []
    for root in range(k):
        if root in seen:
            continue
        seen.add(root)
        stack = [root]
        while stack:
            i = stack.pop()
            for j in range(k):
                if j not in seen and B[i][j] != 0:
                    seen.add(j)
                    stack.append(j)
                    free.append(j)
    count = 1 << len(free)
    if count > max_patterns:
        raise ValueError("orthant pattern cap exceeded; no certificate")
    minimum = None
    for signs in product((-1, 1), repeat=len(free)):
        s = [1]*k
        for i, sign in zip(free, signs):
            s[i] = sign
        H = [[G[i][j]-s[i]*s[j]*B[i][j] for j in range(k)]
             for i in range(k)]
        p = min(positive_pivots(H))
        minimum = p if minimum is None else min(minimum, p)
    return count, minimum


if __name__ == "__main__":
    count, pivot = certify_orthants([1,100], [[1,0],[0,1]],
                                    [[["3/5","3/5"],[6,6]]])
    print("orthant LDL checks:", count, "minimum pivot:", pivot)
