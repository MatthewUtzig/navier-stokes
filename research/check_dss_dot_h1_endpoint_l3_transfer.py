#!/usr/bin/env python3
"""Exact-rational scaling checks for the DSS dot-H1 to physical-L3 threshold.

This verifies exponents and the sharp kappa=1/4 transfer threshold only.
It is not a Navier-Stokes solver or a PDE counterexample.
"""
from fractions import Fraction


def v_exponent(p: int, beta: Fraction) -> Fraction:
    # v_s(y) = eps * tau^(-1/4) * lambda^(3/2) * phi(lambda*y),
    # lambda = tau^beta. In d=3, ||v||_p has exponent
    # -1/4 + beta*(3/2 - 3/p).
    return Fraction(-1, 4) + beta * (
        Fraction(3, 2) - Fraction(3, p)
    )


def check_scaling(kappa: Fraction) -> None:
    beta = kappa + Fraction(1, 4)
    assert beta > 0

    # Similarity-space norms.
    assert v_exponent(2, beta) == Fraction(-1, 4)
    assert v_exponent(3, beta) == kappa / 2 - Fraction(1, 8)
    assert v_exponent(6, beta) == kappa
    grad_v_l2 = Fraction(-1, 4) + beta
    assert grad_v_l2 == kappa

    # Physical rescaling e(x)=tau^(-1/2)*v(x/sqrt(tau)).
    physical_l2 = Fraction(1, 4) + v_exponent(2, beta)
    physical_l3 = v_exponent(3, beta)  # L3 is scale invariant.
    physical_grad_l2 = Fraction(-1, 4) + grad_v_l2
    assert physical_l2 == 0
    assert physical_l3 == kappa / 2 - Fraction(1, 8)
    assert physical_grad_l2 == kappa - Fraction(1, 4)

    # Physical support radius is sqrt(tau)/lambda.
    physical_radius = Fraction(1, 2) - beta
    assert physical_radius == Fraction(1, 4) - kappa

    # The GN envelope has exactly the same L3 exponent:
    # ||e||_3 <= C ||e||_2^(1/2) ||grad_x e||_2^(1/2).
    gn_exponent = physical_l2 / 2 + physical_grad_l2 / 2
    assert gn_exponent == physical_l3


def check_sharp_threshold() -> None:
    samples = (
        Fraction(1, 16),
        Fraction(1, 8),
        Fraction(3, 16),
        Fraction(1, 4),
        Fraction(5, 16),
    )
    for kappa in samples:
        check_scaling(kappa)

    for kappa in samples[:3]:
        assert kappa < Fraction(1, 4)
        assert kappa / 2 - Fraction(1, 8) < 0
        assert Fraction(1, 4) - kappa > 0

    assert Fraction(1, 4) / 2 - Fraction(1, 8) == 0


def main() -> None:
    check_sharp_threshold()
    print("PASS: exact similarity and physical norm exponents")
    print("PASS: bounded physical L2 with decaying similarity dot-H1")
    print("PASS: physical L3 growth for every sampled kappa < 1/4")
    print("PASS: uniform L3 transfer threshold is sharp at kappa = 1/4")
    print("SCOPE: norm-level scaling only; no PDE solution is constructed")


if __name__ == "__main__":
    main()
