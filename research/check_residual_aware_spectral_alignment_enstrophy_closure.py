#!/usr/bin/env python3
"""Exact-rational regression checks for residual-aware spectral closure."""
from fractions import Fraction as Q
from itertools import product


def positive_part(x):
    return max(Q(0), x)


def point_terms(lam, omega):
    l1, l2, l3 = map(Q, lam)
    w1, w2, w3 = map(Q, omega)
    assert l1 >= l2 >= l3 and l1 + l2 + l3 == 0
    w = (w1, w2, w3)
    norm2 = sum((x * x for x in w), Q(0))
    T = sum((l * x * x for l, x in zip((l1, l2, l3), w)), Q(0))
    D = l1 * norm2 - T
    C = sum(((l * x) ** 2 for l, x in zip((l1, l2, l3), w)), Q(0))
    I = l1 * l1 * norm2
    Dm = (-l3) * D
    E = D * D / norm2 if norm2 else Q(0)
    return norm2, T, D, C, I, Dm, E


def eigenvalue_triples():
    for l1 in map(Q, (1, 2, 3, 4)):
        k = -int(l1)
        while Q(k, 2) <= l1:
            l2 = Q(k, 2)
            l3 = -l1 - l2
            if l1 >= l2 >= l3:
                yield (l1, l2, l3)
            k += 1


def check_pointwise():
    values = (Q(-1), Q(-1, 2), Q(0), Q(1, 2), Q(1))
    count = 0
    for lam in eigenvalue_triples():
        for omega in product(values, repeat=3):
            norm2, T, D, C, I, Dm, E = point_terms(lam, omega)
            assert D >= 0 and Dm >= 0
            assert I <= C + Dm
            if norm2:
                gap = I - C - 2 * E
                if gap > 0:
                    assert gap * gap <= 4 * E * (C + E)
            count += 1
    # Sharpness: S=diag(2,0,-2), Omega=e2 saturates I <= C + D_-.
    n2, T, D, C, I, Dm, E = point_terms((2, 0, -2), (0, 1, 0))
    assert D > 0 and I == C + Dm
    return count


def check_time_slices():
    values = (Q(-1), Q(-1, 2), Q(0), Q(1, 2), Q(1))
    triples = list(eigenvalue_triples())
    count = 0
    for idx in range(180):
        # Deterministic, varied three-cell slices with rational weights.
        chosen = [
            (triples[idx % len(triples)], (values[idx % 5], values[(idx + 1) % 5], values[(idx + 2) % 5]), Q(1)),
            (triples[(idx + 3) % len(triples)], (values[(idx + 2) % 5], values[(idx + 4) % 5], values[(idx + 1) % 5]), Q(1, 2)),
            (triples[(idx + 7) % len(triples)], (values[(idx + 1) % 5], values[(idx + 3) % 5], values[(idx + 4) % 5]), Q(2)),
        ]
        B = T = D = C = I = Dm = E = Q(0)
        for lam, omega, weight in chosen:
            n2, t, d, c, i, dm, e = point_terms(lam, omega)
            B += weight * n2
            T += weight * t
            D += weight * d
            C += weight * c
            I += weight * i
            Dm += weight * dm
            E += weight * e
        if B == 0:
            continue

        # Set F=T+rho, exactly matching T=F-rho; eta dominates |rho|.
        rho = Q((idx % 7) - 3, 10)
        eta = abs(rho) + Q(1, 20)
        F = T + rho
        lower = positive_part(F + D - eta)

        # Jensen/Cauchy lower and pointwise spectral upper.
        assert lower * lower <= B * I
        assert I <= C + Dm
        assert lower * lower <= B * (C + Dm)

        # The cap-free aggregate upper is independently checked.
        q = lower * lower / B
        gap = q - C - 2 * E
        if gap > 0:
            assert gap * gap <= 4 * E * (C + E)

        # The dual residual penalty can realize eta with rational X,Y.
        X, Y = Q(2), Q(3)
        eps_c, eps_p = eta / X, eta / Y
        assert min(X * eps_c, Y * eps_p) == eta
        assert eta >= abs(rho)

        # New alignment term is monotone over the residual-only closure.
        old = positive_part(F - eta)
        assert lower >= old
        count += 1
    return count


def check_sobolev_exponents():
    q = Q(2)
    theta = q / 4
    assert q + 2 * theta == Q(3)       # power of C_S
    assert 2 * (1 - theta) == Q(1)    # power of X
    assert q + 2 * theta == Q(3)     # power of Y
    assert Q(3, 2) * q == Q(3)       # same C_S exponent


def main():
    point_count = check_pointwise()
    slice_count = check_time_slices()
    check_sobolev_exponents()
    print("Residual-aware spectral-alignment closure: exact-rational checks passed")
    print(f"pointwise eigenvalue/vorticity cases: {point_count}")
    print(f"residual-aware time-slice cases: {slice_count}")
    print("direct spectral upper, cap-free upper, residual floor: passed")
    print("Sobolev q=2 exponent check: passed")


if __name__ == "__main__":
    main()
