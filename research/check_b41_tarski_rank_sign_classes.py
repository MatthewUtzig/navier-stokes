"""B.41 univariate inertia without root separation, using Tarski sign counts."""
from fractions import Fraction as F
from itertools import product
from check_b41_polynomial_rank_event import (
    Z,ONE,NMAX,poly,plus,minus,scale,mul,summ,divrem,deriv,monic,gcd,
    squarefree,sturm,count_open,value,sign,side_sign,variations,characteristic,
    certify_affine as isolate_affine, certify_polynomial as isolate_polynomial,
)
from check_b41_affine_row_schur import checked,rational,_independent_index

MAX_QUERIES=81


def remainder(a,P):
    return divrem(a,P)[1]


def modmul(a,b,P):
    """Horner product in Q[t]/(P), avoiding a doubled degree bound."""
    a=remainder(a,P)
    b=remainder(b,P)
    q=Z
    for c in reversed(b):
        q=remainder(plus((F(0),)+q,scale(a,c)),P)
    return q


def signed_sequence(A,B):
    """Coprime A,B with deg B<deg A; negative remainder sequence."""
    if B==Z:
        raise ValueError("zero second polynomial")
    S=[A,B]
    while True:
        _,r=divrem(S[-2],S[-1])
        if r==Z:
            return S
        S.append(scale(r,checked(-1/abs(r[-1]))))


def tarski(P,q,lo,hi):
    """Sum sign(q(alpha)) over distinct real P-roots in (lo,hi)."""
    if lo>=hi:
        return 0
    P=squarefree(P)
    if len(P)==1:
        return 0
    q=remainder(q,P)
    if q==Z:
        return 0
    R=modmul(deriv(P),q,P)
    if R==Z:
        return 0
    g=gcd(P,R)
    A,ar=divrem(P,g); B,br=divrem(R,g)
    if ar!=Z or br!=Z:
        raise ArithmeticError("common-factor invariant")
    S=signed_sequence(A,B)
    return (variations(side_sign(p,lo,1) for p in S)-
            variations(side_sign(p,hi,-1) for p in S))


def sign_classes(P,c,lo,hi):
    """Exact list of (full sign tuple, root count), no isolation required."""
    P=squarefree(P)
    N=count_open(sturm(P),lo,hi)
    if N==0:
        return [],0
    # At an event, replace each coefficient by its remainder mod P.
    # Constant signs are fixed; proportional nonconstant remainders share a slot.
    polys=[]
    slots=[]
    for p in c:
        q=remainder(p,P)
        if len(q)==1:
            slots.append((None,sign(q[0])))
        else:
            norm=monic(q)
            if norm not in polys:
                polys.append(norm)
            slots.append((polys.index(norm),sign(q[-1])))
    m=len(polys)
    if 3**m>MAX_QUERIES:
        raise OverflowError("Tarski query cap")
    keys=list(product(range(3),repeat=m))
    squares=[modmul(q,q,P) for q in polys]
    cache={}
    counts={}
    for e in keys:
        q=ONE
        for i,x in enumerate(e):
            if x:
                q=modmul(q,polys[i] if x==1 else squares[i],P)
        if q==Z:
            counts[e]=0
        else:
            norm=monic(q)
            if norm not in cache:
                cache[norm]=tarski(P,norm,lo,hi)
            counts[e]=sign(q[-1])*cache[norm]
    # Tensor inversion: 0,1,2 exponents -> -,0,+ signs, one axis at a time.
    for i in range(m):
        out={}
        for e in keys:
            if e[i]!=0:
                continue
            k=[e[:i]+(j,)+e[i+1:] for j in range(3)]
            a,b,d=(counts[x] for x in k)
            if (d-b)%2 or (d+b)%2:
                raise ArithmeticError("nonintegral sign count")
            out[k[0]]=(d-b)//2
            out[k[1]]=a-d
            out[k[2]]=(d+b)//2
        counts=out
    if any(x<0 for x in counts.values()) or sum(counts.values())!=N:
        raise ArithmeticError("inconsistent root sign counts")
    result=[]
    for e,count in counts.items():
        if count:
            s=tuple(f if j is None else f*(e[j]-1) for j,f in slots)
            result.append((s,count))
    return result,len(cache)


def _decide(c,lo,hi,k):
    for t in (lo,hi):
        ix=variations(sign(value(p,t)) for p in c)
        if ix<k:
            return False,{"kind":"rational","t":t,"index":ix},0
    if lo==hi:
        return True,None,0
    r=max(i for i,p in enumerate(c) if p!=Z)
    P=squarefree(c[r])
    classes,queries=sign_classes(P,c,lo,hi)
    for s,count in classes:
        ix=variations(s)
        if ix<k:
            return False,{"kind":"event-sign-class","polynomial":P,
                          "interval":(lo,hi),"coefficient_signs":s,
                          "root_count":count,"index":ix},queries
    # No open-cell samples needed: n_+ is lower semicontinuous and
    # constant on every connected component of the rank-constant set.
    return True,None,queries


def certify_polynomial(A,lo,hi,k):
    n=len(A)
    if not 1<=n<=NMAX or any(len(r)!=n for r in A):
        raise ValueError("matrix shape")
    if type(k) is not int or not 1<=k<=n:
        raise ValueError("positive index target")
    lo,hi=rational(lo),rational(hi)
    if lo>hi or any(not 1<=len(a)<=5 for row in A for a in row):
        raise ValueError("interval or degree cap")
    A=[[poly(map(rational,a)) for a in row] for row in A]
    if any(A[i][j]!=A[j][i] for i in range(n) for j in range(n)):
        raise ValueError("symmetry")
    return _decide(characteristic(A),lo,hi,k)


def certify_affine(d,A,B,lo,hi,b,tau=1):
    n=len(d)
    if not 1<=n<=NMAX or len(A)!=n or len(B)!=n:
        raise ValueError("matrix shape")
    m=len(A[0])
    if not 1<=m<=8 or any(len(row)!=m for row in list(A)+list(B)):
        raise ValueError("matrix shape")
    if type(b) is not int or not 0<=b<n:
        raise ValueError("bad-index budget")
    lo,hi,tau=map(rational,(lo,hi,tau))
    d=list(map(rational,d))
    if lo>hi or min(d)<=0 or not 0<tau<=1:
        raise ValueError("metric, threshold or interval")
    Y=[[poly((rational(a),rational(v))) for a,v in zip(x,y)]
       for x,y in zip(A,B)]
    C=[[minus((checked(tau*d[i]),) if i==j else Z,
              summ(mul(a,v) for a,v in zip(Y[i],Y[j])))
        for j in range(n)] for i in range(n)]
    return _decide(characteristic(C),lo,hi,n-b)


def selftest():
    import random
    # Independent explicit rational roots, including endpoint exclusion.
    roots=[F(-2),F(0),F(1),F(2)]
    P=ONE
    for a in roots:
        P=mul(P,poly([-a,1]))
    for q in (poly([0,1]),poly([-1,0,1]),poly([1]),Z,poly([3,-2,1])):
        for lo,hi in ((-3,3),(-2,2),(0,2),(1,3)):
            assert tarski(P,q,F(lo),F(hi))==sum(sign(value(q,t)) for t in roots if lo<t<hi)
    # Sign-count tensor versus direct evaluation at known roots.
    c=[ONE,poly([0,1]),poly([-1,0,1]),poly([0,-2]),Z]
    out,_=sign_classes(P,c,F(-3),F(3))
    known={}
    for t in roots:
        s=tuple(sign(value(p,t)) for p in c)
        known[s]=known.get(s,0)+1
    assert dict(out)==known
    # Genuine Gram family with one isolated irrational failing root.
    A=[[F(5,3),0,0],[0,0,1],[0,0,1]]
    B=[[0,0,0],[4,3,0],[4,-3,0]]
    ok,w,q=certify_affine([1,1,1],A,B,0,1,2)
    assert not ok and w["kind"]=="event-sign-class" and w["root_count"]==1 and w["index"]==0
    assert certify_affine([1,F(101,100),F(101,100)],A,B,0,1,2)[0]
    # Rank roots so close that the previous bounded isolation cannot split them.
    eps=F(1,2**110)
    A=[[0,0,0],[0,F(2,3),0],[0,0,F(2,3)-eps]]
    B=[[0,0,0],[0,1,0],[0,0,1]]
    ok,w,q=certify_affine([1,1,1],A,B,0,1,2)
    assert ok and w is None
    try:
        isolate_affine([1,1,1],A,B,0,1,2)
    except OverflowError:
        pass
    else:
        raise AssertionError("expected bounded isolation to exhaust")
    # Permanent kernel, repeated roots and exact equality.
    C=[[[1],[0],[0]],[[0],[0],[0]],[[0],[0],[-1,1]]]
    assert certify_polynomial(C,0,2,1)[0]
    assert not certify_polynomial(C,0,2,2)[0]
    C=[[[4,0,-4,0,1],[0]],[[0],[-1]]]
    ok,w,q=certify_polynomial(C,1,2,1)
    assert not ok and w["kind"]=="event-sign-class" and w["root_count"]==1
    # Random direct sign-count checks on explicitly factored rational P.
    rng=random.Random(2128)
    direct=0
    for _ in range(60):
        rr=sorted(set(F(rng.randint(-5,5),rng.randint(1,4)) for _ in range(5)))
        P=ONE
        for t in rr:
            P=mul(P,poly([-t,1]))
        c=[ONE]+[poly(rng.randint(-3,3) for _ in range(4)) for _ in range(3)]
        out,_=sign_classes(P,c,F(-3),F(3))
        known={}
        for t in rr:
            if -3<t<3:
                s=tuple(sign(value(p,t)) for p in c)
                known[s]=known.get(s,0)+1
        assert dict(out)==known
        direct+=1
    accepted=declined=queries=0
    for _ in range(120):
        n=rng.randint(1,3);m=rng.randint(1,3);b=rng.randrange(n)
        d=[rng.randint(1,4) for _ in range(n)]
        A=[[F(rng.randint(-3,3),2) for _ in range(m)] for _ in range(n)]
        B=[[F(rng.randint(-2,2),2) for _ in range(m)] for _ in range(n)]
        tau=F(rng.randint(1,4),4)
        ok,w,q=certify_affine(d,A,B,-1,1,b,tau)
        assert ok==isolate_affine(d,A,B,-1,1,b,tau)[0]
        if ok:
            accepted+=1
        else:
            declined+=1
            assert w["index"]<n-b
        queries+=q
    print(f"Tarski: {direct} direct sign-distribution comparisons, "
          f"{accepted} accepted, {declined} declined, 120 isolation-oracle comparisons, "
          f"{queries} distinct random event queries; close-root separation passed")


if __name__=="__main__":
    selftest()
