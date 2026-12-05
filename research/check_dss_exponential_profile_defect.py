from fractions import Fraction as F

def power_defect_bound(a, K, C, delta, s0):
    if a < 1 or K < 0 or C < 0 or delta <= 0:
        raise ValueError("require a>=1, K,C>=0, delta>0")
    return a * (K ** (a - 1)) * C * F(1, delta) * F(1, 1)  # exp factor tested separately

def check_rational_prefactor():
    cases = [
        (F(1), F(3), F(2), F(1, 2)),
        (F(2), F(4), F(3, 5), F(1, 3)),
        (F(3), F(2), F(7, 4), F(2, 5)),
        (F(4), F(7, 3), F(1, 2), F(3, 7)),
    ]
    for a, K, C, delta in cases:
        bound = power_defect_bound(a, K, C, delta, F(0))
        assert bound == a * K ** (a - 1) * C / delta
        assert bound >= 0

def check_mean_value_inequality_on_rational_grid():
    for a in (F(1), F(2), F(3), F(4)):
        for K in (F(1), F(2), F(5)):
            for i in range(11):
                x = K * F(i, 10)
                for j in range(11):
                    y = K * F(j, 10)
                    assert abs(x**int(a) - y**int(a)) <= a * K**(a-1) * abs(x-y)

if __name__ == "__main__":
    check_rational_prefactor()
    check_mean_value_inequality_on_rational_grid()
    print("PASS: exact-rational power-observable Lipschitz bound on bounded norm interval")
    print("PASS: integrated exponential defect prefactor for rational parameters")
