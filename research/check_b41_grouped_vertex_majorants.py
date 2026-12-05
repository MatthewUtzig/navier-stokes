#!/usr/bin/env python3
"""Conditional B.41 grouped vertex majorants, exact reference checker."""
from fractions import Fraction as F
from itertools import product
from check_b41_box_vertex_positivity import rat, positive_pivots

HARD_VERTEX_CAP = 4096
HARD_WORK_CAP = 2_000_000


def require_psd(a):
    """Exact PSD on a symmetric rational matrix, allowing zero pivots."""
    a = [row[:] for row in a]
    for i in range(len(a)):
        p = a[i][i]
        if p < 0:
            raise ValueError("negative majorant pivot")
        if p == 0:
            if any(a[i][j] != 0 for j in range(i+1,len(a))):
                raise ValueError("nonzero row at zero majorant pivot")
            continue
        for j in range(i+1,len(a)):
            for h in range(i+1,len(a)):
                a[j][h] -= a[j][i]*a[i][h]/p


def certify_grouped(diagonal, basis, columns, groups, *, eta=0,
                    max_total_vertices=4096):
    """Groups are pairs (column index list, symmetric rational majorant).

    Requires partition coverage, exact PSD of each vertex majorant,
    and strict positivity of the aggregate residual. Assumes B.41 inputs.
    """
    if type(max_total_vertices) is not int or not 1 <= max_total_vertices <= HARD_VERTEX_CAP:
        raise ValueError("invalid total vertex budget")
    d = list(map(rat,diagonal))
    n = len(d)
    e = rat(eta)
    if not n or min(d) <= 0 or len(basis) != n or e < 0:
        raise ValueError("invalid diagonal, basis or margin")
    k = len(basis[0])
    if not 1 <= k <= n or any(len(row)!=k for row in basis):
        raise ValueError("invalid basis width")
    K = [list(map(rat,row)) for row in basis]
    cols = []
    for col in columns:
        if len(col)!=n:
            raise ValueError("invalid column height")
        parsed = []
        for pair in col:
            if len(pair)!=2:
                raise ValueError("invalid interval")
            lo,hi = map(rat,pair)
            if lo>hi:
                raise ValueError("reversed interval")
            parsed.append((lo,hi))
        cols.append(parsed)
    seen = set()
    plans = []
    total = 0
    work = n*k*k + k*k*k
    for indices, majorant in groups:
        if not indices:
            raise ValueError("empty group")
        for j in indices:
            if type(j) is not int or not 0<=j<len(cols) or j in seen:
                raise ValueError("invalid or duplicate column index")
            seen.add(j)
        if len(majorant)!=k or any(len(row)!=k for row in majorant):
            raise ValueError("invalid majorant shape")
        M = [list(map(rat,row)) for row in majorant]
        if any(M[i][j]!=M[j][i] for i in range(k) for j in range(k)):
            raise ValueError("nonsymmetric majorant")
        box = [cols[j] for j in indices]
        active = [(j,i) for j,col in enumerate(box) for i,(lo,hi) in enumerate(col) if lo!=hi]
        if len(active)>max_total_vertices.bit_length()-1:
            raise ValueError("group vertex budget exceeded")
        count=1<<len(active)
        total+=count
        work+=count*(len(box)*n*k+len(box)*k*k+k*k*k+1)
        if total>max_total_vertices:
            raise ValueError("total vertex budget exceeded")
        if work>HARD_WORK_CAP:
            raise ValueError("arithmetic work budget exceeded")
        plans.append((M,box,active))
    if len(seen)!=len(cols):
        raise ValueError("missing column coverage")
    if work>HARD_WORK_CAP:
        raise ValueError("arithmetic work budget exceeded")
    G = [[sum((d[h]*K[h][i]*K[h][j] for h in range(n)),F(0))
          - (e if i==j else 0) for j in range(k)] for i in range(k)]
    for M,box,active in plans:
        for bits in product((0,1),repeat=len(active)):
            Y=[[lo for lo,_ in col] for col in box]
            for bit,(j,i) in zip(bits,active):
                if bit:
                    Y[j][i]=box[j][i][1]
            Z=[[sum((col[h]*K[h][i] for h in range(n)),F(0))
                for i in range(k)] for col in Y]
            A=[[M[i][j]-sum((row[i]*row[j] for row in Z),F(0))
                for j in range(k)] for i in range(k)]
            require_psd(A)
        for i in range(k):
            for j in range(k):
                G[i][j]-=M[i][j]
    return {"dimension":k,"group_vertices":total,"groups":len(plans),
            "eta":e,"min_pivot_diagnostic":min(positive_pivots(G))}
