#!/usr/bin/env python3
"""High-precision regression for the exact shifted strain-vorticity envelope."""
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 80
D = Decimal
TOL = D("1e-65")


def close(a: Decimal, b: Decimal) -> bool:
    return abs(a - b) <= TOL * max(D(1), abs(a), abs(b))


def cm(m: int) -> Decimal:
    # C_m = 4/(m+2) * (2m/(3(m+2)))**(m/2).
    base = D(2 * m) / D(3 * (m + 2))
    return D(4) / D(m + 2) * base.sqrt() ** m


def cm_squared_exact(m: int) -> Fraction:
    return Fraction(16, (m + 2) ** 2) * Fraction(2 * m, 3 * (m + 2)) ** m


def envelope(m: int, alpha: Decimal, g: Decimal) -> Decimal:
    a = (D(2) / D(3)).sqrt() * g
    if a <= alpha:
        return D(0)
    disc = (alpha * alpha + D(m * (m + 2)) * a * a).sqrt()
    return (D(4) * g * g * (disc - D(m + 1) * alpha) ** (m + 1)
            / (D(m + 2) ** (m + 1) * (disc - alpha)))


def objective(m: int, alpha: Decimal, g: Decimal, t: Decimal) -> Decimal:
    a = (D(2) / D(3)).sqrt() * g
    z = t.sqrt()
    excess = max(a * z - alpha, D(0))
    return D(2) * g * g * excess ** m * (D(1) - t)


def optimizer(m: int, alpha: Decimal, g: Decimal) -> Decimal:
    a = (D(2) / D(3)).sqrt() * g
    disc = (alpha * alpha + D(m * (m + 2)) * a * a).sqrt()
    z = (alpha + disc) / (D(m + 2) * a)
    return z * z


def check_threshold_and_optimizer() -> None:
    alpha = D(1) / D(4)
    threshold = alpha * (D(3) / D(2)).sqrt()
    magnitudes = [D("0.2"), threshold, D("0.4"), D("0.5"),
                  D(1), D(2), D(4), D(10)]
    for m in range(1, 7):
        for g in magnitudes:
            value = envelope(m, alpha, g)
            if g <= threshold:
                assert value == 0
                continue
            t_star = optimizer(m, alpha, g)
            assert D(0) < t_star < D(1)
            assert close(objective(m, alpha, g, t_star), value)
            # The analytic optimizer dominates a rational grid in t.
            for j in range(101):
                t = D(j) / D(100)
                assert objective(m, alpha, g, t) <= value + TOL * max(D(1), value)
            unshifted = cm(m) * g ** (m + 2)
            c = threshold
            simple = cm(m) * g * g * max(g - c, D(0)) ** m
            assert value < unshifted
            assert value <= simple + TOL * max(D(1), simple)


def check_zero_shift_limit() -> None:
    alpha = D(0)
    for m in range(1, 7):
        for g in (D("0.1"), D("0.5"), D(1), D(3)):
            assert close(envelope(m, alpha, g), cm(m) * g ** (m + 2))
            rational_square = cm_squared_exact(m)
            rational_decimal = (D(rational_square.numerator)
                                / D(rational_square.denominator))
            assert close(cm(m) ** 2, rational_decimal)


def check_quadratic_closed_form() -> None:
    alpha = D(1) / D(4)
    threshold = D(6).sqrt() / D(8)
    for g in (D("0.4"), D("0.5"), D(1), D(2), D(10)):
        r = (D(1) + D(256) * g * g / D(3)).sqrt()
        special = D(0) if g <= threshold else (
            g * g / D(256) * (r - D(3)) ** 3 / (r - D(1))
        )
        assert close(envelope(2, alpha, g), special)


def cap_ratio(m: int, alpha: Decimal, g: Decimal) -> Decimal:
    if g == 0:
        return D(0)
    return envelope(m, alpha, g) / (cm(m) * g ** (m + 2))


def check_cap_ratio_monotonicity() -> None:
    alpha = D(1) / D(4)
    threshold = alpha * (D(3) / D(2)).sqrt()
    magnitudes = [D("0.2"), threshold, D("0.4"), D("0.5"),
                  D(1), D(2), D(4), D(10)]
    for m in range(1, 7):
        ratios = [cap_ratio(m, alpha, g) for g in magnitudes]
        assert all(ratios[i] <= ratios[i + 1] + TOL
                   for i in range(len(ratios) - 1))
        for cap in magnitudes[2:]:
            r_cap = cap_ratio(m, alpha, cap)
            for g in magnitudes:
                if g <= cap:
                    lhs = envelope(m, alpha, g)
                    rhs = r_cap * cm(m) * g ** (m + 2)
                    assert lhs <= rhs + TOL * max(D(1), rhs)


def main() -> None:
    check_threshold_and_optimizer()
    check_zero_shift_limit()
    check_quadratic_closed_form()
    check_cap_ratio_monotonicity()
    print("PASS: exact shifted-envelope threshold and optimizer (m=1..6)")
    print("PASS: 101-point rational t-grid lies below analytic envelope")
    print("PASS: alpha=0 limit recovers the sharp unshifted C_m constant")
    print("PASS: m=2 explicit formula and simple shifted corollary")
    print("PASS: monotone cap ratio and general-moment cap implication")
    print("SCOPE: pointwise matrix regression; no profile or blow-up theorem")


if __name__ == "__main__":
    main()
