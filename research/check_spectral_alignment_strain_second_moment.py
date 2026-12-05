#!/usr/bin/env python3
"""Exact-rational regression for the spectral-alignment second-moment bound.

This checks finite-dimensional algebra and probability-bound arithmetic only.
It does not verify a PDE profile, spatial tails, or a numerical certificate.
"""
from fractions import Fraction as F
from itertools import product


def dot(x, y):
    return sum((a * b for a, b in zip(x, y)), F(0))


def transpose(a):
    return tuple(tuple(a[i][j] for i in range(3)) for j in range(3))


def matmul(a, b):
    return tuple(
        tuple(sum((a[i][k] * b[k][j] for k in range(3)), F(0))
              for j in range(3))
        for i in range(3)
    )


def matvec(a, x):
    return tuple(sum((a[i][j] * x[j] for j in range(3)), F(0))
                 for i in range(3))


def householder(v):
    norm2 = dot(v, v)
    if norm2 == 0:
        raise ValueError("Householder vector must be nonzero")
    return tuple(
        tuple((F(1) if i == j else F(0)) - 2 * v[i] * v[j] / norm2
              for j in range(3))
        for i in range(3)
    )


def check_spectrum(eigs):
    if len(eigs) != 3:
        raise ValueError("three eigenvalues required")
    if not (eigs[0] >= eigs[1] >= eigs[2]):
        raise ValueError("eigenvalues must be ordered")
    if sum(eigs, F(0)) != 0:
        raise ValueError("spectrum must be trace-free")
    if eigs[0] < 0 or eigs[2] > 0:
        raise ValueError("trace-free spectrum has invalid extreme signs")


def check_diagonal_inequality(eigs, omega):
    check_spectrum(eigs)
    if len(omega) != 3:
        raise ValueError("three vector components required")
    lam1, _, lam3 = eigs
    norm2 = dot(omega, omega)
    delta = lam1 * norm2 - sum(
        (eigs[i] * omega[i] * omega[i] for i in range(3)), F(0)
    )
    stretch = tuple(eigs[i] * omega[i] for i in range(3))
    lhs = lam1 * lam1 * norm2
    local_rhs = dot(stretch, stretch) + (-lam3) * delta
    cap_rhs = dot(stretch, stretch) + 2 * lam1 * delta
    assert delta >= 0
    assert lhs <= local_rhs
    assert local_rhs <= cap_rhs
    return lhs, local_rhs, cap_rhs


def check_conjugated_inequality(eigs, omega, q):
    check_spectrum(eigs)
    qt = transpose(q)
    identity = tuple(
        tuple(F(1) if i == j else F(0) for j in range(3))
        for i in range(3)
    )
    assert matmul(qt, q) == identity
    diagonal = tuple(
        tuple(eigs[i] if i == j else F(0) for j in range(3))
        for i in range(3)
    )
    s = matmul(matmul(q, diagonal), qt)
    transformed = matvec(q, omega)
    s_omega = matvec(s, transformed)
    norm2 = dot(transformed, transformed)
    delta = eigs[0] * norm2 - dot(transformed, s_omega)
    lhs = eigs[0] * eigs[0] * norm2
    rhs = dot(s_omega, s_omega) + (-eigs[2]) * delta
    cap_rhs = dot(s_omega, s_omega) + 2 * eigs[0] * delta
    assert delta >= 0
    assert lhs <= rhs <= cap_rhs


def profile_mean(nu, A, B, D):
    if nu <= 0 or A < 0 or B <= 0 or D < 0:
        raise ValueError("invalid viscosity, dissipation, enstrophy, or defect")
    return F(1, 4) + nu * A / B + D / B


def second_moment_upper(B, C, D, M=None, E=None):
    if B <= 0 or C < 0 or D < 0:
        raise ValueError("invalid enstrophy or nonnegative observable")
    candidates = []
    if E is not None:
        if E < 0:
            raise ValueError("local eigenvalue-defect integral must be nonnegative")
        candidates.append((C + E) / B)
    if M is not None:
        if M < 0:
            raise ValueError("strain cap must be nonnegative")
        candidates.append((C + 2 * M * D) / B)
    if not candidates:
        raise ValueError("supply local E or cap M with defect D")
    return min(candidates)


def support_tail_bound(kappa, c, M):
    if not (F(0) <= c < kappa <= M):
        raise ValueError("require 0 <= c < kappa <= M")
    return (kappa - c) / (M - c)


def cantelli_tail_bound(kappa, c, Q):
    if not (F(0) <= c < kappa):
        raise ValueError("require 0 <= c < kappa")
    if Q < kappa * kappa:
        raise ValueError("second moment contradicts Jensen")
    gap = kappa - c
    variance_upper = Q - kappa * kappa
    return gap * gap / (variance_upper + gap * gap)


def check_pointwise_family():
    spectra = []
    for lam1 in range(6):
        for lam2 in range(-2 * lam1, lam1 + 1):
            lam3 = -lam1 - lam2
            if lam1 >= lam2 >= lam3:
                spectra.append((F(lam1), F(lam2), F(lam3)))

    vectors = [
        tuple(F(v) for v in xyz)
        for xyz in product(range(-2, 3), repeat=3)
        if xyz != (0, 0, 0)
    ]
    rotations = (
        householder((F(1), F(2), F(2))),
        householder((F(2), F(-1), F(2))),
        householder((F(2), F(2), F(-1))),
    )

    cases = 0
    for eigs in spectra:
        for omega in vectors:
            check_diagonal_inequality(eigs, omega)
            for q in rotations:
                check_conjugated_inequality(eigs, omega, q)
            cases += 1
    assert cases > 1000

    # Equality for a vector in the second eigendirection.
    for eigs in spectra:
        lam1, lam2, lam3 = eigs
        omega = (F(0), F(1), F(0))
        lhs, local_rhs, _ = check_diagonal_inequality(eigs, omega)
        assert lhs == local_rhs
        # Alignment with the top eigenspace has zero defect and equality.
        lhs, local_rhs, _ = check_diagonal_inequality(
            eigs, (F(1), F(0), F(0))
        )
        assert lhs == local_rhs

    # The uniform factor 2 cannot be reduced.
    ratios = []
    for n in range(2, 65):
        eps = F(1, n)
        eigs = (F(1), F(1) - eps, F(-2) + eps)
        check_spectrum(eigs)
        ratios.append(-eigs[2] / eigs[0])
    assert ratios == sorted(ratios)
    assert ratios[-1] < 2
    assert F(2) - ratios[-1] == F(1, 64)
    return cases


def check_profile_and_tail_algebra():
    kappa = profile_mean(F(1), F(1, 2), F(1), F(1, 4))
    assert kappa == 1

    # The local coefficient route can improve the cap-based enclosure.
    q_local = second_moment_upper(
        B=F(1), C=F(1, 2), D=F(1, 4), E=F(1, 3)
    )
    assert q_local == F(5, 6)  # no global strain cap required
    q_both = second_moment_upper(
        B=F(1), C=F(1, 2), D=F(1, 4), M=F(2), E=F(1, 3)
    )
    assert q_both == q_local
    q_cap = second_moment_upper(B=F(1), C=F(1, 2), D=F(1, 4), M=F(2))
    assert q_cap == F(3, 2)
    assert q_local < q_cap

    k, c, M = F(3, 4), F(1, 4), F(4)
    support = support_tail_bound(k, c, M)
    cantelli = cantelli_tail_bound(k, c, F(1))
    assert support == F(2, 15)
    assert cantelli == F(4, 11)
    assert cantelli > support

    # A very loose second moment leaves the support estimate stronger.
    assert cantelli_tail_bound(k, c, F(10)) == F(4, 155)
    assert support_tail_bound(k, c, M) > cantelli_tail_bound(k, c, F(10))

    # Zero variance forces X=kappa almost surely.
    assert cantelli_tail_bound(k, c, k * k) == 1

    for bad in (
        (F(1), F(-1), F(1), F(0)),
        (F(1), F(1), F(1), F(-1)),
    ):
        nu, A, B, D = bad
        try:
            profile_mean(nu, A, B, D)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid profile data accepted")

    for args in (
        (k, F(-1, 4), F(1)),
        (k, k, F(1)),
        (k, c, k * k - F(1, 100)),
    ):
        try:
            cantelli_tail_bound(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("incompatible Cantelli hypotheses accepted")

    try:
        support_tail_bound(k, c, F(1, 2))
    except ValueError:
        pass
    else:
        raise AssertionError("incompatible support cap accepted")


def main():
    cases = check_pointwise_family()
    check_profile_and_tail_algebra()
    print(f"PASS: {cases} rational spectra/vector cases")
    print("PASS: rational orthogonal-conjugation invariance")
    print("PASS: equality cases and sharp global factor 2")
    print("PASS: local/cap second-moment enclosures")
    print("PASS: Cantelli and support superlevel bounds")
    print("PASS: hypothesis rejection and Jensen compatibility")


if __name__ == "__main__":
    main()
