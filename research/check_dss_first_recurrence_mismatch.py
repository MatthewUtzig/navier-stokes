#!/usr/bin/env python3
"""Exact-rational test that the proposed V_1 mode misses the first recurrence."""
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
    V1 = momentum.build_v(1)

    # The first coefficient equation contains nu*Delta U. It is a pure
    # gradient, so it disappears under the Leray projection.
    q = {(0, 0, 1, 3): Q(1)}  # z/r^3
    lap_u = laplacian(U)
    grad_q = [base.rdiff(q, axis) for axis in range(3)]
    lap_u_poly = [base.normalize_to_M(component, 7) for component in lap_u]
    grad_q_poly = [base.normalize_to_M(component, 7) for component in grad_q]
    assert lap_u_poly == [base.pscale(component, 2) for component in grad_q_poly]
    lap_q = {}
    for axis in range(3):
        lap_q = base.radd(lap_q, base.rdiff(base.rdiff(q, axis), axis))
    assert base.normalize_to_M(lap_q, 7) == {}

    # The stationary/periodic first recurrence is
    # (d_s - 1) W_1 = nu Delta U - P((U.grad)U).
    # If W_1=a_1(s)V_1, then curl(P((U.grad)U)) must be proportional
    # to curl(V_1), regardless of the scalar amplitude a_1(s).
    N00 = momentum.directional(U, U)
    curl_n = momentum.curl(N00)
    curl_v1 = momentum.curl(V1)
    assert base.homogeneous_degrees(N00) == {-3}
    assert base.homogeneous_degrees(curl_n) == {-4}
    assert base.homogeneous_degrees(V1) == {-3}
    assert base.homogeneous_degrees(curl_v1) == {-4}

    # Common denominator r^10. The x-component of curl(N00) contains
    # 12*x^4*y*z, whereas the corresponding coefficient in curl(V1) is 0.
    # Hence no scalar multiple can match the two curl fields.
    Npoly = base.normalize_to_M(curl_n[0], 10)
    Vpoly = base.normalize_to_M(curl_v1[0], 10)
    assert Npoly.get((4, 1, 1), Q(0)) == Q(12)
    assert Vpoly.get((4, 1, 1), Q(0)) == Q(0)
    assert Npoly and Vpoly

    print("PASS: Delta U = 2 grad(z/r^3) and z/r^3 is harmonic")
    print("PASS: curl((U.grad)U) contains 12*x^4*y*z/r^10")
    print("PASS: curl(V_1) has zero coefficient for x^4*y*z/r^10")
    print("CONCLUSION: W_1=a_1(s)V_1 cannot satisfy the first projected recurrence for any scalar a_1(s).")
    print("Scope: this excludes one proposed first correction; the required W_1 may contain other vector-harmonic modes.")


if __name__ == "__main__":
    main()
