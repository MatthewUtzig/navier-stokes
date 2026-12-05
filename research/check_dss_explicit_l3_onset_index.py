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


def optimal_onset_index(K, Cw, P, Rstar, Ce, kappa, s0):
    """Minimize the feasible integer onset over all 0 < alpha < 2*kappa."""
    K, Cw, P, Rstar, Ce, kappa, s0 = (
        q(K, "K"), q(Cw, "Cw"), q(P, "P"), q(Rstar, "Rstar"),
        q(Ce, "Ce"), q(kappa, "kappa"), q(s0, "s0")
    )
    if min(K, Cw, P, Rstar, kappa) <= 0 or min(Ce, s0) < 0:
        raise ValueError("positive K,Cw,P,Rstar,kappa and nonnegative Ce,s0 required")

    lhs = Fraction(1024 * 88, 21) * Ce**6 * Rstar**3
    phase_measure_lower = Fraction(21, 352) * K / Cw**3
    if phase_measure_lower > Fraction(3, 4) * P:
        raise ValueError("inconsistent phase-measure inputs")

    n_min = max(1, ceil_q(s0 / P))

    def supremum_rhs(n):
        z = 3 * kappa * P * n
        if z <= 1:
            # The supremum occurs as alpha approaches 2*kappa from below.
            return 4 * K**2 * kappa**2 * n**2, "boundary"
        A = 1 + 6 * kappa * P * n
        # The interior maximizer is alpha*=2*A/(9*P*n).
        return 4 * K**2 * A**3 / (243 * P**2), "interior"

    def feasible(n):
        sup, regime = supremum_rhs(n)
        # At the excluded endpoint alpha=2*kappa, equality is not attained.
        return sup > lhs if regime == "boundary" else sup >= lhs

    hi = n_min
    while not feasible(hi):
        hi *= 2
    lo = n_min
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            hi = mid
        else:
            lo = mid + 1
    n0 = lo

    sup, regime = supremum_rhs(n0)
    if regime == "interior":
        A = 1 + 6 * kappa * P * n0
        alpha = 2 * A / (9 * P * n0)
        alpha_selection = "interior critical point"
    else:
        # The boundary supremum is strictly above lhs. A derivative bound
        # gives an explicit rational alpha<2*kappa with at least half the
        # available margin retained.
        margin = sup - lhs
        if margin <= 0:
            raise AssertionError("boundary feasibility must be strict")
        A = 1 + 6 * kappa * P * n0
        epsilon = margin / (8 * K**2 * n0**2 * kappa * A)
        alpha = 2 * kappa - epsilon
        alpha_selection = "rational near-boundary point"

    beta = kappa - alpha / 2
    if not (0 < alpha < 2 * kappa and beta > 0):
        raise AssertionError("optimized alpha is outside the admissible interval")
    rhs_at_onset = K**2 * alpha**2 * n0**2 * (1 + 6 * beta * P * n0)
    if lhs > rhs_at_onset:
        raise AssertionError("selected alpha does not satisfy the onset inequality")

    fixed_alpha = onset_index(K, Cw, P, Rstar, Ce, kappa, s0, alpha)
    if fixed_alpha["onset_index"] != n0:
        raise AssertionError("fixed-alpha search disagrees with optimized onset")
    if n0 > n_min and feasible(n0 - 1):
        raise AssertionError("optimized onset is not minimal")

    return {
        "onset_index": n0,
        "alpha": alpha,
        "beta": beta,
        "alpha_selection": alpha_selection,
        "phase_measure_lower": phase_measure_lower,
        "L3_lower_cubed_at_onset": K * alpha * n0 / 32,
        "physical_time_measure_prefactor": phase_measure_lower,
        "condition_lhs": lhs,
        "optimized_supremum_rhs_at_onset": sup,
        "condition_rhs_at_onset": rhs_at_onset,
        "fixed_alpha_onset_index": fixed_alpha["onset_index"],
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
    print("PASS: monotone rational fixed-alpha onset search")
    print("PASS: L3 lower-cube bound at onset")
    print("PASS:", {k: str(v) for k, v in result.items()})

    # Interior optimum: the exact optimizer improves on alpha=kappa.
    opt_interior = optimal_onset_index("1", "1", "1", "1", "1", "1", "0")
    assert opt_interior["onset_index"] == 11
    assert opt_interior["alpha"] == Fraction(134, 99)
    assert opt_interior["beta"] == Fraction(32, 99)
    assert opt_interior["alpha_selection"] == "interior critical point"
    assert opt_interior["condition_lhs"] <= opt_interior["condition_rhs_at_onset"]
    assert opt_interior["optimized_supremum_rhs_at_onset"] == opt_interior["condition_rhs_at_onset"]

    # The two supremum formulas agree at the transition 3*kappa*P*n=1.
    transition_kappa, transition_P, transition_n = Fraction(1, 3), Fraction(1), 1
    transition_A = 1 + 6 * transition_kappa * transition_P * transition_n
    boundary_sup = 4 * transition_kappa**2 * transition_n**2
    interior_sup = 4 * transition_A**3 / (243 * transition_P**2)
    assert boundary_sup == interior_sup == Fraction(4, 9)
    next_A = 1 + 6 * transition_kappa * transition_P * 2
    next_sup = 4 * next_A**3 / (243 * transition_P**2)
    assert next_sup > interior_sup

    for fixed_alpha in (Fraction(1, 2), Fraction(1), Fraction(3, 2)):
        fixed = onset_index("1", "1", "1", "1", "1", "1", "0", fixed_alpha)
        assert opt_interior["onset_index"] <= fixed["onset_index"]

    # Boundary regime: construct an admissible rational alpha strictly below 2*kappa.
    opt_boundary = optimal_onset_index(
        "1", "1", "1", "1", "1/1000", "1/100", "0"
    )
    assert opt_boundary["onset_index"] == 1
    assert opt_boundary["alpha_selection"] == "rational near-boundary point"
    assert 0 < opt_boundary["alpha"] < Fraction(2, 100)
    assert opt_boundary["beta"] > 0
    assert opt_boundary["condition_lhs"] <= opt_boundary["condition_rhs_at_onset"]
    assert opt_boundary["optimized_supremum_rhs_at_onset"] > opt_boundary["condition_lhs"]
    assert opt_boundary["condition_rhs_at_onset"] >= (
        opt_boundary["optimized_supremum_rhs_at_onset"]
        + opt_boundary["condition_lhs"]
    ) / 2

    # A delayed stability start constrains the optimized index from below.
    opt_late = optimal_onset_index("1", "1", "1", "1", "1", "1", "20")
    assert opt_late["onset_index"] == 20
    assert opt_late["fixed_alpha_onset_index"] == 20

    try:
        optimal_onset_index(1.0, "1", "1", "1", "1", "1", "0")
    except ValueError:
        pass
    else:
        raise AssertionError("optimized onset accepted a floating-point proof input")

    print("PASS: exact global alpha optimization in the interior regime")
    print("PASS: rational admissible alpha construction at the boundary")
    print("PASS: optimized onset is no later than tested fixed-alpha choices")
    print("PASS: interior optimizer:", {k: str(v) for k, v in opt_interior.items()})
    print("PASS: boundary optimizer:", {k: str(v) for k, v in opt_boundary.items()})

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
