#!/usr/bin/env python3
"""Bounded exact B.41 robust positivity using sign-stable pointed cones."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

from check_b41_box_vertex_positivity import rat, HARD_WORK_CAP
from check_b41_low_dimensional_sectors import dot, sign

MAX_DIM = 6
MAX_CONES = 256
MAX_RAYS = 64


class Budget:
    def __init__(self):
        self.used = 0

    def charge(self, cost):
        self.used += cost
        if self.used > HARD_WORK_CAP:
            raise ValueError("arithmetic work budget exceeded")


def unit(v):
    scale = sum(map(abs,v))
    if not scale:
        raise ArithmeticError("zero generator")
    return tuple(x/scale for x in v)


def canonical_form(v):
    if not any(v):
        return None
    v = unit(v)
    return v if next(x for x in v if x) > 0 else tuple(-x for x in v)


def prune_rank_three(rays,budget):
    """Exact convex hull in the L1-normalized orthant cross-section."""
    # The omitted coordinate is fixed by the other two and the orthant.
    # Thus planar convex combinations lift uniquely to the original rays.
    budget.charge(32*len(rays)*(1+len(rays).bit_length()))
    pts=sorted(rays)
    if len(pts)<=2:
        return tuple(pts)
    def cross(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    def chain(seq):
        out=[]
        for p in seq:
            while len(out)>=2 and cross(out[-2],out[-1],p)<=0:
                out.pop()
            out.append(p)
        return out
    lo=chain(pts)
    hi=chain(reversed(pts))
    return tuple(sorted(set(lo[:-1]+hi[:-1])))


def split_cone(rays,h,budget):
    """Exact generator sets for the closed positive/negative cuts."""
    k = len(h)
    budget.charge(k*len(rays)+1)
    pos,neg,zero = [],[],[]
    for r in rays:
        a=dot(h,r)
        if a>0:
            pos.append((r,a))
        elif a<0:
            neg.append((r,a))
        else:
            zero.append(r)
    if not pos or not neg:
        return [rays]  # the whole cone lies on one closed side
    budget.charge(4*k*len(pos)*len(neg))
    pset = set(zero)|{r for r,a in pos}
    nset = set(zero)|{r for r,a in neg}
    for p,a in pos:
        for q,b in neg:
            r=unit(tuple(a*y-b*x for x,y in zip(p,q)))
            pset.add(r)
            nset.add(r)
            if k!=3 and max(len(pset),len(nset))>MAX_RAYS:
                raise ValueError("cone ray budget exceeded")
    # In dimension three the normalized section is a planar polygon.
    # Intermediate candidates are bounded by MAX_RAYS^2+MAX_RAYS,
    # and pair generation plus hull pruning are charged to the budget.
    if k==3:
        pset=prune_rank_three(pset,budget)
        nset=prune_rank_three(nset,budget)
    if max(len(pset),len(nset))>MAX_RAYS:
        raise ValueError("cone ray budget exceeded")
    return [tuple(sorted(pset)),tuple(sorted(nset))]


def solve_square(A,b):
    """Exact Gauss-Jordan; None for a singular coefficient matrix."""
    aug=[list(row)+[rhs] for row,rhs in zip(A,b)]
    n=len(aug)
    for j in range(n):
        pivot=next((i for i in range(j,n) if aug[i][j]),None)
        if pivot is None:
            return None
        aug[j],aug[pivot]=aug[pivot],aug[j]
        v=aug[j][j]
        aug[j]=[x/v for x in aug[j]]
        for i in range(n):
            if i!=j and aug[i][j]:
                v=aug[i][j]
                aug[i]=[x-v*y for x,y in zip(aug[i],aug[j])]
    return [row[-1] for row in aug]


def check_supports(A,k,budget):
    """Reject nonpositive values on supports <=k, even with singular KKT."""
    n=len(A)
    limit=min(k,n)
    budget.charge(sum(comb(n,s)*8*(s+1)**3 for s in range(1,limit+1)))
    tested=0
    for s in range(1,limit+1):
        for I in combinations(range(n),s):
            KKT=[[A[i][j] for j in I]+[F(-1)] for i in I]
            KKT.append([F(1)]*s+[F(0)])
            sol=solve_square(KKT,[F(0)]*s+[F(1)])
            tested+=1
            if sol is not None and all(v>0 for v in sol[:-1]) and sol[-1]<=0:
                raise ValueError("nonpositive cone support margin")
    return tested


def certify(diagonal,basis,columns,*,eta=0):
    """Exact iff test if completed; caps are inconclusive, never acceptance."""
    d=list(map(rat,diagonal))
    n=len(d)
    eta=rat(eta)
    if not n or min(d)<=0 or len(basis)!=n or eta<0:
        raise ValueError("invalid diagonal, basis height or margin")
    k=len(basis[0])
    if not 1<=k<=min(n,MAX_DIM) or any(len(row)!=k for row in basis):
        raise ValueError("unsupported trial dimension")
    m=len(columns)
    budget=Budget()
    budget.charge(n*k*k + 4*n*(m+1)*k + m*k*k + 1)
    K=[tuple(map(rat,row)) for row in basis]
    B,R=[],[]
    for col in columns:
        if len(col)!=n:
            raise ValueError("invalid column height")
        center,radius=[],[]
        for pair in col:
            if len(pair)!=2:
                raise ValueError("invalid interval")
            lo,hi=map(rat,pair)
            if lo>hi:
                raise ValueError("reversed interval")
            center.append((lo+hi)/2)
            radius.append((hi-lo)/2)
        B.append(tuple(dot(center,[row[i] for row in K]) for i in range(k)))
        R.append(radius)
    G=[[sum((d[h]*K[h][i]*K[h][j] for h in range(n)),F(0))
        -(eta if i==j else 0) for j in range(k)] for i in range(k)]
    # Central symmetry; first coordinate >=0 orthants suffice.
    cones=[]
    for signs in product((-1,1),repeat=k-1):
        s=(1,)+signs
        cones.append(tuple(tuple(F(s[i] if i==j else 0) for j in range(k))
                           for i in range(k)))
    forms={canonical_form(v) for v in K+B}
    forms.discard(None)
    for h in sorted(forms):
        next_cones=[]
        for rays in cones:
            next_cones.extend(split_cone(rays,h,budget))
            if len(next_cones)>MAX_CONES:
                raise ValueError("cone count budget exceeded")
        cones=next_cones

    supports=0
    peak_rays=0
    for rays in cones:
        nr=len(rays)
        peak_rays=max(peak_rays,nr)
        budget.charge(k*(nr+n+m)+4*m*n*k+m*k*k+nr*nr*k*k+1)
        w=tuple(sum((r[i] for r in rays),F(0)) for i in range(k))
        s=[sign(dot(row,w)) for row in K]
        H=[row[:] for row in G]
        for b,rs in zip(B,R):
            t=sign(dot(b,w))
            a=[t*b[i]+sum((r*sg*row[i] for r,sg,row in zip(rs,s,K)),F(0))
               for i in range(k)]
            for i in range(k):
                for j in range(k):
                    H[i][j]-=a[i]*a[j]
        A=[[sum((u[i]*H[i][j]*v[j] for i in range(k) for j in range(k)),F(0))
            for v in rays] for u in rays]
        supports+=check_supports(A,k,budget)
    return {"dimension":k,"eta":eta,"cones":len(cones),
            "max_rays":peak_rays,"support_systems":supports,
            "operation_budget_used":budget.used}
