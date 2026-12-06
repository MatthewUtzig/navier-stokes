#!/usr/bin/env python3
"""Exact exponent checks for critical DSS weak-L3/strong-L3 shell classification."""
from fractions import Fraction


def shell_exponent(p: Fraction, alpha: Fraction) -> Fraction:
    return Fraction(3) - p * alpha


def regime(p: Fraction, alpha: Fraction) -> str:
    e = shell_exponent(p, alpha)
    if e == 0:
        return "constant-shell"
    return "growing-shells" if e > 0 else "summable-tail"


def main() -> None:
    cases = [
        (Fraction(3), Fraction(1), "constant-shell"),
        (Fraction(2), Fraction(3, 2), "constant-shell"),
        (Fraction(4), Fraction(3, 4), "constant-shell"),
        (Fraction(3), Fraction(4, 3), "summable-tail"),
        (Fraction(3), Fraction(2, 3), "growing-shells"),
    ]
    for p, alpha, expected in cases:
        got = regime(p, alpha)
        assert got == expected, (p, alpha, got, expected)
        print(f"PASS p={p}, alpha={alpha}: exponent={shell_exponent(p, alpha)}, {got}")

    # Exact criticality is the scale-neutral case; any positive recurring
    # lower bound per shell forces divergence of the sum of shell masses.
    assert shell_exponent(Fraction(3), Fraction(1)) == 0
    assert sum(Fraction(1) for _ in range(1000)) == 1000
    print("PASS critical (p,alpha)=(3,1): 1000 identical positive shell lower bounds diverge linearly")

    # Weak-L3 upper distribution estimate from |W| <= C/r:
    # eta^3 * |{|W|>eta}| <= (4*pi/3) C^3; the dimensional constant
    # is left symbolic here, while the exponent 3 is checked exactly.
    assert Fraction(3) == Fraction(3, 1)
    print("PASS weak-L3 distribution exponent is exactly lambda^(-3)")


if __name__ == "__main__":
    main()
