"""Exact-rational algebra checks for the finite-energy exterior-pressure lemma.

This checks kernel angular constants and scaling arithmetic only.  The
analytic kernel representation and PDE estimates are proved in the
companion Markdown note.
"""
from fractions import Fraction


def gradient_angular_factor(a: Fraction) -> Fraction:
    return 9 - 18 * a + 45 * a * a


def main() -> None:
    for k in range(101):
        a = Fraction(k, 100)
        g = gradient_angular_factor(a)
        # Exact factorization of 36 - (9 - 18a + 45a^2).
        assert 36 - g == 9 * (1 - a) * (5 * a + 3)
        assert 0 <= g <= 36
        # The pressure angular factor is 3a - 1 on [0, 1].
        assert -1 <= 3 * a - 1 <= 2

    # Both rank-one kernel bounds attain their angular maximum at a=1.
    assert gradient_angular_factor(Fraction(1)) == 36
    assert 3 * Fraction(1) - 1 == 2

    # A half-radius interior core has distance R/2 from the exterior source.
    half = Fraction(1, 2)
    assert (1 - half) ** -3 == 8
    assert (1 - half) ** -4 == 16

    # Exact algebra for the local pressure-flux prefactor:
    # (24/sqrt(6))^2 = (4*sqrt(6))^2 = 96; both carry the same 1/sqrt(pi).
    assert Fraction(24 * 24, 6) == Fraction(4 * 4 * 6, 1)

    # For tau=1/4, tau^(3/2)=tau*sqrt(tau)=1/8.
    tau = Fraction(1, 4)
    assert tau * Fraction(1, 2) == Fraction(1, 8)

    print("PASS: exact angular bounds, sharp endpoints, separation powers, flux coefficient, and similarity scaling")


if __name__ == "__main__":
    main()
