#!/usr/bin/env python3
"""Parameter sanity checks for the conditional critical-L3 tail transfer."""
from math import log


def choose_alpha(kappa: float) -> float:
    if kappa <= 0:
        raise ValueError("kappa must be positive")
    return 0.5 * min(0.5, 2.0 * kappa)


def main():
    checks = 0
    for kappa in (1e-4, 1e-3, 1e-2, 0.05, 0.1, 0.25, 0.5, 1.0, 2.0):
        alpha = choose_alpha(kappa)
        assert 0 < alpha < 0.5
        assert alpha < 2.0 * kappa
        exponent = kappa - alpha / 2.0
        assert exponent > 0
        for tau in (1e-2, 1e-4, 1e-8):
            R = tau ** (-alpha)
            physical_radius = R * tau ** 0.5
            error_bound = tau ** exponent
            assert R > 1.0
            assert physical_radius < 1.0
            assert error_bound < 1.0
            checks += 1
    # The 1/r tail has cubic integral proportional to log R.
    assert log(100.0 / 10.0) > 0
    print(f"PASS: {checks} scaling/exponent sanity checks")
    print("LIMIT: parameter arithmetic only; tail nonvanishing remains an analytic/certificate obligation")


if __name__ == "__main__":
    main()
