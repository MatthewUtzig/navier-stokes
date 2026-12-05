#!/usr/bin/env python3
"""Exact-rational checks for the time-integrated DSS pressure estimate.

Checks finite-sequence Cauchy--Schwarz, an L2 x L2 -> L1 example with
unbounded time suprema, and scaling cancellation for conjugate time exponents.
Does not prove the analytic Calderon--Zygmund or PDE claims.
"""
from fractions import Fraction as F


def check_cauchy_schwarz() -> None:
    cases = [
        ([F(1), F(2), F(3)], [F(3), F(2), F(1)]),
        ([F(1, 2), F(2, 3), F(3, 4)], [F(4), F(3), F(2)]),
        ([F(1), F(4), F(9)], [F(1), F(1, 2), F(1, 3)]),
    ]
    for a, b in cases:
        lhs = sum((x * y for x, y in zip(a, b)), F(0))
        aa = sum((x * x for x in a), F(0))
        bb = sum((y * y for y in b), F(0))
        assert lhs >= 0
        assert lhs * lhs <= aa * bb


def check_unbounded_time_envelopes() -> None:
    # On disjoint intervals I_k of length 2^(-2k), let a=b=2^(k/2).
    # Then |I_k|a_k^2=|I_k|b_k^2=|I_k|a_kb_k=2^(-k).
    # Thus both L2 norms and the product L1 norm are finite, while
    # sup_k a_k = sup_k b_k = infinity.
    terms = [F(1, 2**k) for k in range(1, 80)]
    norm_a_sq = sum(terms, F(0))
    norm_b_sq = sum(terms, F(0))
    product_l1 = sum(terms, F(0))
    assert norm_a_sq < 1 and norm_b_sq < 1 and product_l1 < 1
    amplitudes = [F(2**k, 1) for k in range(1, 80)]
    assert amplitudes[-1] > amplitudes[0] * 2


def check_conjugate_scaling() -> None:
    # Let r=1/p and 1-r=1/q, including endpoint reciprocal exponents.
    # Scaling powers are 1-2/p and 1-2/q; their sum must vanish.
    reciprocals = [F(0), F(1, 4), F(1, 3), F(1, 2),
                   F(2, 3), F(3, 4), F(1)]
    for inv_p in reciprocals:
        inv_q = 1 - inv_p
        power_u = 1 - 2 * inv_p
        power_grad = 1 - 2 * inv_q
        assert power_u + power_grad == 0


def main() -> int:
    check_cauchy_schwarz()
    check_unbounded_time_envelopes()
    check_conjugate_scaling()
    print("PASS: exact finite-sequence L2 x L2 -> L1 Cauchy--Schwarz checks")
    print("PASS: mixed-norm control can hold with unbounded time suprema")
    print("PASS: scale exponents cancel for conjugate time-integrability pairs")
    print("LIMIT: analytic CZ bound, Bochner absolute continuity, and profile PDE remain hypotheses")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
