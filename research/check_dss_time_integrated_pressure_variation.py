#!/usr/bin/env python3
"""Exact-rational checks for the time-integrated DSS pressure estimate.

Checks finite-sequence Cauchy--Schwarz, an L2 x L2 -> L1 example with
unbounded time suprema, physical mixed-norm scaling, periodic profile phase-shift
invariance, and similarity-time Jacobian exponents. Does not prove the analytic
Calderon--Zygmund or PDE claims.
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


def check_physical_conjugate_scaling() -> None:
    # These are physical-field exponents for u and grad(u), not profile W.
    reciprocals = [F(0), F(1, 4), F(1, 3), F(1, 2),
                   F(2, 3), F(3, 4), F(1)]
    for inv_a in reciprocals:
        inv_b = 1 - inv_a
        power_velocity = 1 - 2 * inv_a
        power_gradient_l3 = 1 - 2 * inv_b
        assert power_velocity + power_gradient_l3 == 0


def check_profile_period_shift_invariance() -> None:
    # A physical dilation shifts similarity time. Full-period profile norms
    # are invariant under this shift; cyclic shifts model exact period shifts.
    samples = [
        [F(1), F(3, 2), F(2), F(5, 2)],
        [F(0), F(1, 3), F(7, 4), F(2, 3), F(4)],
    ]
    for values in samples:
        base_max = max(values)
        for shift in range(len(values)):
            shifted = values[shift:] + values[:shift]
            assert max(shifted) == base_max
            for power in (1, 2, 3, 4):
                assert sum(v**power for v in shifted) == sum(
                    v**power for v in values
                )


def check_similarity_time_jacobian() -> None:
    # ||grad_x p||_3 has tau exponent -1 and dt contributes tau^+1.
    assert F(-1) + F(1) == 0
    # ||u||_infinity and ||grad_x u||_3 each have tau exponent -1/2.
    assert F(-1, 2) + F(-1, 2) + F(1) == 0
    # The physical time-integral weight is exp((a/2 - 1)s).
    for exponent in (1, 2, 3, 4, 6):
        weight = F(exponent, 2) - 1
        assert weight == F(exponent - 2, 2)
    assert F(2, 2) - 1 == 0


def main() -> int:
    check_cauchy_schwarz()
    check_unbounded_time_envelopes()
    check_physical_conjugate_scaling()
    check_profile_period_shift_invariance()
    check_similarity_time_jacobian()
    print("PASS: exact finite-sequence L2 x L2 -> L1 Cauchy--Schwarz checks")
    print("PASS: mixed-norm control can hold with unbounded time suprema")
    print("PASS: physical mixed-norm scaling cancels for conjugate exponents")
    print("PASS: full-period profile norms are invariant under phase shifts")
    print("PASS: pressure-gradient and time-Jacobian exponents cancel")
    print("LIMIT: analytic CZ bound, Bochner absolute continuity, and profile PDE remain hypotheses")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
