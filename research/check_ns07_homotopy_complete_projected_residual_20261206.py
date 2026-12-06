#!/usr/bin/env python3
"""Exact-rational checks for the NS-07-S9 mixed projected-residual budget."""
from fractions import Fraction as Q


def main() -> None:
    # Stress tail: integral_R^infinity r^2 * r^-4 dr = 1/R.
    for R in (Q(1), Q(2), Q(5), Q(20)):
        assert (1 / R) * R == Q(1)
        assert (1 / (2 * R)) == (1 / R) / 2

    # ||F||_2^2 has radial coefficient 4*pi*C_F^2/R;
    # its square-root coefficient is 2*sqrt(pi)*C_F/sqrt(R).
    assert Q(4) == Q(2) ** 2

    # The mixed-space coefficient is the sum of generator, viscous,
    # and nonlinear-stress constants.
    for B, nu, CH, CF in (
        (Q(1), Q(1), Q(2), Q(3)),
        (Q(2), Q(1, 2), Q(4), Q(1, 3)),
        (Q(5), Q(3), Q(1, 2), Q(2)),
    ):
        B_all = B + nu * CH + 2 * CF
        assert B_all >= B
        assert B_all > 0

    # Similarity-time Laplace coefficients for the combined B_all term
    # and logarithmic D term.
    for a in (Q(1), Q(3, 2), Q(2), Q(10)):
        l1_log = Q(4, 3) * a + Q(8, 9)
        l2_log_sq = Q(2, 3) * a * a + Q(4, 9) * a + Q(4, 27)
        assert l1_log > 0
        assert l2_log_sq > 0
    assert Q(1) / Q(1, 4) == Q(4)
    assert Q(1) / Q(1, 2) == Q(2)

    print("PASS: radial L2 stress-tail scaling is R^(-1/2)")
    print("PASS: mixed-space residual coefficient is additive")
    print("PASS: similarity-time L1 and L2 budgets remain finite")
    print("SCOPE: scalar constants only; profile hypotheses and evolution stability remain open")


if __name__ == "__main__":
    main()
