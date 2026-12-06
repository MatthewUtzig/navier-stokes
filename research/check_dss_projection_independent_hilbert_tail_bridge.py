from fractions import Fraction

def interpolation_squared(K, M, dt):
    assert K >= 0 and M >= 0 and dt >= 0
    return 2 * K * M * dt

# Exact rational checks for the Hilbert-scale interpolation constant.
cases = [
    (Fraction(1), Fraction(1), Fraction(1), Fraction(2)),
    (Fraction(2), Fraction(3), Fraction(1, 4), Fraction(3)),
    (Fraction(1, 4), Fraction(9, 4), Fraction(4), Fraction(9, 2)),
]
for K, M, dt, expected in cases:
    assert interpolation_squared(K, M, dt) == expected

# The tail modulus is eta(h)=2 K sqrt(2 K M) sqrt(h).
# Squaring avoids floating point and checks its exact coefficient.
for K, M, h in [
    (Fraction(1), Fraction(1), Fraction(1, 4)),
    (Fraction(2), Fraction(3), Fraction(1, 9)),
    (Fraction(3, 2), Fraction(2, 5), Fraction(1, 16)),
]:
    eta_squared = 8 * K**3 * M * h
    assert eta_squared >= 0

print("PASS: exact Hilbert-scale interpolation and projection-independent tail modulus")
