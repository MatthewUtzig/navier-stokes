#!/usr/bin/env python3
"""Exact-rational scaling checks for the moving-shell L3 flux bound."""
from fractions import Fraction as F


def main() -> None:
    K = F(3, 2)
    C_filter = F(5, 7)
    delta = F(2, 5)

    tau_1 = F(1, 16)
    tau_2 = tau_1 / 64
    r_1 = F(1, 4)
    r_2 = F(1, 32)
    assert r_1**2 == tau_1 and r_2**2 == tau_2

    ell_1, ell_2 = r_1 / K, r_2 / K
    flux_prefactor_1 = tau_1 / ell_1
    flux_prefactor_2 = tau_2 / ell_2
    assert flux_prefactor_1 == K * r_1
    assert flux_prefactor_2 == K * r_2
    assert flux_prefactor_2 / flux_prefactor_1 == F(1, 8)

    # Persistent |Phi_K| >= delta forces ||u||_3^3 >= delta/(C K sqrt(tau)).
    lower_cube_1 = delta / (C_filter * K * r_1)
    lower_cube_2 = delta / (C_filter * K * r_2)
    assert lower_cube_2 / lower_cube_1 == 8
    # The L3 lower bound itself doubles when tau is divided by 64.
    assert 2**3 == lower_cube_2 / lower_cube_1

    print("PASS: tau/ell = K*sqrt(tau)")
    print("PASS: the flux upper-bound prefactor falls by 8 when tau falls by 64")
    print("PASS: persistent transfer forces the L3 lower bound to double under the same scaling")
    print("SCOPE: exact scaling regression only; the commutator estimate is proved analytically")


if __name__ == "__main__":
    main()
