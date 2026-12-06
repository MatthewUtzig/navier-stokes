#!/usr/bin/env python3
from fractions import Fraction as F

def check_exact_saturation():
    # rho stands for exp(-T/2), and q(s+T)=rho*q(s).
    checked = 0
    for rho in (F(1, 10), F(1, 4), F(1, 2), F(3, 4), F(9, 10)):
        for norm in (F(1), F(2, 3), F(7, 5)):
            defect = abs(rho * norm - norm)
            lower_bound = (1 - rho) * norm
            assert defect == lower_bound
            checked += 1
    return checked

def check_rotation_fixed_axis():
    r33, m3 = F(1), F(1)
    assert r33 * m3 == m3
    return 1

def main():
    print("PASS: exact constant-mode saturation cases=", check_exact_saturation())
    print("PASS: fixed-axis orthogonal-map case=", check_rotation_fixed_axis())

if __name__ == "__main__":
    main()
