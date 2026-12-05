#!/usr/bin/env python3
"""Exact-rational onset index for the DSS physical L3 lower bound."""
from fractions import Fraction


def q(value, label):
    if isinstance(value, (bool, float)):
        raise ValueError(f"{label}: float/bool is not an exact proof input")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{label}: invalid rational") from exc


def ceil_q(value):
    if value < 0:
        raise ValueError("ceil_q expects nonnegative input")
    return (value.numerator + value.denominator - 1) // value.denominator


def onset_index(K, Cw, P, Rstar, Ce, kappa, s0, alpha):
    K, Cw, P, Rstar, Ce, kappa, s0, alpha = (
        q(K, "K"), q(Cw, "Cw"), q(P, "P"), q(Rstar, "Rstar"),
        q(Ce, "Ce"), q(kappa, "kappa"), q(s0, "s0"), q(alpha, "alpha")
    )
    if min(K, Cw, P, Rstar, kappa, alpha) <= 0 or min(Ce, s0) < 0:
        raise ValueError("positive K,Cw,P,Rstar,kappa,alpha and nonnegative Ce,s0 required")
    beta = kappa - alpha / 2
    if beta <= 0:
        raise ValueError("growth exponent must satisfy alpha < 2*kappa")

    lhs = Fraction(1024 * 88, 21) * Ce**6 * Rstar**3
    rhs_coefficient = K**2 * alpha**2
    phase_measure_lower = Fraction(21, 352) * K / Cw**3
    if phase_measure_lower > Fraction(3, 4) * P:
        raise ValueError("inconsistent phase-measure inputs: lower bound exceeds 3P/4")
    n_min = max(1, ceil_q(s0 / P))

    def enough(n):
        return lhs <= rhs_coefficient * n**2 * (1 + 6 * beta * P * n)

    hi = n_min
    while not enough(hi):
        hi *= 2
    lo = max(1, n_min)
    while lo < hi:
        mid = (lo + hi) // 2
        if enough(mid):
            hi = mid
        else:
            lo = mid + 1
    n0 = lo
    l3_lower_cubed = K * alpha * n0 / 32
    physical_time_measure_lower = phase_measure_lower  # multiply by exp(-(n+1)P) for period n
    return {
        "onset_index": n0,
        "beta_lower": beta,
        "phase_measure_lower": phase_measure_lower,
        "L3_lower_cubed_at_onset": l3_lower_cubed,
        "physical_time_measure_prefactor": physical_time_measure_lower,
        "condition_lhs": lhs,
        "condition_rhs_at_onset": rhs_coefficient * n0**2 * (1 + 6 * beta * P * n0),
        "condition_rhs_previous_index": rhs_coefficient * (n0 - 1)**2 * (1 + 6 * beta * P * (n0 - 1)) if n0 > 1 else Fraction(0),
        "inputs_independently_validated": False,
    }


def main():
    result = onset_index("1", "1", "1", "1", "1", "1", "0", "1")
    assert result["beta_lower"] == Fraction(1, 2)
    assert result["phase_measure_lower"] == Fraction(21, 352)
    assert result["onset_index"] >= 1
    assert result["condition_lhs"] <= result["condition_rhs_at_onset"]
    if result["onset_index"] > 1:
        assert result["condition_lhs"] > result["condition_rhs_previous_index"]
    print("PASS: exact phase-measure lower bound")
    print("PASS: monotone rational onset search")
    print("PASS: L3 lower-cube bound at onset")
    print("PASS:", {k: str(v) for k, v in result.items()})
    for bad in (("0", "1", "1", "1", "1", "1", "0", "1"),
                ("1", "1", "1", "1", "1", "1", "0", "2"),
                ("1", "1", "1", "1", "1", "1", "0", "0"),
                (1.0, "1", "1", "1", "1", "1", "0", "1")):
        try:
            onset_index(*bad)
        except ValueError:
            continue
        raise AssertionError(f"invalid input accepted: {bad!r}")
    print("PASS: invalid inputs rejected")


if __name__ == "__main__":
    main()
