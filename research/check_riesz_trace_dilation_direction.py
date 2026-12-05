#!/usr/bin/env python3
"""Exact-rational regression for the far-field Riesz-trace dilation direction."""
from fractions import Fraction


def far_field_tail_bound(C: Fraction, rho: Fraction, lam: Fraction, first_n: int) -> Fraction:
    """Bound sum_{n=first_n}^infty C*lam**n/rho, for 0<lam<1."""
    assert C >= 0 and rho > 0 and 0 < lam < 1 and first_n >= 0
    return C * lam**first_n / (rho * (1 - lam))


def wrong_direction_partial_sum(rho: Fraction, lam: Fraction, N: int) -> Fraction:
    """Sum_{n=0}^N 1/(rho*lam**n); this grows for 0<lam<1."""
    assert rho > 0 and 0 < lam < 1 and N >= 0
    return sum((1 / (rho * lam**n) for n in range(N + 1)), Fraction(0))


def main() -> None:
    cases = [
        (Fraction(3, 2), Fraction(7, 3), Fraction(1, 2)),
        (Fraction(5, 7), Fraction(11, 4), Fraction(2, 3)),
        (Fraction(9, 5), Fraction(13, 2), Fraction(3, 4)),
        (Fraction(1), Fraction(5), Fraction(9, 10)),
    ]
    checks = 0
    for C, rho, lam in cases:
        # The exact infinite sum from n=1 is C*lam/(rho*(1-lam)).
        exact = C * lam / (rho * (1 - lam))
        partial = sum((C * lam**n / rho for n in range(1, 40)), Fraction(0))
        remainder = far_field_tail_bound(C, rho, lam, 40)
        assert partial <= exact
        assert exact - partial == remainder
        checks += 3

        # Every finite tail beginning at M+1 is bounded by the exact tail.
        for M in range(5):
            finite = sum((C * lam**n / rho for n in range(M + 1, M + 12)), Fraction(0))
            assert finite <= far_field_tail_bound(C, rho, lam, M + 1)
            checks += 1

        # Wrong orientation is not summable: partial sums strictly increase,
        # and already exceed the first term after adding any further term.
        wrong = [wrong_direction_partial_sum(rho, lam, N) for N in range(6)]
        assert all(wrong[i + 1] > wrong[i] for i in range(5))
        assert wrong[-1] > Fraction(1, rho)
        checks += 2

    print(f"PASS: {checks} exact-rational dilation-direction checks")


if __name__ == "__main__":
    main()
