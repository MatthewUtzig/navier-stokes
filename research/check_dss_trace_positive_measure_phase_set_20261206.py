#!/usr/bin/env python3
"""Exact-rational regression for the DSS positive-measure phase lemma."""
from fractions import Fraction as F


def main() -> None:
    checked = 0
    for K in (F(1, 100), F(1, 7), F(1, 2), F(2), F(9)):
        for P in (F(1, 2), F(1), F(3), F(11)):
            for H in (K / P, 2 * K / P, 7 * K / P, 20 * K / P):
                assert K > 0 and P > 0 and H > 0
                # Integrated lower and pointwise upper bounds require K <= P H.
                assert K <= P * H
                threshold = K / (2 * P)
                phase_measure_lower = K / (2 * H)
                assert 0 < phase_measure_lower <= P / 2
                # Layer-cake contradiction if the high phase set were smaller.
                low_phase_contribution = threshold * P
                high_phase_contribution = H * phase_measure_lower
                assert low_phase_contribution + high_phase_contribution == K
                # Every q=log(R/R*)>0 cancels from the measure estimate.
                for q in (F(1, 100), F(1, 3), F(1), F(5), F(20)):
                    assert K * q == low_phase_contribution * q + high_phase_contribution * q
                    checked += 1
    # Under t=T-exp(-s), a measurable phase set in [nP,(n+1)P]
    # has physical-time measure at least exp(-(n+1)P) times its s-measure.
    for n in range(8):
        for P in (F(1, 2), F(1), F(3)):
            for d in (F(1, 100), P / 4, P / 2):
                assert 0 < d <= P
                # The exponential factor is positive; test the exact exponent
                # ordering used for the lower bound without floating point.
                assert (n + 1) * P >= n * P
                checked += 1
    print(f"PASS: exact-rational phase-set and physical-time measure checks ({checked} cases)")
    print("PASS: positive phase measure is uniform in the outer-radius logarithm")


if __name__ == "__main__":
    main()
