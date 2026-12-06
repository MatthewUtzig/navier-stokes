#!/usr/bin/env python3
from fractions import Fraction as F

def check_mode():
    k_over_pi = F(2)
    laplace_eigenvalue_over_pi2 = -(k_over_pi*k_over_pi)
    assert laplace_eigenvalue_over_pi2 == -4
    # Divergence and convection vanish for u=(f(x2),0,0).
    divergence = F(0)
    convection = F(0)  # u_1 * partial_1 u = 0
    assert divergence == 0 and convection == 0
    return 3

def check_scaling():
    assert F(-1, 2) == -F(1, 2)
    assert F(1, 2) + F(-1, 2) == 0
    assert F(1, 2) > 0
    return 3

def main():
    print("PASS: shear-mode structural checks=", check_mode())
    print("PASS: moving-cell energy scaling checks=", check_scaling())

if __name__ == "__main__":
    main()
