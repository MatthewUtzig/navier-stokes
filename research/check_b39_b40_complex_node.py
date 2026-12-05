"""Bounded exact interval receipt for a normalized complex B.39/B.40 node.

Source correspondence (CellLayerChallenge.lean, ComplexNodeData,
PassesComplexNodeEnclosure, CoordinateRealification, realColumns) is
conditional. Actual data and the global-column injection are not supplied.
"""
from fractions import Fraction as F
from math import isqrt
from check_b39_b40_b41_interval_tree import (need,keys,seq,iv,plus,minus,times,
    abs_upper,matrix,vector,zero,b39_comparison,MAX_N,MAX_REAL_COLS,ZERO)
from check_b41_selected_column_gram import square_bounds
from check_b41_selected_column_signed_ldl import bounded

CZERO=(ZERO,ZERO)
ONE=(F(1),F(1))


def sqrt_bounds(q,bits=64):
    if type(bits) is not int or not 1<=bits<=128:
        raise ValueError("invalid square root precision")
    if type(q) not in (int,F) or q<0:
        raise ValueError("invalid square root argument")
    q=bounded(F(q))
    den=1<<bits
    num=q.numerator*den*den
    k=isqrt(num//q.denominator)
    h=k if k*k*q.denominator==num else k+1
    return F(k,den),F(h,den)


def civ(x):
    need(type(x) in (tuple,list) and len(x)==2,"invalid complex interval")
    return iv(x[0]),iv(x[1])


def cadd(a,b):
    return plus(a[0],b[0]),plus(a[1],b[1])


def csub(a,b):
    return minus(a[0],b[0]),minus(a[1],b[1])


def conj(a):
    return a[0],(-a[1][1],-a[1][0])


def cmul(a,b):
    return (minus(times(a[0],b[0]),times(a[1],b[1])),
            plus(times(a[0],b[1]),times(a[1],b[0])))


def cmatrix(x,n):
    need(len(seq(x,n))==n,"invalid complex matrix dimension")
    a=[]
    for row in x:
        need(len(seq(row,n))==n,"invalid complex row")
        a.append([civ(v) for v in row])
    need(all(a[i][j]==conj(a[j][i]) for i in range(n) for j in range(n)),
         "non-Hermitian complex interval")
    need(all(a[i][i][1]==ZERO for i in range(n)),
         "nonreal Hermitian diagonal")
    return a


def cvector(x,n):
    need(len(seq(x,n))==n,"invalid complex column dimension")
    return [civ(v) for v in x]


def cgram(cols,n):
    a=[[CZERO]*n for _ in range(n)]
    for v in cols:
        for i in range(n):
            for j in range(i,n):
                term=(plus(square_bounds(v[i][0]),square_bounds(v[i][1])),ZERO) if i==j else cmul(v[i],conj(v[j]))
                a[i][j]=cadd(a[i][j],term)
                a[j][i]=conj(a[i][j])
    return a


def coordinates(raw,n):
    rows=[]
    for r in seq(raw,MAX_N):
        keys(r,"real imag sign")
        re,im,sign=r["real"],r["imag"],r["sign"]
        need(all(x is None or type(x) is int and 0<=x<n for x in (re,im)),
             "invalid coordinate index")
        # A sufficient normalized subclass; Lean only requires sign^2=1
        # and distinct owned coordinates on pivots.
        need(type(sign) is int and sign in (-1,1),"invalid coordinate sign")
        rows.append((re,im,sign))
    need(rows,"empty complex index")
    return rows


def sparse_embed(coords):
    E=[]
    for re,im,s in coords:
        row=[]
        if re is not None:
            row.append((re,(ONE,ZERO)))
        if im is not None:
            row.append((im,(ZERO,(F(s),F(s)))))
        E.append(row)
    return E


def restriction(A,coords,n):
    """Enclose Re(E^H A E); A Hermitian, E fixed rational complex."""
    E=sparse_embed(coords)
    M=zero(n)
    for i,row in enumerate(E):
        for j,col in enumerate(E):
            for a,e in row:
                for b,f in col:
                    M[a][b]=plus(M[a][b],cmul(cmul(conj(e),A[i][j]),f)[0])
    # Both intervals enclose the same symmetric entry.
    for i in range(n):
        for j in range(i+1,n):
            a,b=M[i][j],M[j][i]
            c=(max(a[0],b[0]),min(a[1],b[1]))
            need(c[0]<=c[1],"inconsistent restriction")
            M[i][j]=M[j][i]=c
    return M


def scale_form(A,t):
    return [[times(x,t) for x in row] for row in A]


def error_lower(A,coords,n,t):
    """Entrywise-nonnegative lower error form on |x|.

    With both real and imaginary coordinates, 7/10 times their sum
    is at most the Euclidean magnitude; with one, use coefficient 1.
    """
    R=[]
    for re,im,_ in coords:
        q=F(7,10) if re is not None and im is not None else F(1)
        R.append([(k,q) for k in (re,im) if k is not None])
    need(all(a[0]>=0 for row in A for a in row),"negative complex error")
    B=[[F(0)]*n for _ in range(n)]
    for i,row in enumerate(R):
        for j,col in enumerate(R):
            scale=t[0]*A[i][j][0]
            for a,e in row:
                for b,f in col:
                    B[a][b]=bounded(B[a][b]+scale*e*f)
    return [[(x,x) for x in row] for row in B]


def real_columns(cols,coords,n,t,bits):
    """Re/Im of sqrt(t) E^H v, real copies first then imaginary copies."""
    scale=(sqrt_bounds(t[0],bits)[0],sqrt_bounds(t[1],bits)[1])
    rr,ii=[],[]
    E=sparse_embed(coords)
    for v in cols:
        a=[CZERO]*n
        for i,row in enumerate(E):
            for j,e in row:
                a[j]=cadd(a[j],cmul(conj(e),v[i]))
        rr.append([times(x[0],scale) for x in a])
        ii.append([times(x[1],scale) for x in a])
    return rr+ii


def verify_complex_node(data,*,global_n,reconstructed,front,pivots,slack,
                        comparison_weights,bits=64):
    """Check source-like complex local inequalities and project to real form.

    For all correlated actual data in the enclosures, the sufficient
    receipt gives N >= V + diag_P(slack_lower) + Z+Z+^T-Z-Z-^T.
    The column boxes enclose the projected actual columns, not arbitrary
    independent choices of new columns in this inequality.
    """
    need(type(global_n) is int and 1<=global_n<=MAX_N,"invalid global dimension")
    n=global_n
    keys(data,"coords factor input base pivot pivot_value weight radius input_error front_error positive_columns negative_columns")
    cs=coordinates(data["coords"],n); k=len(cs)
    t=iv(data["factor"])
    need(t[0]>=0,"negative complex factor")
    sqrt_bounds(F(0),bits)
    H,K=cmatrix(data["input"],k),cmatrix(data["base"],k)
    p=seq(data["pivot"],k)
    need(all(type(i) is int and 0<=i<k for i in p) and len(set(p))==len(p),
         "invalid complex pivots")
    p=set(p)
    for i in p:
        re,im,_=cs[i]
        need(re is None or im is None or re!=im,"coincident owned pivot coordinates")
    P={j for i in p for j in cs[i][:2] if j is not None}
    q=seq(pivots,n)
    need(all(type(j) is int and 0<=j<n for j in q) and len(set(q))==len(q) and set(q)==P,
         "pivot image mismatch")
    pv,w,m=(vector(data[key],k) for key in ("pivot_value","weight","radius"))
    need(all(x[0]>0 for x in w),"nonpositive complex weight")
    need(all(x[0]>=0 for x in m),"negative complex radius")
    s=vector(slack,n)
    delta=[ZERO]*n
    for i in p:
        for j in cs[i][:2]:
            if j is not None:
                delta[j]=plus(delta[j],minus(pv[i],m[i]))
    for j in P:
        need(0<s[j][0] and s[j][1]<=times(t,delta[j])[0],
             "invalid projected pivot slack")

    pos=[cvector(v,k) for v in seq(data["positive_columns"],MAX_REAL_COLS//2)]
    neg=[cvector(v,k) for v in seq(data["negative_columns"],MAX_REAL_COLS//2)]
    E,Ferr=matrix(data["input_error"],k),matrix(data["front_error"],k)
    need(all(x[0]>=0 for A in (E,Ferr) for row in A for x in row),
         "negative complex error")
    gp,gn=cgram(pos,k),cgram(neg,k)
    rowcost=[]
    for i in range(k):
        total=F(0)
        for j in range(k):
            d=(pv[i],ZERO) if i==j and i in p else CZERO
            B=csub(cadd(csub(csub(H[i][j],d),gp[i][j]),gn[i][j]),K[i][j])
            mag=sqrt_bounds(bounded(abs_upper(B[0])**2+abs_upper(B[1])**2),bits)[1]
            total=bounded(total+(mag+E[i][j][1]+Ferr[i][j][1])*w[i][1]/w[j][0])
        need(total<=m[i][0],"complex B.40 row budget not certified")
        rowcost.append(total)

    N,V=matrix(reconstructed,n),matrix(front,n)
    wc=vector(comparison_weights,n)
    need(all(x[0]>0 for x in wc),"nonpositive comparison weight")
    Kh=[[csub(K[i][j],(m[i],ZERO) if i==j and i not in p else CZERO)
         for j in range(k)] for i in range(k)]
    Hr=scale_form(restriction(H,cs,n),t)
    Kr=scale_form(restriction(Kh,cs,n),t)
    A1=[[minus(N[i][j],Hr[i][j]) for j in range(n)] for i in range(n)]
    A2=[[minus(Kr[i][j],V[i][j]) for j in range(n)] for i in range(n)]
    c1=b39_comparison(A1,error_lower(E,cs,n,t),wc)
    c2=b39_comparison(A2,error_lower(Ferr,cs,n,t),wc)
    need(min(c1)>=0 and min(c2)>=0,"complex B.39 comparison not certified")
    return {"status":"normalized_complex_reference_only",
            "upstream_mapping_verified":False,
            "global_column_injection_verified":False,
            "local_bounds_verified":True,
            "pivot_image":sorted(P),
            "slack_lower":[s[j][0] if j in P else F(0) for j in range(n)],
            "positive_columns":real_columns(pos,cs,n,t,bits),
            "negative_columns":real_columns(neg,cs,n,t,bits),
            "b39_input_margins":c1,"b39_front_margins":c2,"b40_costs":rowcost}
