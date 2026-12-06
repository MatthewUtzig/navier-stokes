#!/usr/bin/env python3
"""Scaling checks for the NS-07-S13 physical energy-forcing norm."""
import math


def physical_budget(L: float, rp: float, r0: float, B: float, D: float, Cminus: float):
    a = 1.0 + math.log(rp / r0)
    # L1_t L2_x generator forcing plus L2_t H^-1_x stress/viscosity forcing.
    l1_l2 = math.sqrt(L) * (2.0 * B / rp + D * (a + 0.5) / (rp * rp))
    l2_hm1 = math.sqrt(L) * Cminus / rp
    return l1_l2, l2_hm1


def main() -> None:
    L, r0, B, D, Cminus = 2.5, 1.0, 3.0, 4.0, 5.0
    budgets = [physical_budget(L, rp, r0, B, D, Cminus) for rp in (10, 100, 1000, 10000)]
    assert all(budgets[i + 1][0] < budgets[i][0] for i in range(len(budgets) - 1))
    assert all(budgets[i + 1][1] < budgets[i][1] for i in range(len(budgets) - 1))

    # Homogeneous H^-1 scaling in d=3: a F(x/lambda) has norm
    # |a| lambda^(3/2+1); for a=tau^(-3/2), lambda=sqrt(tau), exponent=-1/4.
    for tau in (1e-2, 1e-4, 1e-8):
        factor = tau ** (-1.5) * tau ** (2.5 / 2.0)
        assert math.isclose(factor, tau ** (-0.25), rel_tol=2e-14)

    # L2_x scaling of the same physical forcing is tau^(-3/4).
    for tau in (1e-2, 1e-4, 1e-8):
        factor = tau ** (-1.5) * tau ** (1.5 / 2.0)
        assert math.isclose(factor, tau ** (-0.75), rel_tol=2e-14)

    # dt=tau ds gives the tau^(1/4) and tau^(1/2) weights in the two norms.
    for tau in (1e-2, 1e-4, 1e-8):
        assert math.isclose(tau * tau ** (-0.75), tau ** 0.25, rel_tol=2e-14)
        assert math.isclose(tau * tau ** (-0.5), tau ** 0.5, rel_tol=2e-14)

    print("PASS: physical L1_t L2_x generator forcing tends to zero")
    print("PASS: physical L2_t H^-1_x stress/viscosity forcing tends to zero")
    print("PASS: 3D homogeneous H^-1 and L2 scaling exponents")
    print("PASS: dt=tau ds weights")
    print("SCOPE: scaling only; no nonlinear shadowing or exact solution is proved")


if __name__ == "__main__":
    main()
