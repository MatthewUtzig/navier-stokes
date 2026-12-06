#!/usr/bin/env python3
"""Exact rational regression checks for the axisymmetric 5D eta lift."""
from fractions import Fraction as F
import random


def check_divergence_identity(seed=20261206, trials=1000):
    rng = random.Random(seed)
    for _ in range(trials):
        # Pointwise values of a, ur_r, uz_z, ur/r are constrained by
        # incompressibility: ur_r + ur/r + uz_z = 0.
        a = F(rng.randint(-20, 20), rng.randint(1, 9))
        ur_over_r = a
        ur_r = F(rng.randint(-20, 20), rng.randint(1, 9))
        uz_z = -ur_r - ur_over_r
        # div_5 V = 4a + r*d_r(a) + d_z(uz);
        # r*d_r(a) = d_r(ur) - a.
        div5 = 4*a + ur_r - a + uz_z
        assert div5 == 2*a, (div5, a)


def check_conservative_product_rule(seed=20261206, trials=1000):
    rng = random.Random(seed + 1)
    for _ in range(trials):
        a = F(rng.randint(-20, 20), rng.randint(1, 9))
        eta = F(rng.randint(-20, 20), rng.randint(1, 9))
        adv = F(rng.randint(-20, 20), rng.randint(1, 9))
        div_v_eta = adv + 2*a*eta
        # Advective PDE: eta_t + adv = diffusion + source.
        diffusion = F(rng.randint(-20, 20), rng.randint(1, 9))
        source = F(rng.randint(-20, 20), rng.randint(1, 9))
        eta_t = diffusion + source - adv
        conservative_rhs = diffusion + source + 2*a*eta
        assert eta_t + div_v_eta == conservative_rhs


def check_energy_coefficient(seed=20261206, trials=1000):
    rng = random.Random(seed + 2)
    for _ in range(trials):
        a = F(rng.randint(-20, 20), rng.randint(1, 9))
        eta2 = F(rng.randint(0, 20), rng.randint(1, 9))
        # Conservative transport contributes -1/2 div(V)*eta^2;
        # the +2a eta term contributes +2a eta^2.
        conservative_total = -F(1, 2)*(2*a)*eta2 + 2*a*eta2
        advective_total = a*eta2
        assert conservative_total == advective_total


if __name__ == "__main__":
    check_divergence_identity()
    check_conservative_product_rule()
    check_energy_coefficient()
    print("PASS: 3 exact-rational identity suites (3,000 randomized cases)")
