"""Exact rational interval complex-node slack and coordinate realification.

Reference sufficient check of the local normalized inequality only.
No PDE, tree-ownership, actual IsState, or Lean acceptance is asserted.
"""
from fractions import Fraction as F
from math import isqrt
from b41_descartes_index import ZERO, ONE, add, neg, mul, square, isum, rat, scale
from check_real_interval_signed_tree import array, keys, interval, vector, abs_upper
from check_real_signed_tree import require

CZ = (ZERO,ZERO)
MAX_COMPLEX, MAX_REAL, MAX_NEGATIVE = 6,8,3


def cadd(a,b):
    return add(a[0],b[0]), add(a[1],b[1])


def cneg(a):
    return neg(a[0]),neg(a[1])


def conj(a):
    return a[0],neg(a[1])


def cmul(a,b):
    return (add(mul(a[0],b[0]),neg(mul(a[1],b[1]))),
            add(mul(a[0],b[1]),mul(a[1],b[0])))


def csum(values):
    s=CZ
    for a in values:
        s=cadd(s,a)
    return s


def complex_interval(raw):
    return tuple(interval(x) for x in array(raw,2,2))


def complex_vector(raw,n):
    return [complex_interval(x) for x in array(raw,n,n)]


def hermitian(raw,n):
    M=[complex_vector(row,n) for row in array(raw,n,n)]
    require(all(M[i][i][1]==ZERO for i in range(n)), "real Hermitian diagonal required")
    require(all(M[i][j]==conj(M[j][i]) for i in range(n) for j in range(n)),
            "Hermitian paired enclosure required")
    return M


def cgram(columns,n):
    G=[[CZ]*n for _ in range(n)]
    for i in range(n):
        for j in range(i,n):
            if i==j:
                v=(isum(add(square(c[i][0]),square(c[i][1])) for c in columns),ZERO)
            else:
                v=csum(cmul(c[i],conj(c[j])) for c in columns)
            G[i][j]=v
            G[j][i]=conj(v)
    return G


def sqrt_upper(q,bits=32):
    """Rational outward bound, exact for rational squares."""
    require(q>=0,"negative square")
    a,b=isqrt(q.numerator),isqrt(q.denominator)
    if a*a==q.numerator and b*b==q.denominator:
        return F(a,b)
    den=1<<bits
    num=isqrt((q.numerator << (2*bits))//q.denominator)
    if F(num*num,den*den)<q:
        num+=1
    return F(num,den)


def modulus_upper(z):
    return sqrt_upper(abs_upper(z[0])**2+abs_upper(z[1])**2)


def coordinate_matrix(coords,n,m,pivots):
    E=[]
    for j,raw in enumerate(array(coords,n,n)):
        re,im,sgn=array(raw,3,3)
        require(all(k is None or (type(k) is int and 0<=k<m) for k in (re,im)),
                "coordinate outside real dimension")
        require(type(sgn) is int and sgn in (-1,1),"coordinate sign must be +/-1")
        require(j not in pivots or re is None or re!=im,"pivot aliases real and imaginary index")
        E.append([((ONE if k==re else ZERO),
                   ((F(sgn),F(sgn)) if k==im else ZERO)) for k in range(m)])
    return E


def real_restriction(E,M):
    """Re(E* M E); upper triangle mirrored using Hermitian symmetry."""
    n,m=len(E),len(E[0])
    R=[[ZERO]*m for _ in range(m)]
    for k in range(m):
        for l in range(k,m):
            if k==l:
                # Pair conjugate summands before interval addition.
                terms=[cmul(cmul(conj(E[i][k]),M[i][i]),E[i][k])[0]
                       for i in range(n)]
                terms.extend(scale(cmul(cmul(conj(E[i][k]),M[i][j]),E[j][k])[0],F(2))
                             for i in range(n) for j in range(i+1,n))
            else:
                terms=[cmul(cmul(conj(E[i][k]),M[i][j]),E[j][l])[0]
                       for i in range(n) for j in range(n)]
            R[k][l]=R[l][k]=isum(terms)
    return R


def split_column(E,c):
    n,m=len(E),len(E[0])
    v=[csum(cmul(conj(E[i][k]),c[i]) for i in range(n)) for k in range(m)]
    return [z[0] for z in v],[z[1] for z in v]


def certify_complex_node(data):
    keys(data,"n_real coords factor input base pivots pivot_value weight radius positive_columns negative_columns")
    m=data["n_real"]
    require(type(m) is int and 1<=m<=MAX_REAL,"invalid real dimension")
    n=len(array(data["coords"],1,MAX_COMPLEX))
    piv=array(data["pivots"],0,n)
    require(all(type(j) is int and 0<=j<n for j in piv) and len(set(piv))==len(piv),
            "invalid complex pivots")
    p=set(piv)
    E=coordinate_matrix(data["coords"],n,m,p)
    t=interval(data["factor"])
    require(t[0]>=0,"negative factor interval")
    M,S=(hermitian(data[key],n) for key in ("input","base"))
    delta,w,r=(vector(data[key],n) for key in ("pivot_value","weight","radius"))
    require(all(a[0]>0 for a in w),"nonpositive complex weight")
    require(all(a[0]>=0 for a in r),"negative complex radius")
    pos=[complex_vector(c,n) for c in array(data["positive_columns"],0,6)]
    minus=[complex_vector(c,n) for c in array(data["negative_columns"],0,MAX_NEGATIVE)]
    gp,gn=cgram(pos,n),cgram(minus,n)
    row_costs=[]
    for i in range(n):
        cost=F(0)
        for j in range(n):
            d=(delta[i],ZERO) if i==j and i in p else CZ
            residual=csum([M[i][j],cneg(d),cneg(gp[i][j]),gn[i][j],cneg(S[i][j])])
            ratio=F(1) if i==j else w[i][1]/w[j][0]
            cost+=ratio*modulus_upper(residual)
        require(cost<=r[i][0],f"complex row {i} radius exceeded")
        row_costs.append(cost)
    base=[[cadd(S[i][j],(neg(r[i]),ZERO)) if i==j and i not in p else S[i][j]
           for j in range(n)] for i in range(n)]
    gains=[ZERO]*m
    owned=set()
    for j in p:
        a,b,_=data["coords"][j]
        gap=add(delta[j],neg(r[j]))
        for k in (a,b):
            if k is not None:
                gains[k]=add(gains[k],gap)
                owned.add(k)
    # Keep the factor outside each complex split column, with multiplicity.
    columns=[v for c in minus for v in split_column(E,c)]
    return {"status":"reference-local-only-verified",
            "actual_node_enclosures_verified":False,
            "upstream_mapping_verified":False,
            "dispatch_authorized":False,
            "n_real":m,"pivot_image":sorted(owned),
            "real_input":[[mul(t,a) for a in row] for row in real_restriction(E,M)],
            "real_front":[[mul(t,a) for a in row] for row in real_restriction(E,base)],
            "slack_lower":[mul(t,a)[0] for a in gains],
            "negative_columns":columns,"column_weights":[t for _ in columns],
            "row_cost_upper":row_costs}
