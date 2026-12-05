#!/usr/bin/env python3
"""Exact-rational scaling checks for DSS L3-tail transfer.

This checks exponent bookkeeping and elementary inequalities only. The
Sobolev embedding, phase-tail theorem, DSS profile, and stability estimate
remain analytical hypotheses/proofs in the accompanying Markdown note.
"""
from fractions import Fraction as Q


def check_similarity_h1_scaling() -> int:
    # Physical H1 error: (1-t)^(kappa-1/4).
    # Rescaled H1 error multiplies by (1-t)^(1/4), giving (1-t)^kappa.
    cases = 0
    for kappa in (Q(1, 16), Q(1, 12), Q(1, 8), Q(3, 16), Q(1, 5), Q(1, 4)):
        for s in (Q(1), Q(2), Q(5), Q(10), Q(20)):
            physical_exponent = kappa - Q(1, 4)
            rescale_exponent = physical_exponent + Q(1, 4)
            assert rescale_exponent == kappa
            assert kappa * s > 0
            cases += 1
    return cases


def check_annular_holder_exponent() -> int:
    # |A_n|^(1/6) contributes exp(n/2); stability contributes exp(-kappa*s).
    # With s >= n/kappa, the combined exponent is at most -n/2.
    cases = 0
    for kappa in (Q(1, 16), Q(1, 8), Q(3, 16), Q(1, 5), Q(1, 4)):
        for n in (1, 2, 3, 5, 8, 13, 21, 34):
            s = Q(n, 1) / kappa
            exponent = Q(n, 2) - kappa * s
            assert exponent == -Q(n, 2)
            cases += 1
    return cases


def check_logarithmic_time_relation() -> int:
    # s=n/kappa+delta, 0<=delta<P, gives n=kappa*log(1/(1-t))-kappa*delta.
    cases = 0
    for kappa in (Q(1, 16), Q(1, 8), Q(3, 16), Q(1, 5), Q(1, 4)):
        for period in (Q(1, 3), Q(1, 2), Q(1), Q(3, 2)):
            for n in (1, 2, 5, 10, 20):
                delta = period / 2
                s = Q(n, 1) / kappa + delta
                recovered_n = kappa * s - kappa * delta
                assert recovered_n == n
                assert Q(n, 1) / kappa <= s < Q(n, 1) / kappa + period
                cases += 1
    return cases


def check_critical_l3_scaling() -> int:
    # u(x)=lambda*U(lambda*x): lambda^3 from |u|^3 and lambda^-3 from dx.
    cases = 0
    for lam in (Q(1, 2), Q(2, 3), Q(1), Q(3, 2), Q(2), Q(5)):
        velocity_factor = lam**3
        volume_factor = lam**-3
        assert velocity_factor * volume_factor == 1
        cases += 1
    return cases


def check_cube_error_bound() -> int:
    # For x,e >= 0, max(x-e,0)^3 >= x^3 - 3*x^2*e.
    cases = 0
    for x in (Q(1, 10), Q(1, 2), Q(1), Q(3, 2), Q(2), Q(5)):
        for e in (Q(0), Q(1, 100), Q(1, 10), x / 2, x, 2 * x):
            lhs = max(x - e, Q(0)) ** 3
            rhs = x**3 - 3 * x**2 * e
            assert lhs >= rhs
            cases += 1
    return cases


def main() -> None:
    h1 = check_similarity_h1_scaling()
    annular = check_annular_holder_exponent()
    time = check_logarithmic_time_relation()
    critical = check_critical_l3_scaling()
    cube = check_cube_error_bound()
    print("DSS critical-L3 transfer: exact-rational scaling checks passed")
    print(f"similarity H1 scaling cases: {h1}")
    print(f"annular Holder exponent cases: {annular}")
    print(f"logarithmic time relation cases: {time}")
    print(f"critical L3 scaling cases: {critical}")
    print(f"cube error inequality cases: {cube}")


if __name__ == "__main__":
    main()
