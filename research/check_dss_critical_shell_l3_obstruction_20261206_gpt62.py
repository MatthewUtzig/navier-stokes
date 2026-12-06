#!/usr/bin/env python3
"""Exact-rational checks for the quantitative critical-shell L3 obstruction."""
from fractions import Fraction


def shell_error_coefficient(delta: Fraction, cg: Fraction,
                            ce: Fraction) -> Fraction:
    """Return the coefficient of pi*exp(-delta*k*L) in the shell error."""
    assert delta > 0 and cg >= 0 and ce >= 0
    return 12 * cg * cg * ce / delta


def geometric_error_sum_coefficient(delta: Fraction, cg: Fraction,
                                    ce: Fraction, q: Fraction,
                                    n: int) -> Fraction:
    """Return sum of shell-error coefficients/pi over n shells."""
    assert delta > 0 and cg >= 0 and ce >= 0 and 0 < q < 1 and n >= 0
    return shell_error_coefficient(delta, cg, ce) * sum(
        (q ** k for k in range(n)), Fraction(0))


def verify_reverse_triangle(samples: tuple[tuple[Fraction, Fraction], ...]) -> None:
    """Check (a-b)_+^3 >= a^3 - 3 a^2 b for nonnegative rationals."""
    for a, b in samples:
        assert a >= 0 and b >= 0
        lhs = max(a - b, Fraction(0)) ** 3
        rhs = a ** 3 - 3 * a ** 2 * b
        assert lhs >= rhs


def main() -> None:
    verify_reverse_triangle((
        (Fraction(0), Fraction(0)),
        (Fraction(1), Fraction(1, 10)),
        (Fraction(3, 2), Fraction(2, 3)),
        (Fraction(1, 4), Fraction(1, 2)),
        (Fraction(10), Fraction(100)),
    ))
    # The general delta estimate specializes exactly to 6*pi for delta=2.
    assert shell_error_coefficient(Fraction(2), Fraction(1), Fraction(1)) == 6
    # For delta=1/2, Cg=Ce=1 and q=1/4, the first 100 normalized
    # shell errors are bounded by (24)*(4/3) = 32.
    assert geometric_error_sum_coefficient(
        Fraction(1, 2), Fraction(1), Fraction(1), Fraction(1, 4), 100
    ) < 32
    # A=1/2 and B0/pi=1/100: pi<22/7 gives B0<11/350 < A/2.
    A = Fraction(1, 2)
    B0_over_pi = Fraction(1, 100)
    assert Fraction(22, 7) * B0_over_pi < A / 2
    print("PASS: general delta shell bound, delta=2 specialization, "
          "reverse-triangle inequality, and geometric error summability")


if __name__ == "__main__":
    main()
