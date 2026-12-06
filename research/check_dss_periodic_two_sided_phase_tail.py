#!/usr/bin/env python3
"""Exact algebraic regression for the periodic two-sided phase-tail lemma."""
from fractions import Fraction


def periodic_bound_constants(p: int, alpha: Fraction):
    assert p >= 1 and 0 < alpha <= 1
    # B^p <= max{Cmean E/P, (Cmod E L^(1/alpha))^(p alpha/(p alpha+1))}
    return Fraction(2**p), Fraction(p - 1) + 1 / alpha, Fraction(p) * alpha / (Fraction(p) * alpha + 1)


def one_sided_constants(p: int, alpha: Fraction):
    return Fraction(2 ** (p + 1)), Fraction(p) + 1 / alpha, Fraction(p) * alpha / (Fraction(p) * alpha + 1)


def main():
    cases = [(1, Fraction(1, 2)), (2, Fraction(1, 2)), (2, Fraction(1)), (3, Fraction(1, 3)), (4, Fraction(3, 4)), (6, Fraction(1))]
    for p, alpha in cases:
        cmean, cmod, exponent = periodic_bound_constants(p, alpha)
        old_mean, old_mod, old_exp = one_sided_constants(p, alpha)
        assert exponent == old_exp
        assert cmean * 2 == old_mean
        assert cmod + 1 == old_mod
        assert cmean > 0 and cmod > 0 and 0 < exponent < 1
        print(f"PASS p={p} alpha={alpha}: mean={cmean}, modulus_power_of_2={cmod}, E_exponent={exponent}")
    # Explicit p=2, alpha=1/2 vorticity case.
    assert periodic_bound_constants(2, Fraction(1, 2)) == (Fraction(4), Fraction(3), Fraction(1, 2))
    print("PASS all exact rational periodic two-sided constants")


if __name__ == "__main__":
    main()
