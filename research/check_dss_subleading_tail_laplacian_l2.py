#!/usr/bin/env python3
"""Exact-rational radial integrability checks for the DSS Laplacian bridge.

This checks only decay exponents. It does not prove the annular rigidity
theorem, the canonical-pressure estimate, or the profile-equation identity.
"""
from fractions import Fraction as F


def radial_integrand_exponent(decay: F, dimension: int = 3) -> F:
    """Exponent in r^(d-1) |f(r)|^2 when |f(r)| = O(r^-decay)."""
    return F(dimension - 1) - 2 * decay


def l2_tail_integrable(decay: F, dimension: int = 3) -> bool:
    """The radial tail integral converges iff the integrand power is < -1."""
    return radial_integrand_exponent(decay, dimension) < -1


def main() -> None:
    # The leading r^-1 velocity is not in L2 in three dimensions.
    assert radial_integrand_exponent(F(1)) == F(0)
    assert not l2_tail_integrable(F(1))

    # Its first and second derivatives, and its quadratic self-interaction,
    # have square-integrable tails.
    assert radial_integrand_exponent(F(2)) == F(-2)
    assert l2_tail_integrable(F(2))
    assert radial_integrand_exponent(F(3)) == F(-4)
    assert l2_tail_integrable(F(3))

    # V, partial_s V, and L V have decay r^(-1-delta).
    # The strict threshold is delta > 1/2; equality is logarithmically
    # divergent and must not be included.
    delta_boundary = F(1, 2)
    assert radial_integrand_exponent(1 + delta_boundary) == F(-1)
    assert not l2_tail_integrable(1 + delta_boundary)

    for delta in (F(3, 5), F(1), F(3, 2), F(2)):
        assert delta > F(1, 2)
        assert l2_tail_integrable(1 + delta)  # V, partial_s V, L V
        assert l2_tail_integrable(2 + delta)  # grad V

    # grad a = O(r^-2), Delta a = O(r^-3), a.grad a = O(r^-3).
    assert l2_tail_integrable(F(2))
    assert l2_tail_integrable(F(3))

    # The first-derivative remainder bound alone is stronger than needed
    # for grad V in L2; the time derivative and drift terms set delta > 1/2.
    assert l2_tail_integrable(F(2) + F(1, 2))
    assert not l2_tail_integrable(F(1) + F(1, 2))

    print("PASS: r^-1 leading velocity is not generally in L2")
    print("PASS: grad a, Delta a, and a.grad a have L2 tails")
    print("PASS: V, partial_s V, and L V require delta > 1/2")
    print("PASS: grad V is L2 for the stated delta range")
    print("NOTE: exact radial exponent arithmetic only; see the analytic note")


if __name__ == "__main__":
    main()
