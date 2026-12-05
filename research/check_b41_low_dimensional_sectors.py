#!/usr/bin/env python3
"""Exact robust B.41 lower-form positivity for trial dimensions one/two."""
from fractions import Fraction as F
from functools import cmp_to_key

from check_b41_box_vertex_positivity import rat, HARD_WORK_CAP


def dot(a,b):
    return sum((x*y for x,y in zip(a,b)), F(0))


def sign(a):
    return -1 if a < 0 else 1


def cross(a,b):
    return a[0]*b[1]-a[1]*b[0]


def ray(a):
    """Perpendicular ray in [0,pi), normalized for exact deduplication."""
    x,y = -a[1],a[0]
    if not x and not y:
        return None
    if y < 0 or (y == 0 and x < 0):
        x,y = -x,-y
    scale = max(abs(x),abs(y))
    return (x/scale,y/scale)


def strict_copositive(a,b,c):
    """Positive on the closed nonnegative quadrant except at zero."""
    return a > 0 and c > 0 and (b >= 0 or b*b < a*c)


def certify(diagonal,basis,columns,*,eta=0):
    """Exact iff test for the independent box on a fixed basis, k<=2."""
    d = list(map(rat,diagonal))
    n = len(d)
    eta = rat(eta)
    if not n or min(d)<=0 or len(basis)!=n or eta<0:
        raise ValueError("invalid diagonal, basis height or margin")
    k = len(basis[0])
    if k not in (1,2) or k>n or any(len(row)!=k for row in basis):
        raise ValueError("trial dimension must be one or two")
    m = len(columns)
    # Conservative count includes sorting and all candidate sector work.
    # It is an operation-count guard, not a bit-complexity guarantee.
    cap = (n+m+2)*(n+m+2 + 4*n*(m+1)+8*m+16)
    if cap > HARD_WORK_CAP:
        raise ValueError("arithmetic work budget exceeded")
    K = [tuple(map(rat,row)) for row in basis]
    B,R = [],[]
    for col in columns:
        if len(col)!=n:
            raise ValueError("invalid column height")
        center,radius = [],[]
        for pair in col:
            if len(pair)!=2:
                raise ValueError("invalid interval")
            lo,hi = map(rat,pair)
            if lo>hi:
                raise ValueError("reversed interval")
            center.append((lo+hi)/2)
            radius.append((hi-lo)/2)
        B.append(tuple(dot(center,[row[i] for row in K]) for i in range(k)))
        R.append(radius)
    G = [[sum((d[h]*K[h][i]*K[h][j] for h in range(n)), F(0))
          -(eta if i==j else 0) for j in range(k)] for i in range(k)]
    if k==1:
        loss = sum(((abs(b[0])+sum((r*abs(row[0]) for r,row in zip(rs,K)),F(0)))**2
                    for b,rs in zip(B,R)),F(0))
        margin = G[0][0]-loss
        if margin<=0:
            raise ValueError("nonpositive robust scalar margin")
        return {"dimension":1,"sectors":1,"eta":eta,"scalar_margin":margin}

    # Two axes ensure angular widths <= pi/2, even for no nonzero forms.
    rays = {(F(1),F(0)),(F(0),F(1))}
    for a in K+B:
        r = ray(a)
        if r is not None:
            rays.add(r)
    def compare(u,v):
        det = cross(u,v)
        return -1 if det>0 else (1 if det<0 else 0)
    ordered = sorted(rays,key=cmp_to_key(compare))+[(F(-1),F(0))]
    for u,v in zip(ordered,ordered[1:]):
        if cross(u,v)<=0:
            raise ArithmeticError("invalid sector order")
        w = tuple(x+y for x,y in zip(u,v))
        s = [sign(dot(row,w)) for row in K]
        H = [row[:] for row in G]
        for b,rs in zip(B,R):
            t = sign(dot(b,w))
            a = [t*b[i]+sum((r*sg*row[i] for r,sg,row in zip(rs,s,K)),F(0))
                 for i in range(2)]
            for i in range(2):
                for j in range(2):
                    H[i][j] -= a[i]*a[j]
        def form(x,y):
            return sum((x[i]*H[i][j]*y[j] for i in range(2)
                        for j in range(2)),F(0))
        A,C = form(u,u),form(v,v)
        D = form(u,v)
        if not strict_copositive(A,D,C):
            raise ValueError("nonpositive robust sector margin")
    return {"dimension":2,"sectors":len(ordered)-1,"eta":eta}
