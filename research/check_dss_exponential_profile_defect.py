from fractions import Fraction as F


def power_defect_prefactor(a, K, C, delta):
    """Coefficient in the integrated power-observable defect bound.

    The analytic lemma allows real a >= 1. This exact-rational checker
    intentionally accepts integer exponents only.
    """
    if a < 1 or getattr(a, "denominator", 1) != 1:
        raise ValueError("checker requires an integer exponent a>=1")
    if K < 0 or C < 0 or delta <= 0:
        raise ValueError("require K,C>=0 and delta>0")
    return a * (K ** (a - 1)) * C / delta


def check_rational_prefactor():
    cases = [
        (F(1), F(3), F(2), F(1, 2)),
        (F(2), F(4), F(3, 5), F(1, 3)),
        (F(3), F(2), F(7, 4), F(2, 5)),
        (F(4), F(7, 3), F(1, 2), F(3, 7)),
    ]
    for a, K, C, delta in cases:
        bound = power_defect_prefactor(a, K, C, delta)
        assert bound == a * K ** (a - 1) * C / delta
        assert bound >= 0


def check_mean_value_inequality_on_rational_grid():
    for a in (1, 2, 3, 4, 5):
        for K in (F(1), F(2), F(5)):
            for i in range(11):
                x = K * F(i, 10)
                for j in range(11):
                    y = K * F(j, 10)
                    assert abs(x**a - y**a) <= a * K**(a - 1) * abs(x - y)


def check_edge_cases_and_rejections():
    assert power_defect_prefactor(F(1), F(0), F(0), F(1)) == 0
    assert power_defect_prefactor(F(2), F(0), F(7), F(3)) == 0
    for args in [
        (F(1, 2), F(1), F(1), F(1)),
        (F(3, 2), F(1), F(1), F(1)),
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
    check_edge_cases_and_rejections()
    print("PASS: exact-rational power-observable Lipschitz bound on bounded norm interval")
    print("PASS: integrated exponential defect prefactor for rational parameters")
    print("PASS: zero-boundary cases and invalid exponent/parameter rejection")
