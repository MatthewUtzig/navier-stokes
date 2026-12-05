"""Sparse weighted positive-index sufficient test with bounded exact subblocks.

This is a reference diagnostic, not an upstream certificate parser.
Large components use sparse trace and principal dominance bounds.
"""
from fractions import Fraction as F
from b41_descartes_index import ZERO, add, neg, mul, square, scale, rat
from b41_interval_schur_inertia import _bound
from check_real_signed_tree import require

MAX_ROWS, MAX_COLUMNS, MAX_NNZ = 4096,8192,65536
MAX_DERIVED_BITS, MAX_SMALL_BITS = 4096,256
SMALL = 6


def bounded(x):
    require(max(abs(x.numerator).bit_length(),x.denominator.bit_length())<=MAX_DERIVED_BITS,
            "derived rational arithmetic budget exceeded")
    return x


def accum(a,b):
    return bounded(a+b)


def add_interval(a,b):
    return accum(a[0],b[0]),accum(a[1],b[1])


def checked_interval(lo,hi):
    a,b=rat(lo),rat(hi)
    require(a<=b,"reversed interval")
    return a,b


def parse(diagonal,columns,tau,omit_rows):
    n=len(diagonal)
    require(1<=n<=MAX_ROWS and len(columns)<=MAX_COLUMNS,"sparse shape budget")
    d=[rat(x) for x in diagonal]
    tau=rat(tau)
    require(all(x>0 for x in d) and 0<tau<=1,"invalid diagonal or threshold")
    require(all(type(i) is int and 0<=i<n for i in omit_rows) and
            len(set(omit_rows))==len(omit_rows),"invalid omitted rows")
    active=[]
    nnz=0
    for j,c in enumerate(columns):
        require(type(c) is dict and set(c)=={"weight","entries"},"invalid sparse column")
        w=c["weight"]
        require(type(w) in (list,tuple) and len(w)==2,"invalid weight interval")
        lo,u=checked_interval(*w)
        require(lo>=0,"negative weight")
        entries=c["entries"]
        require(type(entries) in (list,tuple),"invalid sparse entries")
        nnz+=len(entries)
        require(nnz<=MAX_NNZ,"sparse entry budget")
        z={}
        for e in entries:
            require(type(e) in (list,tuple) and len(e)==3,"invalid entry")
            i,a,b=e
            require(type(i) is int and 0<=i<n and i not in z,"duplicate or invalid row")
            z[i]=checked_interval(a,b)
        # Validate even the entries of a zero-weight or zero column.
        z={i:v for i,v in z.items() if v!=ZERO}
        if u>0 and z:
            active.append((j,u,z))
    return d,active,tau,set(omit_rows)


def components(n,active):
    parent=list(range(n))
    size=[1]*n

    def find(i):
        while i!=parent[i]:
            parent[i]=parent[parent[i]]
            i=parent[i]
        return i

    def union(a,b):
        a,b=find(a),find(b)
        if a==b:
            return
        if size[a]<size[b]:
            a,b=b,a
        parent[b]=a
        size[a]+=size[b]

    for _,_,z in active:
        rows=list(z)
        for i in rows[1:]:
            union(rows[0],i)
    groups={}
    for i in range(n):
        groups.setdefault(find(i),[[],[]])[0].append(i)
    for c in active:
        groups[find(next(iter(c[2])))][1].append(c)
    return list(groups.values())


def small_bound(A):
    # Fall back to cheap certificates if exact interval elimination would
    # begin with excessive rational size. No approximate result is used.
    if any(max(abs(x.numerator).bit_length(),x.denominator.bit_length())>MAX_SMALL_BITS
           for row in A for a in row for x in a):
        return None
    return _bound(A)["bad_index_upper"]


def ambient_bound(rows,cols,d,tau):
    """Inertia of tau D - Z U Z^T in the small ambient component."""
    n=len(rows)
    A=[[(tau*d[i],tau*d[i]) if i==j else ZERO for j in rows] for i in rows]
    for _,u,z in cols:
        for a,i in enumerate(rows):
            if i not in z:
                continue
            for b in range(a,n):
                j=rows[b]
                if j not in z:
                    continue
                v=square(z[i]) if i==j else mul(z[i],z[j])
                A[a][b]=A[b][a]=add_interval(A[a][b],neg(scale(v,u)))
    return small_bound(A)


def column_bound(cols,d,tau):
    """Inertia of tau U^-1 - Z^T D^-1 Z in the small column component."""
    m=len(cols)
    A=[[ZERO]*m for _ in range(m)]
    for a,(_,u,z) in enumerate(cols):
        for b in range(a,m):
            q=cols[b][2]
            v=(tau/u,tau/u) if a==b else ZERO
            for i in z.keys() & q.keys():
                w=square(z[i]) if a==b else mul(z[i],q[i])
                v=add_interval(v,neg(scale(w,1/d[i])))
            A[a][b]=A[b][a]=v
    return small_bound(A)


def trace_upper(cols,d):
    s=F(0)
    for _,u,z in cols:
        for i,v in z.items():
            s=accum(s,u*square(v)[1]/d[i])
    return s


def dominance(rows,cols,d,tau,omit):
    """Count strict positive directions on a selected coordinate subset."""
    kept=set(rows)-omit
    loads={i:F(0) for i in kept}
    for _,u,z in cols:
        a={i:max(abs(v[0]),abs(v[1])) for i,v in z.items() if i in kept}
        total=F(0)
        for v in a.values():
            total=accum(total,v)
        for i,v in a.items():
            loads[i]=accum(loads[i],u*v*total)
    good=[i for i in rows if i in kept and loads[i]<tau*d[i]]
    # Further restriction to these good rows can only reduce absolute load.
    return len(rows)-len(good),good


def certify_sparse_weighted(diagonal,columns,b,tau,omit_rows=()):
    """Uniform bad-index bound for H >= D - sum_j w_j z_j z_j^T.

    Each sparse entry is [row,lo,hi]; omitted entries are exactly zero.
    Upper weights are used. Optional omitted rows are only a proposed
    principal-subspace witness, not a change to the target dimension.
    """
    require(type(b) is int and 0<=b<len(diagonal),"invalid bad dimension")
    d,active,tau,omit=parse(diagonal,columns,tau,omit_rows)
    reports=[]
    total=0
    for rows,cols in components(len(d),active):
        if not cols:
            continue
        tr=trace_upper(cols,d)
        dom,good=dominance(rows,cols,d,tau,omit)
        bounds={"dimension":len(rows),"rank":len(cols),
                "trace":int(tr//tau),"dominance":dom}
        if len(rows)<=SMALL:
            a=ambient_bound(rows,cols,d,tau)
            if a is not None:
                bounds["ambient"]=a
        if len(cols)<=SMALL:
            a=column_bound(cols,d,tau)
            if a is not None:
                bounds["column"]=a
        q=min(bounds.values())
        total+=q
        reports.append({"rows":rows,"column_count":len(cols),"trace_upper":tr,
                        "dominance_good_rows":good,"bounds":bounds,
                        "bad_index_upper":q})
    return {"pass":total<=b,"bad_index_upper":total,
            "positive_dimension_lower":len(d)-total,
            "active_column_count":len(active),"components":reports,
            "upstream_mapping_verified":False,"dispatch_authorized":False}
