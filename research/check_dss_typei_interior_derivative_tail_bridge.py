#!/usr/bin/env python3
"""Exact algebra checks for the Type-I DSS derivative-tail bridge.

This checks cylinder geometry, similarity-coordinate scaling, the moving-scale
chain rule, and the L2 exponent. It does NOT prove the external interior
regularity theorem, the pressure-gauge lemma, or Bogovskii's boundedness.
"""
from fractions import Fraction as Q


def check_cylinder_geometry(a: Q, q: Q) -> None:
    """a=|x|, q=sqrt(T-t), r=max(a,q)/2."""
    assert a >= 0 and q > 0
    r = max(a, q) / 2
    if a >= q:
        # For |x'-x| <= r, the reverse triangle inequality gives |x'| >= r.
        assert a - r >= r
    else:
        # For t' <= t, sqrt(T-t') >= q >= 2r.
        assert q >= 2 * r


def check_physical_type_i_identity(a: Q, q: Q) -> None:
    """q^{-1}/(1+a/q) = 1/(a+q), exactly."""
    assert a >= 0 and q > 0
    lhs = (Q(1) / q) / (1 + a / q)
    rhs = Q(1) / (a + q)
    assert lhs == rhs


def check_derivative_scaling(a: Q, q: Q, k: int) -> None:
    """Verify q^(k+1) r^(-k-1) <= 4^(k+1)(1+a/q)^(-k-1)."""
    assert a >= 0 and q > 0 and k >= 1
    y = a / q
    r = max(a, q) / 2
    lhs = q ** (k + 1) / r ** (k + 1)
    rhs = Q(4) ** (k + 1) / (1 + y) ** (k + 1)
    assert lhs <= rhs


def check_similarity_chain_rule() -> None:
    """For B=R^-1 b(s,y/R), R'/R=1/2, verify L B=R^-1 b_s."""
    b, b_s, z_grad = Q(7, 3), Q(5, 4), Q(11, 7)
    derivative_at_fixed_y = -Q(1, 2) * b + b_s - Q(1, 2) * z_grad
    similarity_terms = Q(1, 2) * b + Q(1, 2) * z_grad
    assert derivative_at_fixed_y + similarity_terms == b_s


def check_rescaled_profile_chain_rule() -> None:
    """d_s[R W(s,Rz)] = R[W_s + (W+y.grad W)/2], R'/R=1/2."""
    w, w_s, y_grad = Q(2, 3), Q(4, 5), Q(7, 11)
    differentiated = w_s + Q(1, 2) * w + Q(1, 2) * y_grad
    profile_linear_part = w_s + Q(1, 2) * (w + y_grad)
    assert differentiated == profile_linear_part


def check_tail_rhs_scaling() -> None:
    """R times each O(R^-3) profile-equation term is O(R^-2)."""
    for exponent in (-3, -3, -3):  # W.grad W, grad q, and Delta W
        assert 1 + exponent == -2


def check_l2_residual_exponent() -> None:
    """R^-1 amplitude * R^-2 rescaled time derivative * R^(3/2) volume."""
    exponent = Q(-1) + Q(-2) + Q(3, 2)
    assert exponent == Q(-3, 2)


def main() -> None:
    values = [Q(0), Q(1, 7), Q(1, 2), Q(1), Q(2), Q(7, 3), Q(5)]
    scales = [Q(1, 4), Q(1, 2), Q(1), Q(3, 2), Q(3)]
    for a in values:
        for q in scales:
            check_cylinder_geometry(a, q)
            check_physical_type_i_identity(a, q)
            for k in (1, 2, 3, 4):
                check_derivative_scaling(a, q, k)
    check_similarity_chain_rule()
    check_rescaled_profile_chain_rule()
    check_tail_rhs_scaling()
    check_l2_residual_exponent()
    print("PASS: cylinder geometry and physical Type-I identity")
    print("PASS: exact derivative-tail scaling for k=1,2,3,4")
    print("PASS: rescaled-profile and moving-Bogovskii chain rules")
    print("PASS: O(R^-3) profile terms give O(R^-2) rescaled time derivative")
    print("PASS: Bogovskii similarity residual has L2 exponent R^-3/2")
    print("LIMIT: external PDE regularity, pressure-gauge, and Bogovskii theorems are not numerically proved here")


if __name__ == "__main__":
    main()
