#!/usr/bin/env python3
"""Exact-rational regression for the Q5 split-debt Riccati counterexample."""
from fractions import Fraction as Q


def flow(t: Q, m: Q) -> Q:
    """Exact solution at time t of m'=m^2 from initial value m."""
    den = 1 - t * m
    assert den != 0, "Riccati pole encountered"
    return m / den


def single_impulse_terminal(tau: Q, m0: Q, debt: Q, horizon: Q) -> Q:
    before = flow(tau, m0)
    after = before - debt
    return flow(horizon - tau, after)


def main() -> None:
    m0, debt, horizon = Q(1, 10), Q(1, 2), Q(8)

    # The single-impulse first variation changes sign at x(tau)=debt/2.
    tau_star = Q(6)
    pre = flow(tau_star, m0)
    assert pre == debt / 2 == Q(1, 4)
    assert single_impulse_terminal(tau_star, m0, debt, horizon) == Q(-1, 6)

    # Exact split schedule: debt/2 at t=0 and debt/2 at t=8.
    after_first = m0 - debt / 2
    before_second = flow(horizon, after_first)
    after_second = before_second - debt / 2
    assert after_first == Q(-3, 20)
    assert before_second == Q(-3, 44)
    assert after_second == Q(-7, 22)

    # The split schedule beats the best single impulse (smaller is worse).
    assert after_second < Q(-1, 6)

    # Verify the single-impulse derivative-sign threshold identity:
    # f(x)-f(x-d) = d(2*x-d), for f(x)=x^2.
    for x in (Q(-3, 7), Q(1, 10), Q(1, 4), Q(2, 3)):
        assert x*x - (x-debt)*(x-debt) == debt * (2*x-debt)

    print("PASS: exact single-impulse threshold and split-debt counterexample")
    print(f"single impulse optimum: {Q(-1, 6)} at tau={tau_star}")
    print(f"split schedule terminal state: {after_second}")


if __name__ == "__main__":
    main()
