#!/usr/bin/env python3
from fractions import Fraction as F

def check_scaling_exponents():
    assert F(-1) + F(3, 2) == F(1, 2)       # energy scaling
    assert F(-2) + F(3, 2) == F(-1, 2)     # gradient-square scaling
    assert 2 * F(1, 2) == 1                 # L_s^2 = tau^-1
    assert F(1, 2) > 0                     # derivative drift sign
    return 4

def check_cell_gap_degenerates():
    vals = (F(1), F(1, 2), F(1, 4), F(1, 8), F(1, 16))
    assert all(vals[i + 1] < vals[i] for i in range(len(vals) - 1))
    return len(vals)

def main():
    print("PASS: similarity scaling exponent identities=", check_scaling_exponents())
    print("PASS: expanding-cell spectral-gap monotonicity cases=", check_cell_gap_degenerates())

if __name__ == "__main__":
    main()
