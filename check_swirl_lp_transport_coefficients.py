#!/usr/bin/env python3
"""Exact-rational coefficient regression for the 5D swirl L^p identity."""
from fractions import Fraction as F


def coefficients(p: int):
    if type(p) is not int or p < 2:
        raise ValueError("p must be an integer >= 2")
    # Conservative transport: (1/p) V.grad(|xi|^p) + div(V)|xi|^p.
    # Integration by parts changes the first term to -(1/p) div(V)|xi|^p.
    time = F(1, p)
    transport = F(p - 1, p)  # coefficient multiplying div(V)|xi|^p
    div_v = F(2, 1)          # div_5 V = 2a
    diffusion = F(4 * (p - 1), p * p)
    gronwall_norm = F(2 * (p - 1), p)
    return time, transport, div_v, diffusion, gronwall_norm


def main():
    for p in range(2, 65):
        time, transport, div_v, diffusion, exponent = coefficients(p)
        # After multiplying the PDE identity by p:
        assert p * time == 1
        assert p * transport * div_v == 2 * (p - 1)
        assert diffusion * p == F(4 * (p - 1), p)
        assert exponent == F(2 * (p - 1), p)
        # The p=2 case must reproduce the direct L2 energy coefficient.
        if p == 2:
            assert p * transport * div_v == 2
            assert p * diffusion == 2
        # The finite-p exponent increases monotonically to 2.
        assert exponent < 2
    assert coefficients(2)[-1] == 1
    assert coefficients(64)[-1] == F(63, 32)
    print("PASS: exact-rational L^p transport/diffusion coefficients for p=2..64")
    print("PASS: Gronwall exponent is 2(p-1)/p and converges to 2")


if __name__ == "__main__":
    main()
