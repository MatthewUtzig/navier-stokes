"""Exact rational fixtures for the residual phase-gap scalar reduction."""
from fractions import Fraction as Q

def gap(l,u,c):
    if not 0<l<=u or not -1<=c<=1: raise ValueError("invalid interval")
    x=min(u,max(l,c))
    return x,1+x*x-2*x*c

l,u,c=Q(9,10),Q(11,10),Q(1,10)
assert gap(l,u,c)==(Q(9,10),Q(163,100))
assert Q(5,4)**2<=gap(l,u,c)[1]
# Interior vertex example: endpoint-only minimization is unsound.
l,u,c=Q(1,4),Q(3,4),Q(1,2)
assert gap(l,u,c)==(Q(1,2),Q(3,4))
assert all(1+r*r-2*r*c>Q(3,4) for r in (l,u))
n=0
for l,u in ((Q(1,4),Q(3,4)),(Q(9,10),Q(11,10)),(Q(2),Q(3))):
    for c in (Q(-1),Q(-1,2),Q(0),Q(1,3),Q(1,2),Q(1)):
        x,L=gap(l,u,c)
        for i in range(21):
            r=l+(u-l)*i/20
            assert 1+r*r-2*r*c>=L>=0
            n+=1
# Rational unit rotations verify the exact Gram identity and interval bound.
for t in (Q(0),Q(1,5),Q(1,2),Q(1),Q(2),Q(5)):
    a=(1-t*t)/(1+t*t); b=2*t/(1+t*t)
    assert a*a+b*b==1
    for r in (Q(1,4),Q(1,2),Q(1),Q(2)):
        assert (1-r*a)**2+(r*b)**2==1+r*r-2*r*a
        # h=a for exact planar Herm(Mhat); residual allowance only weakens bound.
        c=min(Q(1),a+Q(1,10))
        assert 1+r*r-2*r*c<=1+r*r-2*r*a
        n+=1
# Row-sum majorant identity for rational real symmetric H.
a,b,d=Q(-1,3),Q(2,5),Q(1,7)
h=max(a+abs(b),d+abs(b))
for x in range(-3,4):
    for y in range(-3,4):
        assert a*x*x+2*b*x*y+d*y*y<=h*(x*x+y*y)
        n+=1
# Reverse triangle bound uses the norm of true M, not ||Mhat||.
r0=Q(1); eta=Q(1,10); eps=Q(1,10); d0=Q(7,5)
assert d0-eps-r0*eta==Q(6,5)
print(f"PASS {n} exact rational phase-gap fixtures; continuous residual bounds not instantiated")
