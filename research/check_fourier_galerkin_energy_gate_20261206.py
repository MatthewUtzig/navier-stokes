#!/usr/bin/env python3
"""Exact Gaussian-rational check of Fourier-Galerkin energy cancellation."""
from fractions import Fraction as F
from itertools import product
Z = (F(0), F(0))
I = (F(0), F(1))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return add(a,neg(b))
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a): return (a[0],-a[1])
def scale(c,a): return (c*a[0],c*a[1])
def dot_int(a,k):
    out=Z
    for j in range(3): out=add(out,scale(F(k[j]),a[j]))
    return out
def dot(a,b):
    out=Z
    for j in range(3): out=add(out,mul(a[j],b[j]))
    return out
def cross_int(k,a):
    return (sub(scale(F(k[1]),a[2]),scale(F(k[2]),a[1])),
            sub(scale(F(k[2]),a[0]),scale(F(k[0]),a[2])),
            sub(scale(F(k[0]),a[1]),scale(F(k[1]),a[0])))
def vadd(a,b): return tuple(add(a[j],b[j]) for j in range(3))
def vscale(c,a): return tuple(scale(c,x) for x in a)
def curl_modes(potential):
    out={}
    for k,a in potential.items():
        q=tuple(mul(I,x) for x in cross_int(k,a))
        out[k]=q
        out[tuple(-x for x in k)]=tuple(conj(x) for x in q)
    return out
def leray(n,v):
    n2=sum(x*x for x in n)
    if n2==0: return v
    nv=dot_int(v,n)
    return tuple(sub(v[j],scale(F(n[j],n2),nv)) for j in range(3))
def galerk_nonlin(q,cutoff=2):
    out={}
    for n in product(range(-cutoff,cutoff+1),repeat=3):
        total=(Z,Z,Z)
        for m in q:
            k=tuple(n[j]-m[j] for j in range(3))
            if k not in q: continue
            coeff=mul(I,dot_int(q[m],k))
            total=vadd(total,tuple(mul(coeff,x) for x in q[k]))
        out[n]=leray(n,total)
    return out
def check_case(potential):
    q=curl_modes(potential)
    for n,v in q.items():
        assert dot_int(v,n)==Z,(n,"divergence")
        nm=tuple(-x for x in n)
        assert q[nm]==tuple(conj(x) for x in v),(n,"reality")
    counts=[]
    for cutoff in (1,2):
        b=galerk_nonlin(q,cutoff=cutoff)
        assert b[(0,0,0)]==(Z,Z,Z),("nonzero convection mean",cutoff)
        pairing=Z
        for n,v in q.items():
            if n in b:
                pairing=add(pairing,dot(tuple(conj(x) for x in v),b[n]))
        assert pairing==Z,("energy pairing",cutoff,pairing)
        for n,v in b.items():
            if n!=(0,0,0): assert dot_int(v,n)==Z,(n,"projection")
        counts.append(len(b))
    return len(q),tuple(counts)
def main():
    potentials=(
      {(1,0,0):(Z,(F(1),F(1)),(F(2),F(0))),
       (0,1,0):((F(1),F(0)),Z,(F(1),F(-1))),
       (0,0,1):((F(1),F(1)),(F(2),F(0)),Z)},
      {(1,1,0):((F(1),F(0)),(F(0),F(1)),(F(2),F(0))),
       (1,0,1):((F(0),F(1)),(F(3),F(0)),(F(1),F(-1))),
       (0,1,1):((F(2),F(0)),(F(1),F(1)),(F(0),F(1)))})
    totals=[check_case(p) for p in potentials]
    print(f"PASS: exact divergence-free and real Fourier fields; cases={len(totals)}")
    print(f"PASS: exact zero mean and energy pairing; mode counts={totals}")
    print("PASS: Leray-projected modes remain divergence-free")
    print("SCOPE: finite-dimensional exact algebra for orthogonal Fourier-Galerkin projection")
    print("LIMIT: no truncation convergence, continuum solution, or blow-up result")
if __name__=="__main__": main()
