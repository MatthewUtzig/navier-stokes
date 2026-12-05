from fractions import Fraction as F
from math import comb


def remainder_bound(K, kappa, z0):
    if min(K, z0) < 0 or kappa <= 0:
        raise ValueError("require K,z0>=0 and kappa>0")
    return ((K + z0) ** 4 - K**4) / kappa


def integrated_remainder_by_expansion(K, kappa, z0):
    if min(K, z0) < 0 or kappa <= 0:
        raise ValueError("require K,z0>=0 and kappa>0")
    integral = sum(
        (F(comb(3, j), j + 1) * K ** (3 - j) * z0 ** (j + 1)
         for j in range(4)),
        F(0),
    )
    return F(4, 1) * integral / kappa


def check_critical_scaling_and_physical_identity():
    q, m, k = F(4), F(2), 1
    assert F(2, 1) / q + F(3, 1) / m == F(k + 1)
    # For ||grad u||_2^4 dt: grad contributes tau^-4,
    # (dx) squared contributes tau^3, and dt contributes tau^1.
    assert -4 + 3 + 1 == 0


def check_exact_remainder_antiderivative():
    cases = (
        (F(1), F(1, 4), F(1, 3)),
        (F(2), F(2, 7), F(3, 10)),
        (F(0), F(3, 8), F(5, 4)),
    )
    for K, kappa, z0 in cases:
        closed = remainder_bound(K, kappa, z0)
        expanded = integrated_remainder_by_expansion(K, kappa, z0)
        assert closed == expanded


def check_positive_finite_period_mass():
    S, c_star, K = F(3, 5), F(1, 4), F(2)
    lower = S * c_star**4
    upper = S * K**4
    assert F(0) < lower <= upper


def check_exponential_block_error_is_summable():
    # Choose S=16 so S^(1/4)=2 exactly; r represents exp(-kappa*S).
    S_root, A, r = F(2), F(1, 3), F(1, 2)
    errors = [S_root * A * r**n for n in range(40)]
    partial = sum(errors, F(0))
    geometric_bound = S_root * A / (1 - r)
    assert partial <= geometric_bound
    assert errors[-1] < errors[0]


def check_invalid_remainder_parameters():
    for args in ((F(-1), F(1), F(1)),
                 (F(1), F(0), F(1)),
                 (F(1), F(1), F(-1))):
        try:
            remainder_bound(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid remainder parameters were accepted")


if __name__ == "__main__":
    check_critical_scaling_and_physical_identity()
    check_exact_remainder_antiderivative()
    check_positive_finite_period_mass()
    check_exponential_block_error_is_summable()
    check_invalid_remainder_parameters()
    print("PASS: critical gradient scaling and physical-time identity")
    print("PASS: exact-rational exponential remainder antiderivative")
    print("PASS: positive finite profile period-mass bounds")
    print("PASS: exponential block errors are summable")
    print("PASS: invalid remainder parameter rejection")
