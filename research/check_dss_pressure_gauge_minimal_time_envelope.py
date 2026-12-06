#!/usr/bin/env python3
"""Exact rational exponent checks for the weaker DSS pressure-envelope hypothesis."""
from fractions import Fraction as Q

def integrable_power(exponent):
    return exponent < 1

# Example: A0,A1 in L2, but Agamma not in L2; A0*Agamma is in L1.
a,b,g=Q(1,4),Q(1,4),Q(2,3)
assert integrable_power(2*a)
assert integrable_power(2*b)
assert integrable_power(a+g)
assert not integrable_power(2*g)
# The old sufficient assumption Agamma in L2 fails, while the new product
# envelope K=A0^2+A1^2+A0*Agamma remains integrable.
assert 2*g == Q(4,3) > 1
assert a+g == Q(11,12) < 1
# General admissibility boundary for power-law envelopes.
for a,b,g in [(Q(1,10),Q(2,5),Q(7,10)),
              (Q(2,5),Q(1,4),Q(1,2)),
              (Q(1,3),Q(1,3),Q(1,2))]:
    assert 2*a < 1 and 2*b < 1 and a+g < 1
print("PASS: new product envelope admits Agamma outside L2")
print("PASS: A0 and A1 remain L2 and hence L1 on bounded intervals")
print("PASS: all three required K terms are integrable in rational examples")
print("LIMIT: exponent checks do not establish a weak-DSS solution")
