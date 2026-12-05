"""Exact univariate symmetric polynomial inertia over a rational interval.

All checks concern the finite-dimensional normalized B.41 lower form.
The input and work caps are deliberate; exhaustion raises, not passes.
"""
from fractions import Fraction as F
from check_b41_affine_row_schur import checked, rational, certify as line_oracle, _independent_index

Z=(F(0),); ONE=(F(1),)
NMAX=5; DMAX=24; DEPTH=96; NODES=511


def poly(a):
    a=list(a)
    while len(a)>1 and not a[-1]:
        a.pop()
    if len(a)>DMAX+1:
        raise OverflowError("polynomial degree cap")
    return tuple(checked(F(x)) for x in a) or Z


def plus(a,b):
    return poly((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
                for i in range(max(len(a),len(b))))


def scale(a,s):
    return poly(checked(x*s) for x in a)


def minus(a,b):
    return plus(a,scale(b,-1))


def mul(a,b):
    if a==Z or b==Z:
        return Z
    if len(a)+len(b)-2>DMAX:
        raise OverflowError("product degree cap")
    r=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            r[i+j]=checked(r[i+j]+checked(x*y))
    return poly(r)


def summ(a):
    s=Z
    for x in a:
        s=plus(s,x)
    return s


def divrem(a,b):
    if b==Z:
        raise ZeroDivisionError("polynomial")
    q=[F(0)]*max(1,len(a)-len(b)+1)
    while a!=Z and len(a)>=len(b):
        j=len(a)-len(b)
        c=checked(a[-1]/b[-1]); q[j]=c
        a=minus(a,(F(0),)*j+scale(b,c))
    return poly(q),a


def deriv(a):
    return poly(i*a[i] for i in range(1,len(a)))


def monic(a):
    return scale(a,checked(1/a[-1])) if a!=Z else Z


def gcd(a,b):
    while b!=Z:
        _,r=divrem(a,b)
        a,b=b,monic(r)
    return monic(a)


def squarefree(a):
    if len(a)==1:
        return ONE
    q,r=divrem(a,gcd(a,deriv(a)))
    assert r==Z
    return monic(q)


def value(a,t):
    s=F(0)
    for v in reversed(a):
        s=checked(checked(s*t)+v)
    return s


def sign(x):
    return (x>0)-(x<0)


def side_sign(a,t,direction):
    """Sign of polynomial immediately to the right/left of t."""
    if a==Z:
        return 0
    d=1
    while True:
        s=sign(value(a,t))
        if s:
            return d*s
        a=deriv(a)
        d*=direction


def variations(signs):
    s=[x for x in signs if x]
    return sum(x!=y for x,y in zip(s,s[1:]))


def sturm(a):
    a=squarefree(a)
    if len(a)==1:
        return [ONE]
    S=[a,deriv(a)]
    while True:
        _,r=divrem(S[-2],S[-1])
        if r==Z:
            return S
        # Positive normalization preserves Sturm signs.
        S.append(scale(r,checked(-1/abs(r[-1]))))


def count_open(S,a,b):
    if a>=b:
        return 0
    n=variations(side_sign(p,a,1) for p in S)-variations(side_sign(p,b,-1) for p in S)
    if n<0:
        raise ArithmeticError("Sturm invariant")
    return n


def characteristic(A):
    """Coefficient polynomials in descending spectral-variable powers."""
    n=len(A)
    B=[[ONE if i==j else Z for j in range(n)] for i in range(n)]
    c=[ONE]
    for k in range(1,n+1):
        AB=[[summ(mul(A[i][l],B[l][j]) for l in range(n))
             for j in range(n)] for i in range(n)]
        ck=scale(summ(AB[i][i] for i in range(n)),F(-1,k))
        c.append(ck)
        B=[[plus(AB[i][j],ck) if i==j else AB[i][j]
            for j in range(n)] for i in range(n)]
    return c


def _decide(c,lo,hi,k):
    """Only called for characteristic coefficients of a symmetric matrix."""
    def index(t):
        return variations(sign(value(p,t)) for p in c)

    def point(t):
        return {"kind":"rational", "t":t, "index":index(t)}

    for t in (lo,hi):
        if index(t)<k:
            return False,point(t)
    if lo==hi:
        return True,None
    r=max(i for i,p in enumerate(c) if p!=Z)
    event=squarefree(c[r])
    ST=sturm(event)
    roots=[sturm(p) for p in c]
    common=[sturm(gcd(event,p)) for p in c]
    nodes=0

    def side_sample(a,b,direction):
        # Find a rational sample in the root-free side of a one-root cell.
        for _ in range(DEPTH):
            t=checked((a+b)/2)
            if value(event,t)!=0:
                l,h=(a,t) if direction==1 else (t,b)
                if count_open(ST,l,h)==0:
                    return t
            if direction==1:
                b=t
            else:
                a=t
        raise OverflowError("side separation budget")

    def root_witness(a,b):
        zero=[p==Z or count_open(g,a,b)==1 for p,g in zip(c,common)]
        # Refine only to separate roots of nonvanishing coefficients.
        for _ in range(DEPTH):
            t=checked((a+b)/2)
            if value(event,t)==0:
                w=point(t)
                return w if w["index"]<k else None
            if all(z or count_open(S,a,b)==0 for z,S in zip(zero,roots)):
                s=[0 if z else sign(value(p,t)) for p,z in zip(c,zero)]
                ix=variations(s)
                if ix<k:
                    return {"kind":"algebraic", "polynomial":event,
                            "interval":(a,b), "index":ix, "coefficient_signs":tuple(s)}
                return None
            if count_open(ST,a,t)==1:
                b=t
            else:
                a=t
        raise OverflowError("algebraic sign separation budget")

    def walk(a,b,depth):
        nonlocal nodes
        nodes+=1
        if depth>DEPTH or nodes>NODES:
            raise OverflowError("root partition budget")
        count=count_open(ST,a,b)
        if count==0:
            t=checked((a+b)/2)
            return point(t) if index(t)<k else None
        if count==1:
            for t,d in ((a,1),(b,-1)):
                ix=variations(side_sign(p,t,d) for p in c)
                if ix<k:
                    w=point(side_sample(a,b,d))
                    if w["index"]>=k:
                        raise ArithmeticError("side index invariant")
                    return w
            return root_witness(a,b)
        t=checked((a+b)/2)
        if index(t)<k:
            return point(t)
        return walk(a,t,depth+1) or walk(t,b,depth+1)

    w=walk(lo,hi,0)
    return (True,None) if w is None else (False,w)


def certify_polynomial(A,lo,hi,k):
    """A[i][j] is an ascending list of rational polynomial coefficients."""
    n=len(A)
    if not 1<=n<=NMAX or any(len(row)!=n for row in A):
        raise ValueError("matrix shape")
    if type(k) is not int or not 1<=k<=n:
        raise ValueError("positive index target")
    lo,hi=rational(lo),rational(hi)
    if lo>hi:
        raise ValueError("interval")
    if any(not 1<=len(a)<=5 for row in A for a in row):
        raise ValueError("entry degree cap")
    A=[[poly(map(rational,a)) for a in row] for row in A]
    if any(A[i][j]!=A[j][i] for i in range(n) for j in range(n)):
        raise ValueError("symmetry")
    return _decide(characteristic(A),lo,hi,k)


def certify_affine(d,A,B,lo,hi,b,tau=1):
    """Decide n_+(tau D-Y Y^T)>=n-b, with Y=A+t B."""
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


def actual(d,A,B,t,tau):
    Y=[[F(a)+t*v for a,v in zip(x,y)] for x,y in zip(A,B)]
    return [[(tau*d[i] if i==j else 0)-sum(x*y for x,y in zip(Y[i],Y[j]))
             for j in range(len(d))] for i in range(len(d))]


def selftest():
    import random
    # Strict equality at an isolated irrational parameter; both sides pass.
    C=[[[4,0,-4,0,1],[0]],[[0],[-1]]]
    ok,w=certify_polynomial(C,1,2,1)
    assert not ok and w["kind"]=="algebraic" and w["index"]==0
    assert count_open(sturm(w["polynomial"]),*w["interval"])==1
    C[0][0][0]=5
    assert certify_polynomial(C,1,2,1)==(True,None)
    # Permanent zero direction; determinant alone is identically zero.
    C=[[[1],[0],[0]],[[0],[0],[0]],[[0],[0],[-1,1]]]
    assert certify_polynomial(C,0,2,1)==(True,None)
    assert not certify_polynomial(C,0,2,2)[0]
    # Multiple rank events, including rational endpoints.
    C=[[[0,-1,1],[0]],[[0],[1]]]
    assert certify_polynomial(C,0,2,1)==(True,None)
    assert not certify_polynomial(C,0,2,2)[0]
    # Repeated root and open-interval counting at endpoints.
    P=poly([0,0,1,-2,1])
    assert count_open(sturm(P),F(0),F(1))==0
    assert count_open(sturm(P),F(-1),F(2))==2
    # One-entry box with misleading endpoint index.
    assert not certify_affine([1,1],[[0,2],[2,0]],[[1,0],[0,0]],-4,4,1)[0]
    # Actual multirow Gram family with isolated irrational equality.
    # Eliminating P=-16/9 gives [[0,18*t*t-1],[18*t*t-1,0]].
    A=[[F(5,3),0,0],[0,0,1],[0,0,1]]
    B=[[0,0,0],[4,3,0],[4,-3,0]]
    ok,w=certify_affine([1,1,1],A,B,0,1,2)
    assert not ok and w['kind']=='algebraic' and w['index']==0
    assert count_open(sturm(w['polynomial']),*w['interval'])==1
    assert certify_affine([1,F(101,100),F(101,100)],A,B,0,1,2)[0]
    # A genuinely multirow affine family.
    assert certify_affine([2,2],[[0,0],[0,0]],[[1,0],[0,1]],-1,1,0)[0]
    assert not certify_affine([1,1],[[0,0],[0,0]],[[1,0],[0,1]],-1,1,0)[0]
    rng=random.Random(2116)
    accept=reject=checks=lines=alg=0
    for kind,cases in (("row",90),("multirow",45)):
        for _ in range(cases):
            n=rng.randint(1,3); m=rng.randint(1,3); r=rng.randrange(n); b=rng.randrange(n)
            d=[rng.randint(1,4) for _ in range(n)]
            A=[[F(rng.randint(-3,3),2) for _ in range(m)] for _ in range(n)]
            B=[[F(rng.randint(-2,2),2) if kind=="multirow" or i==r else F(0)
                for j in range(m)] for i in range(n)]
            tau=F(rng.randint(1,4),4)
            ok,w=certify_affine(d,A,B,-1,1,b,tau)
            if kind=="row":
                assert ok==line_oracle(d,A,B[r],r,-1,1,b,tau)[0]
                lines+=1
            if ok:
                accept+=1
                for j in range(-6,7):
                    assert _independent_index(actual(d,A,B,F(j,6),tau))>=n-b
                    checks+=1
            else:
                reject+=1
                if w["kind"]=="rational":
                    assert -1<=w["t"]<=1
                    assert _independent_index(actual(d,A,B,w["t"],tau))==w["index"]<n-b
                    checks+=1
                else:
                    alg+=1
                    assert count_open(sturm(w["polynomial"]),*w["interval"])==1
                    assert w["index"]<n-b
    print(f"rank-event: {accept} accepted, {reject} declined, {checks} independent rational inertia comparisons, {lines} line-oracle comparisons, {alg} random algebraic witnesses")


if __name__=="__main__":
    selftest()
