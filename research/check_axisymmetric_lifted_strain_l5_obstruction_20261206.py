#!/usr/bin/env python3
"""Check the radial integral asymptotics in the L^5 endpoint obstruction.

Angular factors are fixed positive constants and cancel in the comparison.
This checks the explicit potential-kernel counterexample, not a PDE trajectory.
"""
import math

L0 = 2.0
limits = (10.0, 30.0, 100.0, 300.0, 1000.0)
l5_power = []
potential = []
for Lmax in limits:
    # R=e^(1-L), dR/R=-dL
    # Integral R^4 * (R^-1 L^-1/2)^5 dR = int L^-5/2 dL.
    norm5_to_fifth = (2.0 / 3.0) * (L0 ** -1.5 - Lmax ** -1.5)
    # Integral of |K|*|eta|*R^4 dR has radial factor int L^-1/2 dL.
    value_at_origin = 2.0 * (math.sqrt(Lmax) - math.sqrt(L0))
    l5_power.append(norm5_to_fifth)
    potential.append(value_at_origin)
    print(
        f"Lmax={Lmax:7.1f}  radial_L5^5={norm5_to_fifth:.12f}  "
        f"potential_radial_factor={value_at_origin:.8f}"
    )

assert max(l5_power) - min(l5_power) < 0.24
assert all(b > a for a, b in zip(potential, potential[1:]))
assert potential[-1] / (l5_power[-1] ** 0.2) > 10.0
print("PASS: L5 radial norm stays bounded while potential value diverges.")
