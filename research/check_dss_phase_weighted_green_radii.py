"""Exact arithmetic for the phase-weighted Green and nonlinear gate example."""
from fractions import Fraction as F

def integral_linear_square(a,b,length):
    return length*(a*a+a*b+b*b)/3

def gate(e,b,g,r):
    return r>0 and min(e,b,g)>=0 and e+b*r+g*r*r<=r and b+2*g*r<1

H=2*integral_linear_square(F(1),F(2),F(1))
assert H==F(14,3)
wcoef=H/4
assert wcoef==F(7,6)
beta2=2*wcoef/4
old2=wcoef*H/4
assert beta2==F(7,12)<1<old2==F(49,36)
gamma2=2*(wcoef/10)**2
assert gamma2==F(49,1800)
assert beta2<F(4,5)**2 and gamma2<F(1,6)**2
assert gate(F(1,50),F(4,5),F(1,6),F(1,8))
assert not gate(F(1,4),F(4,5),F(1,6),F(1,8))
# Boundary invariance is allowed; contraction equality is not.
assert gate(F(1,8),F(1,2),F(0),F(1,4))
assert not gate(F(0),F(1),F(0),F(1))
assert not gate(F(1,4),F(0),F(1),F(1,2))
# Exact weighted/unweighted comparison for positive two-cell fixtures.
n=0
for u in (F(1,4),F(1),F(2),F(3)):
    for v in (F(1,5),F(1),F(3)):
        for a in (F(0),F(1,2),F(1)):
            for b in (F(0),F(1,3),F(2)):
                weighted=u*a*a+v*b*b
                crude=max(u,v)*(a*a+b*b)
                assert weighted<=crude
                n+=1
print(f"PASS exact phase-weighted example, radii positive/negative cases and {n} two-cell fixtures")
