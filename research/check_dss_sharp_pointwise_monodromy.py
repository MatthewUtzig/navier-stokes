"""Exact rational regression for pointwise monodromy Green algebra."""
from fractions import Fraction as Q

def tr(a): return tuple(zip(*a))
def mm(a,b): return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in tr(b)) for row in a)
def scale(a,k): return tuple(tuple(k*x for x in row) for row in a)
def add(a,b): return tuple(tuple(x+y for x,y in zip(ar,br)) for ar,br in zip(a,b))
I=((Q(1),Q(0)),(Q(0),Q(1)))
n=0
for t in (Q(0),Q(1,7),Q(1,2),Q(1),Q(2),Q(5)):
    u=(1-t*t)/(1+t*t); v=2*t/(1+t*t)
    M=((u,-v),(v,u))
    assert mm(M,tr(M))==I
    for r in (Q(1,4),Q(1,2),Q(1),Q(2),Q(4)):
        d2=1+r*r-2*r*u
        if not d2: continue
        A=add(I,scale(M,-r))
        assert mm(A,tr(A))==scale(I,d2)
        inv=scale(tr(A),1/d2)
        assert mm(A,inv)==I
        for a,b in ((Q(1),Q(2)),(Q(2,3),Q(5,7)),(Q(0),Q(1))):
            # Synthetic orthogonal Green blocks: T T*=J I.
            T=tuple(x+y for x,y in zip(scale(I,a),scale(M,b)))
            J=a*a+b*b
            assert mm(T,tr(T))==scale(I,J)
            E=mm(inv,T)
            assert mm(E,tr(E))==scale(I,J/d2)
            # Unnormalized maximizer E*e1 gives exact squared ratio.
            f=E[0]; y=tuple(sum(x*z for x,z in zip(row,f)) for row in E)
            assert sum(x*x for x in y)==(J/d2)*sum(x*x for x in f)
            n+=1
# Integral of (t/S-1/2)^2, and compatibility of this extremizing forcing.
for S in (Q(1,3),Q(1),Q(7,2),Q(12)):
    assert S/2-S/2==0
    assert S/3-S/2+S/4==S/12
    n+=1
print(f"PASS {n} exact rational fixtures; finite algebra and kernel moments only")
