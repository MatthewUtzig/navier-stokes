"""Exact-rational scaling checks for the solenoidal cutoff H^-1 residual.

This checks dimensional powers only; it does not prove the tail, Bogovskii,
Sobolev, or PDE estimates.
"""
from fractions import Fraction as Q


def main() -> None:
    # A 1/r velocity tail on an R^3 annulus has L^4 size R^(-1/4).
    assert Q(-1) + Q(3, 4) == Q(-1, 4)

    # B_R(y)=R^-1 b_R(y/R): its L^4 norm has the same R^(-1/4) scale.
    assert Q(-1) + Q(3, 4) == Q(-1, 4)

    # Products of two L^4 annular fields are L^2 with scale R^(-1/2).
    assert Q(-1, 4) + Q(-1, 4) == Q(-1, 2)

    # The 1/r tail gives ||W tensor W||_L2(|y|>R) = O(R^(-1/2)).
    assert Q(-2) + Q(3, 2) == Q(-1, 2)

    # A 1/r^2 derivative tail and the cutoff-gradient term are L2 O(R^-1/2).
    assert Q(-2) + Q(3, 2) == Q(-1, 2)
    assert Q(-1) + Q(-1) + Q(3, 2) == Q(-1, 2)

    # grad B_R has R^-2 pointwise scaling and annular L2 volume R^(3/2).
    assert Q(-2) + Q(3, 2) == Q(-1, 2)

    # The divergence correction has the same R^-1 scale as grad chi_R W.
    assert Q(-2) + Q(1) == Q(-1)

    print("PASS: annular L4, stress L2, and H^-1 residual exponents")
    print("PASS: viscous gradient residual and divergence-correction scaling")


if __name__ == "__main__":
    main()
