#!/usr/bin/env python3
"""High-precision regression for bounded-rate two-endpoint Riccati pulses."""

from decimal import Decimal, localcontext


def dec(value):
    return value if isinstance(value, Decimal) else Decimal(str(value))


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def tanh(x):
    e = (2 * x).exp()
    return (e - 1) / (e + 1)


def atanh(x):
    if not (-1 < x < 1):
        raise ValueError("atanh argument must lie strictly between -1 and 1")
    return ((1 + x) / (1 - x)).ln() / 2


def pulse_tanh(x, debt, kappa, cap):
    q = (cap / kappa).sqrt()
    z = debt * (kappa / cap).sqrt()
    return q * tanh(atanh(x / q) - z)


def pulse_linearized(x, debt, kappa, cap):
    """Independent 2x2 hyperbolic-flow formula for the same constant pulse."""
    q = (cap / kappa).sqrt()
    z = debt * (kappa / cap).sqrt()
    ep, em = z.exp(), (-z).exp()
    sinh, cosh = (ep - em) / 2, (ep + em) / 2
    denominator = cosh - (x / q) * sinh
    if denominator <= 0:
        raise ValueError("linearized profile reached a zero")
    return (x * cosh - q * sinh) / denominator


def free_flow(x, duration, kappa):
    denominator = 1 - kappa * duration * x
    if denominator <= 0:
        raise ValueError("free Riccati segment has a pole")
    return x / denominator


def two_pulse_terminal(kappa, m0, b, horizon, cap):
    kappa, m0, b, horizon, cap = map(dec, (kappa, m0, b, horizon, cap))
    total = m0 + b
    if kappa <= 0 or m0 <= 0 or b < 0 or horizon <= 0:
        raise ValueError("require kappa,m0,T>0 and b>=0")
    if cap <= total / horizon:
        raise ValueError("endpoint pulses overlap")
    q = (cap / kappa).sqrt()
    if q <= m0:
        raise ValueError("initial state is outside the pulse chart")
    first = pulse_tanh(m0, m0, kappa, cap)
    gap = horizon - total / cap
    middle = free_flow(first, gap, kappa)
    if middle >= q:
        raise ValueError("middle state is outside the terminal pulse chart")
    terminal = middle if b == 0 else pulse_tanh(middle, b, kappa, cap)
    return first, middle, terminal, gap


def check_independent_pulse_formulas():
    kappa, cap = dec("1.3"), dec("4096")
    for x in map(dec, ("-0.2", "0", "0.1", "0.3")):
        for debt in map(dec, ("0", "0.1", "0.4")):
            a = pulse_tanh(x, debt, kappa, cap)
            b = pulse_linearized(x, debt, kappa, cap)
            require(abs(a - b) < dec("1e-60"), (x, debt, a, b))


def check_q5_two_atom_limit():
    kappa, m0, b, horizon = map(dec, ("1", "0.1", "0.4", "8"))
    expected = kappa * (m0**3 + b**3) / 3
    caps = list(map(dec, ("100", "400", "1600", "6400", "25600", "102400")))
    errors = []
    for cap in caps:
        first, middle, terminal, gap = two_pulse_terminal(kappa, m0, b, horizon, cap)
        total = m0 + b
        require(cap * (m0 / cap + b / cap) == total, "pulse mass does not equal D")
        require(gap > 0 and first > 0 and middle > 0, "pulse gap or intermediate state invalid")
        require(terminal > -b, "terminal correction should be positive for tested caps")
        errors.append(terminal + b)
    require(all(errors[i + 1] < errors[i] for i in range(len(errors) - 1)), "terminal errors did not decrease")
    scaled = caps[-1] * errors[-1]
    require(abs(scaled - expected) < dec("0.0001"), (scaled, expected))
    require(errors[-1] < dec("0.000001"), "terminal approximation error too large")
    print("Q5 two-atom limit:", "terminal", terminal, "error", errors[-1])
    print("first-order coefficient:", "observed", scaled, "predicted", expected)


def check_horizon_independence():
    kappa, m0, b, cap = map(dec, ("1", "0.1", "0.4", "1000000"))
    predicted = kappa * (m0**3 + b**3) / 3
    scaled = []
    for horizon in map(dec, ("4", "8", "16")):
        _, _, terminal, _ = two_pulse_terminal(kappa, m0, b, horizon, cap)
        scaled.append(cap * (terminal + b))
    require(max(scaled) - min(scaled) < dec("0.00001"), scaled)
    require(max(abs(x - predicted) for x in scaled) < dec("0.00001"), (scaled, predicted))


def check_empty_terminal_pulse():
    kappa, m0, horizon, cap = map(dec, ("1.5", "0.25", "2", "100000"))
    _, _, terminal, _ = two_pulse_terminal(kappa, m0, dec("0"), horizon, cap)
    predicted = kappa * m0**3 / 3
    require(terminal > 0, "empty terminal pulse should leave a positive first-order residual")
    require(abs(cap * terminal - predicted) < dec("0.000001"), "empty terminal pulse asymptotic mismatch")
    print("empty terminal pulse:", "scaled error", cap * terminal, "predicted", predicted)


def main():
    with localcontext() as ctx:
        ctx.prec = 75
        check_independent_pulse_formulas()
        check_q5_two_atom_limit()
        check_horizon_independence()
        check_empty_terminal_pulse()
    print("PASS: bounded-rate two-endpoint Riccati regression")


if __name__ == "__main__":
    main()
