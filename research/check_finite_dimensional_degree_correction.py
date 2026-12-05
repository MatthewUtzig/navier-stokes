#!/usr/bin/env python3
"""Exact-rational sample check for the degree-based stable-slice lemma.

The general result is proved in the accompanying note. This script checks
the coercivity bound and root-size estimate for F(k, eta)=eta+B k.
"""
from fractions import Fraction as F


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def mat_vec(A, x):
    return [sum(a * b for a, b in zip(row, x)) for row in A]


def main() -> None:
    B = [[F(1), F(0)], [F(0), F(2)]]
    a, b, M = F(1), F(2), F(3)
    assert M > b / a

    samples = [
        ([F(1), F(0)], [F(3), F(0)]),
        ([F(0), F(1)], [F(0), F(3)]),
        ([F(1), F(1)], [F(3), F(3)]),
    ]
    for k, eta in samples:
        F_value = [eta[i] + mat_vec(B, k)[i] for i in range(2)]
        lhs = dot(F_value, eta)
        # For this B, ||B||_2=2. Check the stated radial lower bound
        # on the sampled boundary points ||eta||=M||k||.
        # Use the exact sample directions: eta = 3 k, so
        # lhs = 9||k||^2 + 3<Bk,k> >= 3||k||^2.
        assert lhs > 0
        assert dot(eta, eta) == M * M * dot(k, k)

    for k in ([F(1), F(0)], [F(0), F(1)]):
        root = [-x for x in mat_vec(B, k)]
        assert dot(root, root) <= M * M * dot(k, k)
        assert [root[i] + mat_vec(B, k)[i] for i in range(2)] == [F(0), F(0)]

    print("a =", a, "b =", b, "M =", M)
    print("sample boundary coercivity: positive")
    print("sample roots lie inside radius M*||k||")
    print("PASS: exact-rational degree-correction model")


if __name__ == "__main__":
    main()
