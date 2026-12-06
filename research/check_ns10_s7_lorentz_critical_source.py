#!/usr/bin/env python3
"""Exact exponent checks for the Lorentz-critical Q4 source estimate."""
from fractions import Fraction as F


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def main():
    d, q_target = F(5), F(5, 3)
    pairs = [(F(2), F(5, 3)), (F(3), F(3, 2)), (F(8), F(4, 3))]
    for p, r in pairs:
        require(F(5)/r + F(2)/p == 4, f"critical scaling failed: {(p,r)}")
        alpha = F(5)/(2*r) - 1
        require(alpha == 1 - F(1)/p, f"kernel endpoint failed: {(p,r)}")
        source_scaling = F(5) - F(5)/r - F(2)/p
        require(source_scaling == 1, f"source-target scaling mismatch: {(p,r)}")

    # Target quotient q_lambda=lambda^4 q(lambda^2 t,lambda x).
    target_scaling = F(4) - d/q_target
    require(target_scaling == 1, "target L5/3 scaling must be lambda^1")

    # Energy-class f=F^2 in L2_t L5/4 scales like lambda^0, not lambda^1.
    energy_source_scaling = F(5) - F(5)/(F(5,4)) - F(2)/2
    require(energy_source_scaling == 0, "energy source scaling mismatch")

    # p=2, r=5/3 gives alpha=1/2 and p'=2.
    require(F(5)/(2*F(5,3))-1 == F(1,2), "L2 endpoint kernel exponent")
    print("PASS: three critical (p,r) pairs and weak-Lorentz endpoint")
    print("PASS: source/target parabolic scaling")
    print("PASS: energy-class L2 L5/4 is below the pointwise critical scaling")


if __name__ == "__main__":
    main()
