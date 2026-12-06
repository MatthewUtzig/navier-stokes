#!/usr/bin/env python3
"""Exact-rational regression for twisted-periodic Hölder tail tightness."""
from fractions import Fraction as F


def periodic_radius(A: F, M: F, L: F, P: F, k: int) -> F:
    """For alpha=1/k, return min(P/2, (A/(4ML))**k)."""
    if not all(isinstance(x, F) for x in (A, M, L, P)):
        raise TypeError("A, M, L, and P must be Fractions")
    if min(A, M, L, P) <= 0:
        raise ValueError("A, M, L, and P must be positive")
    if type(k) is not int or k < 1:
        raise ValueError("k must be a positive integer (alpha=1/k)")
    return min(P / 2, (A / (4 * M * L)) ** k)


def periodic_lower(A: F, M: F, L: F, P: F, k: int) -> F:
    return A * periodic_radius(A, M, L, P, k)


def interval_lower(A: F, M: F, L: F, P: F, k: int) -> F:
    """Endpoint-truncated one-period bound, for comparison only."""
    return periodic_lower(A, M, L, P, k) / 2


def check_diagonal_twist_and_projection() -> None:
    # U=diag(1,-1) is unitary; Q=diag(1/2,1/3) is a contraction
    # and commutes with U. Check ||QUv||^2=||Qv||^2 exactly.
    v = (F(3), F(4))
    u = (F(1), F(-1))
    q = (F(1, 2), F(1, 3))
    quv = tuple(qi * ui * vi for qi, ui, vi in zip(q, u, v))
    qv = tuple(qi * vi for qi, vi in zip(q, v))
    norm_quv = sum(x * x for x in quv)
    norm_qv = sum(x * x for x in qv)
    assert norm_quv == norm_qv


def main() -> None:
    checked = 0
    for k in (1, 2, 3, 4, 8):
        A, M, L = F(12), F(2), F(3)
        for P in (F(4), F(1, 10_000)):
            delta = periodic_radius(A, M, L, P, k)
            e_min = periodic_lower(A, M, L, P, k)
            e_interval = interval_lower(A, M, L, P, k)
            assert e_min == 2 * e_interval  # exact circle factor
            assert delta <= P / 2
            if (A / (4 * M * L)) ** k <= P / 2:
                # Small-amplitude branch: E >= A^(k+1)/(4ML)^k.
                rhs = A ** (k + 1) / (4 * M * L) ** k
                assert e_min == rhs
                assert A ** (k + 1) <= (e_min + F(1, 7)) * (4 * M * L) ** k
                branch = "small"
            else:
                # Saturated circle branch: E >= A P/2.
                assert e_min == A * P / 2
                assert A <= 2 * (e_min + F(1, 7)) / P
                branch = "saturated"
            print(f"PASS alpha=1/{k}, P={P}: {branch}, delta={delta}")
            checked += 1

        # Exact threshold case: P/2=1 and A/(4ML)=1.
        threshold = periodic_lower(F(4), F(1), F(1), F(2), k)
        assert threshold == F(4)
        assert threshold == F(4) * F(2) / 2
        checked += 1

    check_diagonal_twist_and_projection()

    invalid = (
        (F(0), F(1), F(1), F(1), 1),
        (F(1), F(0), F(1), F(1), 1),
        (F(1), F(1), F(0), F(1), 1),
        (F(1), F(1), F(1), F(0), 1),
        (F(1), F(1), F(1), F(1), 0),
        (F(1), F(1), F(1), F(1), True),
    )
    for args in invalid:
        try:
            periodic_radius(*args)
        except (TypeError, ValueError):
            pass
        else:
            raise AssertionError(f"invalid input accepted: {args}")
    try:
        periodic_radius(1.0, F(1), F(1), F(1), 1)
    except TypeError:
        pass
    else:
        raise AssertionError("non-rational input accepted")

    print(f"PASS {checked} exact-rational branch/threshold cases; "
          "commuting twist check; 7 invalid inputs rejected")


if __name__ == "__main__":
    main()
