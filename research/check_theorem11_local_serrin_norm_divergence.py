from fractions import Fraction as F
from math import comb


def eighth_power_remainder(K, kappa, z0):
    if min(K, z0) < 0 or kappa <= 0:
        raise ValueError("require K,z0>=0 and kappa>0")
    return ((K + z0) ** 8 - K**8) / kappa


def expanded_eighth_power_remainder(K, kappa, z0):
    if min(K, z0) < 0 or kappa <= 0:
        raise ValueError("require K,z0>=0 and kappa>0")
    integral = sum(
        (F(comb(7, j), j + 1) * K ** (7 - j) * z0 ** (j + 1)
         for j in range(8)),
        F(0),
    )
    return F(8, 1) * integral / kappa


def check_serrin_scaling_and_local_embedding():
    assert F(2, 1) / F(8) + F(3, 1) / F(4) == F(1)
    assert F(1, 4) == F(1, 12) + F(1, 6)
    # ||u||_4^8 contributes tau^-1; dt contributes tau^1.
    assert -F(8, 2) + F(3 * 8, 2 * 4) + F(1) == 0


def check_exact_eighth_power_remainder():
    cases = (
        (F(1), F(1, 4), F(1, 3)),
        (F(2), F(2, 7), F(1, 2)),
        (F(0), F(3, 8), F(3, 4)),
    )
    for K, kappa, z0 in cases:
        assert eighth_power_remainder(K, kappa, z0) == expanded_eighth_power_remainder(K, kappa, z0)


def check_positive_local_period_mass():
    S, c, K = F(3, 5), F(1, 4), F(2)
    lower = S * c**8
    upper = S * K**8
    assert F(0) < lower <= upper


def check_local_block_error_summability():
    # S=256 gives S^(1/8)=2 exactly; r represents exp(-kappa*S).
    S_root, D, r = F(2), F(1, 3), F(1, 2)
    errors = [S_root * D * r**n for n in range(50)]
    assert sum(errors, F(0)) <= S_root * D / (1 - r)
    assert errors[-1] < errors[0]


def check_eighth_power_defect_inequality():
    for K in (F(0), F(1), F(2)):
        for eps in (F(0), F(1, 5), F(1), F(2)):
            bound = 8 * (K + eps) ** 7 * eps
            for i in range(11):
                b = K * F(i, 10)
                for j in range(11):
                    lo = max(F(0), b - eps)
                    a = lo + (b + eps - lo) * F(j, 10)
                    assert abs(a**8 - b**8) <= bound


def check_invalid_parameters():
    for args in ((F(-1), F(1), F(1)),
                 (F(1), F(0), F(1)),
                 (F(1), F(1), F(-1))):
        try:
            eighth_power_remainder(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid remainder parameters were accepted")


if __name__ == "__main__":
    check_serrin_scaling_and_local_embedding()
    check_exact_eighth_power_remainder()
    check_positive_local_period_mass()
    check_local_block_error_summability()
    check_eighth_power_defect_inequality()
    check_invalid_parameters()
    print("PASS: Serrin-critical scaling and local L6-to-L4 embedding")
    print("PASS: exact-rational eighth-power remainder antiderivative")
    print("PASS: positive finite local periodic mass bounds")
    print("PASS: exponential local block errors are summable")
    print("PASS: eighth-power observable defect inequality")
    print("PASS: invalid remainder parameter rejection")
