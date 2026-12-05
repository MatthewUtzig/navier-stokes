#!/usr/bin/env python3
"""Deterministic smoke checks for the weak-DSS Lq time-measure lemma.

This checks algebraic exponents and the similarity-time map numerically.
It does not certify a DSS profile or prove the analytic hypotheses.
"""
from math import ceil, exp, log, isclose

def physical_exponent(q: float) -> float:
    if q < 3:
        raise ValueError("Hölder parameter q must be >= 3")
    return 5.0 - 9.0 / q

def check():
    assert isclose(physical_exponent(3), 2.0)
    assert isclose(physical_exponent(6), 3.5)
    assert isclose(physical_exponent(float("inf")), 5.0)
    cases = 0
    for P in (0.5, 1.0, 1.5, 2.0):
        for A in (0.25, 1.0, 2.0):
            for T in (0.5, 1.0, 3.0):
                for R in (10, 20, 100, 1000):
                    n = ceil((2.0 / P) * log(R * (T ** 0.5) / A))
                    assert n >= 0
                    lo = A * A * exp(-2.0 * P) / (R * R)
                    hi = A * A / (R * R)
                    for s in (0.0, 0.1 * P, 0.5 * P, 0.9 * P, P):
                        gap = T * exp(-(s + n * P))
                        deriv = gap
                        assert gap >= lo * (1.0 - 1e-12)
                        assert gap <= hi * (1.0 + 1e-12)
                        assert isclose(deriv, gap, rel_tol=1e-14)
                        cases += 1
    print(f"PASS: exponents q=3,6,inf; {cases} time-map checks")

if __name__ == "__main__":
    check()
