#!/usr/bin/env python3
"""Exact rational check of the similarity-drift/dilation cancellation."""
from fractions import Fraction

# chi(z) = 1 - 10 z^3 + 15 z^4 - 6 z^5 on the transition z in [0, 1].
chi = [1, 0, 0, -10, 15, -6]
square = [
    sum(chi[i] * chi[k - i] for i in range(len(chi))
        if 0 <= k - i < len(chi))
    for k in range(2 * len(chi) - 1)
]

# Integral of chi^2 over rho in [0, 2]: the core contributes one.
transition_integral = sum(
    (Fraction(c, k + 1) for k, c in enumerate(square)), Fraction()
)
I = Fraction(1) + transition_integral
assert I == Fraction(643, 462), I

# On rho=1+z, d/d rho = d/dz. Integrate rho * d(chi^2)/d rho.
derivative = [Fraction(k * square[k]) for k in range(1, len(square))]
J_direct = (
    sum((c / (k + 1) for k, c in enumerate(derivative)), Fraction())
    + sum((c / (k + 2) for k, c in enumerate(derivative)), Fraction())
)

# Integration by parts: [rho chi^2]_1^2 - integral_1^2 chi^2.
J_parts = -Fraction(1) - transition_integral
assert J_direct == J_parts == -I, (J_direct, J_parts, I)

volume_coefficient = -I / 4
dilation_coefficient = -J_direct / 4
combined_coefficient = volume_coefficient + dilation_coefficient
assert combined_coefficient == 0, combined_coefficient

print(f"I_chi = {I}")
print(f"J_chi = integral rho*(chi^2)' = {J_direct}")
print(f"volume coefficient = {volume_coefficient}")
print(f"dilation coefficient = {dilation_coefficient}")
print(f"combined coefficient = {combined_coefficient}")
print("PASS: the order-R similarity-drift and dilation coefficients cancel exactly")
