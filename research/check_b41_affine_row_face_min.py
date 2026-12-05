"""Exact small-box quadratic minimization and correlated B.41 row test."""
from fractions import Fraction as F
from itertools import product
from check_b41_affine_row_schur import (
    checked, rational, dot, NMAX, certify as certify_line, _independent_index,
)
PMAX = 4


def solve(A, rhs, p):
    """Exact affine solution: (particular, null-basis), or None."""
    R = [[F(x) for x in r]+[F(v)] for r,v in zip(A,rhs)]
    pivots=[]
    h=0
    for j in range(p):
        i=next((i for i in range(h,len(R)) if R[i][j]),None)
        if i is None:
            continue
        R[h],R[i]=R[i],R[h]
        a=R[h][j]
        R[h]=[checked(x/a) for x in R[h]]
        for i in range(len(R)):
            if i==h or not R[i][j]:
                continue
            a=R[i][j]
            R[i]=[checked(x-checked(a*y)) for x,y in zip(R[i],R[h])]
        pivots.append(j)
        h+=1
    if any(not any(r[:p]) and r[p] for r in R):
        return None
    x=[F(0)]*p
    for i,j in enumerate(pivots):
        x[j]=R[i][p]
    N=[]
    for j in range(p):
        if j in pivots:
            continue
        v=[F(0)]*p
        v[j]=F(1)
        for i,k in enumerate(pivots):
            v[k]=-R[i][j]
        N.append(v)
    return x,N


def _minimum(S, bounds, E):
    """Internal exact minimum of (1,x)^T S (1,x) with E(1,x)=0.
    All arguments are bounded exact rationals prepared by the caller.
    None denotes empty feasible set; otherwise returns (minimum,witness).
    """
    p=len(bounds)
    A0=[list(r[1:]) for r in E]
    rhs0=[-r[0] for r in E]
    Q=[r[1:] for r in S[1:]]
    g=[r[0] for r in S[1:]]
    best=None
    for face in product(*[(1,) if lo==hi else (0,1,2) for lo,hi in bounds]):
        A=[r[:] for r in A0]
        rhs=rhs0[:]
        for i,k in enumerate(face):
            if k:
                A.append([F(i==j) for j in range(p)])
                rhs.append(bounds[i][k-1])
        sol=solve(A,rhs,p)
        if sol is None:
            continue
        _,N=sol
        for v in N:
            A.append([dot(v,[Q[i][j] for i in range(p)]) for j in range(p)])
            rhs.append(-dot(v,g))
        stat=solve(A,rhs,p)
        if stat is None or stat[1]:
            continue
        x=stat[0]
        if any(not lo<=t<=hi for t,(lo,hi) in zip(x,bounds)):
            continue
        z=[F(1)]+x
        val=dot(z,[dot(r,z) for r in S])
        if best is None or val<best[0]:
            best=(val,tuple(x))
    return best


def minimum(S, bounds, E=()):
    """Public bounded exact quadratic minimum. Input coefficients rational."""
    p=len(bounds)
    if not 1<=p<=PMAX or len(S)!=p+1 or any(len(r)!=p+1 for r in S):
        raise ValueError("dimensions")
    if len(E)>NMAX or any(len(r)!=p+1 for r in E):
        raise ValueError("equality dimensions")
    if any(len(r)!=2 for r in bounds):
        raise ValueError("bounds")
    S=[list(map(rational,r)) for r in S]
    E=[list(map(rational,r)) for r in E]
    bounds=[tuple(map(rational,r)) for r in bounds]
    if any(lo>hi for lo,hi in bounds) or any(S[i][j]!=S[j][i]
            for i in range(p+1) for j in range(p+1)):
        raise ValueError("invalid bounds or nonsymmetric form")
    return _minimum(S,bounds,E)


def certify(d,rows,slopes,row,bounds,b,tau=1):
    """Decide required strict positive index for a single affine row.

    slopes[h] is the row coefficient for parameter h. Other rows constant.
    Returns (True,None) or (False,exact rational witness tuple).
    The normalized lower bound H >= D-YY^T is external.
    """
    p=len(bounds); n=len(d); m=len(rows[0]) if rows else 0
    if not 1<=p<=PMAX or len(slopes)!=p or not 1<=n<=NMAX or not 1<=m<=NMAX:
        raise ValueError("dimensions")
    if len(rows)!=n or any(len(r)!=m for r in rows) or any(len(r)!=m for r in slopes):
        raise ValueError("dimensions")
    if type(row) is not int or not 0<=row<n or type(b) is not int or not 0<=b<n:
        raise ValueError("row or index budget")
    if any(len(r)!=2 for r in bounds):
        raise ValueError("bounds")
    bounds=[tuple(map(rational,r)) for r in bounds]
    d=list(map(rational,d)); a=[list(map(rational,r)) for r in rows]
    slopes=[list(map(rational,r)) for r in slopes]; tau=rational(tau)
    if min(d)<=0 or not 0<tau<=1 or any(lo>hi for lo,hi in bounds):
        raise ValueError("metric, threshold or bounds")
    zrows=[a[row]]+slopes
    rest=[i for i in range(n) if i!=row]
    P=[[checked((tau*d[i] if i==j else 0)-dot(a[i],a[j]))
        for j in rest] for i in rest]
    U=[[-dot(a[i],z) for z in zrows] for i in rest]
    S=[[checked((tau*d[row] if i==j==0 else 0)-dot(x,y))
        for j,y in enumerate(zrows)] for i,x in enumerate(zrows)]
    r=0
    while P:
        l=len(P)
        i=next((i for i in range(l) if P[i][i]),None)
        if i is not None:
            I=[i]; inv=[[checked(1/P[i][i])]]; r+=int(P[i][i]>0)
        else:
            pair=next(((i,j) for i in range(l) for j in range(i+1,l) if P[i][j]),None)
            if pair is None:
                break
            i,j=pair; I=[i,j]; q=checked(1/P[i][j])
            inv=[[F(0),q],[q,F(0)]]; r+=1
        J=[j for j in range(l) if j not in I]
        W=[[dot([P[j][i] for i in I],[inv[t][h] for t in range(len(I))])
            for h in range(len(I))] for j in J]
        Pnew=[[checked(P[j][z]-dot(W[h],[P[i][z] for i in I]))
               for z in J] for h,j in enumerate(J)]
        Unew=[[checked(U[j][z]-dot(W[h],[U[i][z] for i in I]))
               for z in range(p+1)] for h,j in enumerate(J)]
        for x in range(p+1):
            for y in range(p+1):
                c=dot([U[i][x] for i in I],
                      [dot(v,[U[i][y] for i in I]) for v in inv])
                S[x][y]=checked(S[x][y]-c)
        P,U=Pnew,Unew
    if r>=n-b:
        return True,None
    if r+1<n-b:
        return False,tuple(lo for lo,hi in bounds)
    result=_minimum(S,bounds,U)
    return (True,None) if result is None or result[0]>0 else (False,result[1])


def actual(d,rows,slopes,row,t,tau):
    Y=[[F(y)+(sum((v*w[j] for v,w in zip(t,slopes)),F(0)) if i==row else 0)
        for j,y in enumerate(a)] for i,a in enumerate(rows)]
    return [[(F(tau)*d[i] if i==j else 0)-sum(x*y for x,y in zip(Y[i],Y[j]))
             for j in range(len(d))] for i in range(len(d))]


def selftest():
    import random
    # Strict interior minimum, flat stationary direction and empty set.
    val,x=minimum([[2,-1,-1],[-1,1,0],[-1,0,1]],[(0,2),(0,2)])
    assert (val,x)==(F(0),(F(1),F(1)))
    val,x=minimum([[1,-1,0],[-1,1,0],[0,0,0]],[(0,2),(0,2)])
    assert val==0 and x[0]==1 and x[1] in (0,2)
    assert minimum([[0,0],[0,1]],[(0,1)],[[2,1]]) is None
    # Null coupling constraint x+y=0; q=(x-y)^2+1.
    val,x=minimum([[1,0,0],[0,1,-1],[0,-1,1]],[(-2,2),(-2,2)],[[0,1,1]])
    assert val==1 and x==(F(0),F(0))
    # A concave direction forces an endpoint.
    val,x=minimum([[0,0,0],[0,-1,0],[0,0,1]],[(-2,2),(-1,1)])
    assert val==-4 and abs(x[0])==2 and x[1]==0
    # Singular fixed block. Coupling -(x+y) vanishes on a line.
    assert certify([1,1],[[0,F(1,2)],[1,0]],[[1,0],[1,0]],0,[(-2,2),(-2,2)],1)==(True,None)
    ok,w=certify([1,1],[[0,1],[1,0]],[[1,0],[1,0]],0,[(-2,2),(-2,2)],1)
    assert not ok and sum(w)==0
    rng=random.Random(2111)
    comparisons=accept=reject=line=0
    for p,cases in ((1,120),(2,100),(3,24)):
        for _ in range(cases):
            n=rng.randint(1,4);m=rng.randint(1,4);r=rng.randrange(n);b=rng.randrange(n)
            d=[rng.randint(1,4) for _ in range(n)]
            a=[[F(rng.randint(-3,3),2) for _ in range(m)] for _ in range(n)]
            V=[[F(rng.randint(-2,2),2) for _ in range(m)] for _ in range(p)]
            bounds=[(-1,1)]*p; tau=F(rng.randint(1,4),4)
            ok,w=certify(d,a,V,r,bounds,b,tau)
            if p==1:
                assert ok==certify_line(d,a,V[0],r,-1,1,b,tau)[0]
                line+=1
            if ok:
                accept+=1
                for t in product((F(-1),F(0),F(1)),repeat=p):
                    assert _independent_index(actual(d,a,V,r,t,tau))>=n-b
                    comparisons+=1
            else:
                reject+=1
                assert all(-1<=v<=1 for v in w)
                assert _independent_index(actual(d,a,V,r,w,tau))<n-b
                comparisons+=1
    print(f"face minimum: {accept} accepted, {reject} declined, "
          f"{comparisons} independent inertia comparisons, {line} line-oracle comparisons")


if __name__=="__main__":
    selftest()
