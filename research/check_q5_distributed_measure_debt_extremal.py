#!/usr/bin/env python3
"""Exact-rational regression for the measure-driven Riccati debt extremal theorem."""

from fractions import Fraction as F


def require(condition, message):
    """A check that remains active under python -O and python -OO."""
    if not condition:
        raise AssertionError(message)


def terminal_from_atoms(m0, horizon, atoms, kappa=F(1)):
    """Return m(T+) for finite atomic debt, or None if y has a zero by T.

    Linearizing variable: y'=-kappa*m*y, y''=kappa*y*mu.
    Between atoms y is affine; an atom d at t changes y' by kappa*d*y.
    """
    m0, horizon, kappa = F(m0), F(horizon), F(kappa)
    require(horizon >= 0, "negative horizon")
    require(kappa > 0, "kappa must be positive")
    events = sorted((F(t), F(d)) for t, d in atoms)
    y = F(1)
    slope = -kappa * m0
    current = F(0)
    for time, debt in events:
        require(F(0) <= time <= horizon, "impulse time outside [0,T]")
        require(debt >= 0, "negative debt impulse")
        y += slope * (time - current)
        if y <= 0:
            return None
        slope += kappa * debt * y
        current = time
    y += slope * (horizon - current)
    if y <= 0:
        return None
    return -slope / (kappa * y)


def terminal_direct_from_atoms(m0, horizon, atoms, kappa=F(1)):
    """Independent exact recurrence using m -> m/(1-kappa*dt*m)."""
    m0, horizon, kappa = F(m0), F(horizon), F(kappa)
    require(horizon >= 0 and kappa > 0, "invalid horizon or kappa")
    events = sorted((F(t), F(d)) for t, d in atoms)
    m = m0
    current = F(0)
    for time, debt in events:
        require(F(0) <= time <= horizon, "impulse time outside [0,T]")
        require(debt >= 0, "negative debt impulse")
        denominator = 1 - kappa * (time - current) * m
        if denominator <= 0:
            return None
        m = m / denominator - debt
        current = time
    denominator = 1 - kappa * (horizon - current) * m
    if denominator <= 0:
        return None
    return m / denominator


def predicted_minimum(m0, horizon, debt, kappa=F(1)):
    """Return (minimum, extremizing atoms); None means no finite schedule."""
    m0, horizon, debt, kappa = map(F, (m0, horizon, debt, kappa))
    require(horizon >= 0 and debt >= 0 and kappa > 0, "invalid parameters")
    if m0 > 0:
        if debt >= m0:
            atoms = [(F(0), m0), (horizon, debt - m0)]
            return m0 - debt, atoms
        residual = m0 - debt
        if kappa * horizon * residual >= 1:
            return None, None
        return residual / (1 - kappa * horizon * residual), [(F(0), debt)]
    return m0 / (1 - kappa * horizon * m0) - debt, [(horizon, debt)]


def compositions(total, slots):
    """Yield every weak composition of total into slots integer parts."""
    if slots == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in compositions(total - first, slots - 1):
            yield (first,) + tail


def check_parameter_case(m0, horizon, debt, kappa=F(1), units=8):
    expected, extremizer = predicted_minimum(m0, horizon, debt, kappa)
    times = [F(horizon) * F(i, 4) for i in range(5)]
    checked = 0
    for allocation in compositions(units, len(times)):
        atoms = [
            (times[i], F(debt) * F(part, units))
            for i, part in enumerate(allocation)
            if part
        ]
        observed = terminal_from_atoms(m0, horizon, atoms, kappa)
        direct = terminal_direct_from_atoms(m0, horizon, atoms, kappa)
        require(direct == observed, (
            "linearized/direct Riccati recurrence mismatch",
            m0, horizon, debt, kappa, atoms, observed, direct,
        ))
        if F(m0) > 0 and F(debt) < F(m0):
            residual = F(m0) - F(debt)
            for prefix_time in times:
                if F(kappa) * prefix_time * residual < 1:
                    prefix_atoms = [(t, d) for t, d in atoms if t <= prefix_time]
                    prefix = terminal_from_atoms(m0, prefix_time, prefix_atoms, kappa)
                    direct_prefix = terminal_direct_from_atoms(
                        m0, prefix_time, prefix_atoms, kappa
                    )
                    require(prefix == direct_prefix, (
                        "prefix recurrence mismatch", prefix_time, prefix, direct_prefix
                    ))
                    if prefix is not None:
                        barrier = residual / (1 - F(kappa) * prefix_time * residual)
                        require(prefix >= barrier, (
                            "prefix state beats pointwise budget barrier",
                            m0, horizon, debt, kappa, prefix_time, prefix, barrier,
                        ))
        if expected is None:
            require(observed is None, (
                "finite schedule contradicts no-survival case",
                m0, horizon, debt, kappa, atoms, observed,
            ))
        elif observed is not None:
            require(observed >= expected, (
                "schedule beats claimed extremum",
                m0, horizon, debt, kappa, atoms, observed, expected,
            ))
        checked += 1
    if expected is not None:
        attained = terminal_from_atoms(m0, horizon, extremizer, kappa)
        require(attained == expected, (
            "claimed extremizer does not attain formula",
            m0, horizon, debt, kappa, extremizer, attained, expected,
        ))
    return checked


def check_q5_counterexample():
    m0, horizon, debt = F(1, 10), F(8), F(1, 2)
    single = terminal_from_atoms(m0, horizon, [(F(6), debt)])
    split = terminal_from_atoms(
        m0, horizon, [(F(0), F(1, 4)), (horizon, F(1, 4))]
    )
    optimum, atoms = predicted_minimum(m0, horizon, debt)
    endpoint = terminal_from_atoms(m0, horizon, atoms)
    direct_single = terminal_direct_from_atoms(m0, horizon, [(F(6), debt)])
    direct_split = terminal_direct_from_atoms(
        m0, horizon, [(F(0), F(1, 4)), (horizon, F(1, 4))]
    )
    direct_endpoint = terminal_direct_from_atoms(m0, horizon, atoms)
    require(single == direct_single, ("single recurrence agreement", single, direct_single))
    require(split == direct_split, ("split recurrence agreement", split, direct_split))
    require(endpoint == direct_endpoint, ("endpoint recurrence agreement", endpoint, direct_endpoint))
    require(single == -F(1, 6), ("single-impulse witness", single))
    require(split == -F(7, 22), ("split-impulse witness", split))
    require(optimum == -F(2, 5), ("endpoint optimum", optimum))
    require(endpoint == optimum, ("endpoint schedule", endpoint, optimum))
    require(endpoint < split < single, ("strict ordering", endpoint, split, single))


def main():
    cases = [
        (F(1, 10), F(8), F(1, 2), F(1)),       # Q5, D > m0
        (F(1, 2), F(1), F(1, 5), F(1)),        # 0 < D < m0, finite
        (F(1, 10), F(4), F(1, 10), F(1)),      # D = m0
        (F(-1, 10), F(8), F(1, 2), F(1)),      # m0 < 0
        (F(0), F(8), F(1, 2), F(1)),           # m0 = 0
        (F(1), F(2), F(1, 5), F(1)),           # no finite path, strict
        (F(1, 2), F(4), F(1, 4), F(1)),        # no finite path, boundary
        (F(1, 2), F(1), F(1, 5), F(3, 2)),     # general kappa, finite
        (F(1, 10), F(8), F(1, 2), F(3, 2)),    # general kappa, D > m0
    ]
    checked = sum(check_parameter_case(*case) for case in cases)
    check_q5_counterexample()
    print("PASS: %d exact-rational atomic schedules across %d cases" % (
        checked, len(cases)
    ))
    print("PASS: Q5 values single=-1/6, split=-7/22, optimum=-2/5")
    print("PASS: endpoint attainment, all sign/budget regimes, and kappa scaling")


if __name__ == "__main__":
    main()
