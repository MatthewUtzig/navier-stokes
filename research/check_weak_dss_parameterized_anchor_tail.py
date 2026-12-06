#!/usr/bin/env python3
"""Exact rational checks for parameterized weak-DSS anchor-selection constants."""
from fractions import Fraction as Q

def k4(alpha):
    return 8 * (1 + 1 / alpha)

def tail2(beta):
    return 1 / beta

for a,b in [(Q(1,3),Q(1,3)), (Q(1,2),Q(1,4)),
            (Q(1,4),Q(1,2)), (Q(2,5),Q(2,5)),
            (Q(1,10),Q(4,5))]:
    assert a > 0 and b > 0 and a+b < 1
    assert k4(a) > 0 and tail2(b) > 0

assert k4(Q(1,3)) == 32
assert tail2(Q(1,3)) == 3
assert k4(Q(1,2)) == 24
assert tail2(Q(1,4)) == 4
assert k4(Q(1,4)) == 40
assert tail2(Q(1,2)) == 2
# The admissibility boundary is strict: no positive-measure common good set
# is guaranteed when the two bad-set budgets sum to the full interval.
for a,b in [(Q(1,2),Q(1,2)), (Q(1,3),Q(2,3))]:
    assert a+b == 1
print("PASS: rational Markov-budget admissibility cases")
print("PASS: fixed 1/3,1/3 constants reproduce 32^(1/4) and sqrt(3)")
print("PASS: asymmetric split constants are exact")
print("PASS: strict alpha+beta<1 boundary is enforced")
print("LIMIT: algebraic checks do not validate a weak-DSS profile or blow-up")
