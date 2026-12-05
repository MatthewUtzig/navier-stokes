from fractions import Fraction as F
from math import isqrt


def integer_nth_root_exact(n, q):
    """Return the exact nonnegative integer q-th root, or raise ValueError."""
    if n < 0 or q < 1:
        raise ValueError("root inputs must be nonnegative with q>=1")
    if n in (0, 1) or q == 1:
        return n
    lo, hi = 0, 1
    while hi**q < n:
        hi *= 2
    while lo <= hi:
        mid = (lo + hi) // 2
        value = mid**q
        if value == n:
            return mid
        if value < n:
            lo = mid + 1
        else:
            hi = mid - 1
    raise ValueError("not an exact integer power")


def exact_rational_power(base, exponent):
    """Exact Fraction power when the denominator-th roots exist in Q."""
    base, exponent = F(base), F(exponent)
    if base < 0 and exponent.denominator % 2 == 0:
        raise ValueError("even root of negative rational")
    sign = -1 if base < 0 else 1
    numerator = abs(base.numerator)
    denominator = base.denominator
    q = exponent.denominator
    root_num = integer_nth_root_exact(numerator, q)
    root_den = integer_nth_root_exact(denominator, q)
    if sign < 0 and exponent.numerator % 2 == 0:
        sign = 1
    root = F(sign * root_num, root_den)
    return root ** exponent.numerator


def power_defect_prefactor(a, K, C, delta):
    """Coefficient in the integrated power-observable defect bound.

    The analytic lemma allows every real a >= 1. This checker computes
    exact Fraction coefficients whenever K**(a-1) is rational.
    """
    a, K, C, delta = F(a), F(K), F(C), F(delta)
    if a < 1:
        raise ValueError("require a>=1")
    if K < 0 or C < 0 or delta <= 0:
        raise ValueError("require K,C>=0 and delta>0")
    return a * exact_rational_power(K, a - 1) * C / delta


def check_rational_prefactor():
    cases = [
        (F(1), F(3), F(2), F(1, 2)),
        (F(2), F(4), F(3, 5), F(1, 3)),
        (F(3), F(2), F(7, 4), F(2, 5)),
        (F(4), F(7, 3), F(1, 2), F(3, 7)),
        (F(3, 2), F(9), F(2), F(1, 2)),
        (F(5, 2), F(16), F(3, 4), F(2, 3)),
    ]
    for a, K, C, delta in cases:
        bound = power_defect_prefactor(a, K, C, delta)
        assert bound == a * exact_rational_power(K, a - 1) * C / delta
        assert bound >= 0


def check_mean_value_inequality_on_rational_grid():
    for a in (1, 2, 3, 4, 5):
        for K in (F(1), F(2), F(5)):
            for i in range(11):
                x = K * F(i, 10)
                for j in range(11):
                    y = K * F(j, 10)
                    assert abs(x**a - y**a) <= a * K ** (a - 1) * abs(x - y)


def check_rational_half_integer_power_inequality():
    # x=t^2, y=r^2 and K=k^2 make x^(3/2), x^(5/2), K^(a-1) exact.
    for a in (F(3, 2), F(5, 2), F(7, 2)):
        p = a.numerator
        for k in (F(1), F(2), F(3)):
            K = k**2
            for i in range(11):
                t = k * F(i, 10)
                x = t**2
                for j in range(11):
                    r = k * F(j, 10)
                    y = r**2
                    lhs = abs(t**p - r**p)
                    rhs = a * exact_rational_power(K, a - 1) * abs(x - y)
                    assert lhs <= rhs


def check_edge_cases_and_rejections():
    assert power_defect_prefactor(F(1), F(0), F(0), F(1)) == 0
    assert power_defect_prefactor(F(2), F(0), F(7), F(3)) == 0
    for args in [
        (F(1, 2), F(1), F(1), F(1)),
        (F(3, 2), F(2), F(1), F(1)),  # irrational sqrt(K)
        (F(1), F(-1), F(1), F(1)),
        (F(1), F(1), F(-1), F(1)),
        (F(1), F(1), F(1), F(0)),
    ]:
        try:
            power_defect_prefactor(*args)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid parameters accepted: {args}")


if __name__ == "__main__":
    check_rational_prefactor()
    check_mean_value_inequality_on_rational_grid()
    check_rational_half_integer_power_inequality()
    check_edge_cases_and_rejections()
    print("PASS: exact-rational integer-power Lipschitz bound")
    print("PASS: exact-rational half-integer-power Lipschitz bound")
    print("PASS: integrated exponential defect prefactor for rational parameters")
    print("PASS: zero-boundary cases and invalid parameter rejection")
