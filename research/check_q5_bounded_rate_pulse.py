#!/usr/bin/env python3
"""Floating-point regression for the exact bounded-rate Riccati pulse."""
import math

def pulse_terminal(m0, debt, horizon, kappa, cap):
    q = math.sqrt(cap / kappa)
    assert q > m0
    delta = debt / cap
    theta = math.atanh(m0 / q) - debt * math.sqrt(kappa / cap)
    m_delta = q * math.tanh(theta)
    denom = 1.0 - kappa * (horizon - delta) * m_delta
    if denom <= 0:
        return None
    return m_delta / denom

def impulse_terminal(m0, debt, horizon, kappa):
    b = m0 - debt
    denom = 1.0 - kappa * horizon * b
    if denom <= 0:
        return None
    return b / denom

def main():
    m0, debt, horizon, kappa = 1.0, 0.2, 0.5, 1.0
    target = impulse_terminal(m0, debt, horizon, kappa)
    assert target is not None
    previous = None
    for cap in (100, 400, 1600, 6400, 25600, 102400):
        got = pulse_terminal(m0, debt, horizon, kappa, cap)
        assert got is not None and abs(got-target) < 1e-2
        error = abs(got-target)
        if previous is not None:
            assert error < previous
        previous = error
        print("L=%-7d m(T)=%.12f error=%.6e L*error=%.6e" %
              (cap, got, error, cap*error))
    print("PASS: bounded-rate pulse converges to endpoint-atom value")

if __name__ == "__main__":
    main()
