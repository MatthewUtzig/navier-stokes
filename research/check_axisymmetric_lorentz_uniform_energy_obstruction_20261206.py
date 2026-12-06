#!/usr/bin/env python3
"""Check uniform L^(10/7) and L^5 radial costs against divergent potential."""
import math

L0 = 2.0
q = 10.0 / 7.0
N = 20000
energy_values = []
l5_values = []
potential_values = []
for Lmax in (10.0, 30.0, 100.0, 300.0):
    h = (Lmax - L0) / N
    energy_q = 0.0
    for j in range(N):
        L = L0 + (j + 0.5) * h
        # R = exp(1-L), so R^(4-q) dR = exp((1-L)(5-q)) dL.
        energy_q += math.exp((1.0 - L) * (5.0 - q)) * L ** (-q / 2.0) * h
    l5_q = (2.0 / 3.0) * (L0 ** -1.5 - Lmax ** -1.5)
    potential = 2.0 * (math.sqrt(Lmax) - math.sqrt(L0))
    energy_values.append(energy_q)
    l5_values.append(l5_q)
    potential_values.append(potential)
    print(f"Lmax={Lmax:6.1f}: L^(10/7) radial integral={energy_q:.10f}; "
          f"L5^5 radial integral={l5_q:.10f}; potential={potential:.8f}")

assert max(energy_values) - min(energy_values) < 1e-5
assert max(l5_values) - min(l5_values) < 0.03
assert all(b > a for a, b in zip(potential_values, potential_values[1:]))
assert potential_values[-1] / (energy_values[-1] ** (1.0 / q)) > 100.0
print("PASS: kinetic-energy Sobolev input and strong-L5 norms remain bounded; strain potential diverges.")
