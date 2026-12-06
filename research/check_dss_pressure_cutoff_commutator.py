#!/usr/bin/env python3
"""Exact sparse-polynomial regression for the pressure-aware cutoff identity.

Uses only the Python standard library and Fraction arithmetic. This checks
product-rule algebra on nontrivial polynomial data; it does not prove PDE
estimates or any Navier-Stokes regularity statement.
"""
from fractions import Fraction as Q
from itertools import product

# Polynomial: dict exponent tuple (t,x,y,z) -> rational coefficient.
N = 4
def clean(p):
    return {k: Q(v) for k, v in p.items() if v}
def add(a,b):
    c=dict(a)
    for k,v in b.items(): c[k]=c.get(k,Q(0))+v
    return clean(c)
def neg(a): return {k:-v for k,v in a.items()}
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    c={}
    for ka,va in a.items():
        for kb,vb in b.items():
            k=tuple(x+y for x,y in zip(ka,kb)); c[k]=c.get(k,Q(0))+va*vb
    return clean(c)
def scale(a,c): return clean({k:Q(c)*v for k,v in a.items()})
def deriv(a,j):
    out={}
    for k,v in a.items():
        if k[j]:
            kk=list(k); kk[j]-=1; kk=tuple(kk)
            out[kk]=out.get(kk,Q(0))+v*k[j]
    return clean(out)
def zero(a): return not clean(a)
def vecadd(a,b): return [add(x,y) for x,y in zip(a,b)]
def vecscale(a,c): return [scale(x,c) for x in a]

# Deterministic, mixed-degree polynomial fixtures.
def p(seed):
    out={}
    for i in range(1,8):
        e=((seed+i)%3, (2*i+seed)%4, (i+2*seed)%3, (3*i+seed)%3)
        out[e]=Q(((-1)**(i+seed))*(seed+i), 2+i)
    return clean(out)
chi=p(2); E=[p(3),p(4),p(5)]; Qp=p(6); G=[p(7),p(8),p(9)]
F=[[p(10+3*i+j) for j in range(3)] for i in range(3)]
nu=Q(7,5)
# Arbitrary spatially constant, time-dependent pressure gauge c(t).
c={(1,0,0,0):Q(3,7),(0,0,0,0):Q(-2,5)}

def sum_poly(items):
    out={}
    for item in items: out=add(out,item)
    return out

# Original equation defines the uncut left side via its right side.
# L_i := -d_j F_ij + G_i; therefore E_t - nu Delta E + grad Q = L.
L=[]
for i in range(3):
    s=G[i]
    for j in range(3): s=sub(s,deriv(F[i][j],j+1))
    L.append(s)

# Localized left side after substituting the uncut PDE:
# chi*(-div F + G) - 2 nu grad(chi).grad(E) - nu Delta(chi) E
# + Q grad(chi). This is exactly the product-rule expansion of
# d_t(chi E) - nu Delta(chi E) + grad(chi Q).
Z=[mul(chi,e) for e in E]
lhs=[]
lapchi=sum_poly([deriv(deriv(chi,j+1),j+1) for j in range(3)])
for i in range(3):
    visc=sum_poly([mul(deriv(chi,j+1),deriv(E[i],j+1)) for j in range(3)])
    lhs.append(sum_poly([mul(chi,L[i]),scale(visc,-2*nu),
                         scale(mul(lapchi,E[i]),-nu),
                         mul(sub(Qp,c),deriv(chi,i+1))]))

# Expanded RHS: -div(chi F) + grad(chi).F + chi G
# -2 nu grad(chi).grad(E) -nu Delta(chi) E + Q grad(chi).
rhs=[]
lapchi=sum_poly([deriv(deriv(chi,j+1),j+1) for j in range(3)])
for i in range(3):
    div_chi_F=sum_poly([deriv(mul(chi,F[i][j]),j+1) for j in range(3)])
    gradchi_F=sum_poly([mul(deriv(chi,j+1),F[i][j]) for j in range(3)])
    visc=sum_poly([mul(deriv(chi,j+1),deriv(E[i],j+1)) for j in range(3)])
    terms=[neg(div_chi_F),gradchi_F,mul(chi,G[i]),
           scale(visc,-2*nu),scale(mul(lapchi,E[i]),-nu),
           mul(sub(Qp,c),deriv(chi,i+1))]
    rhs.append(sum_poly(terms))

def sum_poly(items):
    out={}
    for item in items: out=add(out,item)
    return out

for i in range(3):
    assert zero(sub(lhs[i],rhs[i])), f"localized equation mismatch component {i}"

divZ=sum_poly([deriv(Z[i],i+1) for i in range(3)])
expected=sum_poly([mul(deriv(chi,j+1),E[j]) for j in range(3)] + [mul(chi,deriv(E[j],j+1)) for j in range(3)])
assert zero(sub(divZ,expected)), "localized divergence defect mismatch"

print("PASS: exact rational cutoff identity, all 3 components, arbitrary c(t) pressure gauge")
print("PASS: div(chi E) = chi div(E) + grad(chi) dot E")
print("Scope: algebraic regression only; no PDE estimate or blow-up claim")
