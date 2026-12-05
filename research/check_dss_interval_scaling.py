#!/usr/bin/env python3
"""Exact rational checks for DSS local-norm and Serrin scaling exponents."""

from fractions import Fraction


def amplitude_exponent(p: int) -> Fraction:
    """alpha_p in ||u(t)||_Lp >= c (T-t)^(-alpha_p)."""
    if p <= 3:
        raise ValueError("finite Serrin exponent requires p > 3")
    return Fraction(1, 2) - Fraction(3, 2 * p)


def critical_time_exponent(p: int) -> Fraction:
    return 1 / amplitude_exponent(p)


def main() -> None:
    # p=3 is scale-critical with alpha=0 and q=infinity; no divergence
    # follows from this argument at that endpoint.
    assert Fraction(1, 2) - Fraction(3, 6) == 0

    for p in (4, 5, 6, 8, 12, 24):
        alpha = amplitude_exponent(p)
        q = critical_time_exponent(p)
        assert alpha > 0
        assert q * alpha == 1
        assert Fraction(2, 1) / q + Fraction(3, p) == 1
        print(f"p={p}: alpha={alpha}, q={q}, criticality=1")

    # The p=infinity, q=2 scaling endpoint is recorded separately.
    alpha_inf = Fraction(1, 2)
    q_inf = Fraction(2, 1)
    assert q_inf * alpha_inf == 1
    assert Fraction(2, 1) / q_inf == 1
    print(f"p=infinity: alpha={alpha_inf}, q={q_inf}, criticality=1")

    # The time Jacobian dt = mu ds makes every critical band contribution
    # scale as mu^(-1) * dt = ds.
    assert 4 * amplitude_exponent(6) == 1
    assert 2 * alpha_inf == 1
    print("critical band-integrand exponents: verified")


if __name__ == "__main__":
    main()
