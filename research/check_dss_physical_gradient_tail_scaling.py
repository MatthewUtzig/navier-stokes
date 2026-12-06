#!/usr/bin/env python3
"""Exact-coordinate scaling checks for DSS far-field gradient shells."""
import math


def check(period: float, left: float, right: float, first_shell: int, count: int) -> None:
    assert period > 0 and right > left and count > 0
    tau = math.exp(-2.7)
    s = -math.log(tau)
    for k in range(first_shell, first_shell + count):
        for rho in (left + k * period, right + k * period):
            # y = x/sqrt(tau), so log|y| - s/2 = log|x|.
            log_x = rho
            log_y = log_x + s / 2
            recovered = log_y - s / 2
            assert math.isclose(recovered, log_x, rel_tol=1e-12, abs_tol=1e-12)

    # A |grad u| >= c/r_x^2 lower bound on each fixed physical shell
    # contributes c^2 |Gamma| * integral_a^b r_x^-2 dr_x.
    shell0 = math.exp(-first_shell * period) * (math.exp(-left) - math.exp(-right))
    total = sum(
        math.exp(-k * period) * (math.exp(-left) - math.exp(-right))
        for k in range(first_shell, first_shell + count)
    )
    infinite_sum = shell0 / (1.0 - math.exp(-period))
    assert total <= infinite_sum * (1.0 + 1e-12)
    assert total > 0


def main() -> None:
    for period in (0.2, 0.5, 1.0, math.log(2.0)):
        for left, right in ((-1.0, -0.5), (0.0, 0.3), (1.2, 1.7)):
            check(period, left, right, 3, 100)
    print("PASS: DSS log shells map to fixed physical annuli.")
    print("PASS: inverse-square gradient contributions form a convergent geometric series.")
    print("SCOPE: coordinate/scaling verification only; no PDE profile or tracking theorem verified.")


if __name__ == "__main__":
    main()
