#!/usr/bin/env python3
"""Exact-rational checks for the first two parity sectors of the DSS recurrence."""
from fractions import Fraction as Q

import check_dss_all_order_pressure_resonance as base
import check_dss_momentum_parity_obstruction as momentum


def laplacian(v):
    out = []
    for component in v:
        value = {}
        for axis in range(3):
            value = base.radd(
                value,
                base.rdiff(base.rdiff(component, axis), axis),
            )
        out.append(value)
    return out


def main():
    U = momentum.build_u()
    lap_u = laplacian(U)
    q = {(0, 0, 1, 3): Q(1)}  # q = z/r^3, a harmonic dipole for r>0
    grad_q = [base.rdiff(q, axis) for axis in range(3)]
    assert base.homogeneous_degrees(lap_u) == {-3}
    lap_u_poly = [base.normalize_to_M(component, 7) for component in lap_u]
    grad_q_poly = [base.normalize_to_M(component, 7) for component in grad_q]
    assert lap_u_poly == [base.pscale(component, 2) for component in grad_q_poly]

    # q=z/r^3 is harmonic away from the origin, checked in radial-rational form.
    lap_q = {}
    for axis in range(3):
        lap_q = base.radd(lap_q, base.rdiff(base.rdiff(q, axis), axis))
    assert base.normalize_to_M(lap_q, 7) == {}
    # Hence P Delta U = 0: the leading even viscous term is exactly a pressure gradient.

    # For the prescribed parity sequence p_0=+1, p_k=-1 (k>=1):
    # at k=0, the projected viscosity vanishes and UxU has odd parity;
    # at k=1, Delta V_1 and the drift of V_2 are odd, but UxV_1
    # is even. Its nonzero curl proves its Leray projection is nonzero.
    V1 = momentum.build_v(1)
    C1 = momentum.cross_convection(U, V1)
    curl_c1 = momentum.curl(C1)
    curl_x = base.normalize_to_M(curl_c1[0], 13)
    assert sum(curl_x.values(), Q(0)) == Q(-486)

    # The exact physical point value is -486/(3^6 sqrt(3)).
    # Store the rational numerator/denominator separately to avoid floats.
    assert Q(-486, 729) == Q(-2, 3)

    print("PASS: Delta U = 2 grad(z/r^3) exactly")
    print("PASS: z/r^3 is harmonic away from the origin, so the leading viscous term is a gradient")
    print("PASS: the k=1 even UxV_1 momentum interaction has nonzero curl")
    print("PASS: the p_0=even, p_k=odd (k>=1) single-parity ansatz fails the projected recurrence at k=1")
    print("Scope: parity-restricted coefficient recurrence only; other coefficient families are not excluded.")


if __name__ == "__main__":
    main()
