"""Exact positive-index decision for a single affine row in B.41.

Only the normalized finite-dimensional lower form is checked.
A false result supplies an exact bad parameter for that lower form,
not a counterexample to the original PDE quadratic form.
"""
from fractions import Fraction as F

NMAX, INPUT_BITS, WORK_BITS = 12, 128, 4096


def checked(q, cap=WORK_BITS):
    if max(q.numerator.bit_length(), q.denominator.bit_length()) > cap:
        raise OverflowError("rational bit budget exceeded")
    return q


def rational(x):
    if type(x) not in (int, F):
        raise ValueError("exact int/Fraction required")
    return checked(F(x), INPUT_BITS)


def dot(x, y):
    return checked(sum((checked(a*b) for a, b in zip(x, y)), F(0)))


def product(u, v):
    """Coefficients of product of two affine polynomials."""
    return [checked(u[0]*v[0]),
            checked(u[0]*v[1]+u[1]*v[0]), checked(u[1]*v[1])]


def evaluate(c, t):
    return checked(checked(checked(c[2]*t+c[1])*t)+c[0])


def certify(d, rows, slope, row, lo, hi, b, tau=1):
    """Return (True, None) or (False, exact failing t).

    H >= D - Y(t)Y(t)^T is an external hypothesis.  Decide whether
    tau*D-Y(t)Y(t)^T has >= n-b strictly positive eigenvalues for
    every t in [lo,hi], with only rows[row] varying by t*slope.
    Invalid or over-budget input raises; it never certifies.
    """
    n = len(d)
    if not 1 <= n <= NMAX or len(rows) != n:
        raise ValueError("matrix dimensions")
    if type(row) is not int or not 0 <= row < n:
        raise ValueError("row")
    if type(b) is not int or not 0 <= b < n:
        raise ValueError("bad-index budget")
    m = len(slope)
    if not 1 <= m <= NMAX or any(len(r) != m for r in rows):
        raise ValueError("matrix dimensions")
    d = list(map(rational, d))
    a = [list(map(rational, r)) for r in rows]
    v = list(map(rational, slope))
    lo, hi, tau = map(rational, (lo, hi, tau))
    if min(d) <= 0 or not 0 < tau <= 1 or lo > hi:
        raise ValueError("invalid metric, threshold or interval")
    k = n-b
    y = a[row]
    rest = [i for i in range(n) if i != row]
    P = [[checked((tau*d[i] if i == j else 0)-dot(a[i], a[j]))
          for j in rest] for i in rest]
    U = [[-dot(a[i], y), -dot(a[i], v)] for i in rest]
    s = [checked(tau*d[row]-dot(y,y)), checked(-2*dot(y,v)), -dot(v,v)]
    pos = 0
    # Exact congruence with scalar or zero-diagonal saddle pivots.
    while P:
        l = len(P)
        diag = next((i for i in range(l) if P[i][i]), None)
        if diag is not None:
            I = [diag]
            p = P[diag][diag]
            inv = [[checked(1/p)]]
            pos += int(p > 0)
        else:
            pair = next(((i,j) for i in range(l) for j in range(i+1,l)
                         if P[i][j]), None)
            if pair is None:
                break
            i,j = pair
            I = [i,j]
            q = checked(1/P[i][j])
            inv = [[F(0),q],[q,F(0)]]
            pos += 1
        J = [i for i in range(l) if i not in I]
        # W = P[J,I] P[I,I]^-1.
        W = [[dot([P[j][i] for i in I], [inv[t][h] for t in range(len(I))])
              for h in range(len(I))] for j in J]
        Pnew = [[checked(P[j][z]-dot(W[r],[P[i][z] for i in I]))
                 for z in J] for r,j in enumerate(J)]
        Unew = [[checked(U[j][h]-dot(W[r],[U[i][h] for i in I]))
                 for h in range(2)] for r,j in enumerate(J)]
        for r,i in enumerate(I):
            for h,j in enumerate(I):
                p = product(U[i],U[j])
                s = [checked(s[c]-checked(inv[r][h]*p[c])) for c in range(3)]
        P,U = Pnew,Unew
    if pos >= k:
        return True,None
    if pos+1 < k:
        return False,lo
    # Remaining P is zero.  A nonzero coupling into its kernel
    # produces one positive and one negative eigenvalue, regardless of s.
    candidate = None
    for u0,u1 in U:
        if not u1:
            if u0:
                return True,None
        else:
            t = checked(-u0/u1)
            if candidate is not None and t != candidate:
                return True,None
            candidate = t
    if candidate is not None:
        if not lo <= candidate <= hi:
            return True,None
        return (True,None) if evaluate(s,candidate)>0 else (False,candidate)
    # All null couplings vanish identically (also covers invertible P).
    points = [lo,hi]
    if s[2] > 0:
        t = checked(-s[1]/(2*s[2]))
        if lo < t < hi:
            points.append(t)
    t = min(points, key=lambda t:evaluate(s,t))
    return (True,None) if evaluate(s,t)>0 else (False,t)


def _independent_index(A):
    """Faddeev-LeVerrier + Descartes, exact for real-rooted char poly."""
    n = len(A)
    B = [[F(i==j) for j in range(n)] for i in range(n)]
    c = [F(1)]
    for k in range(1,n+1):
        AB = [[sum((A[i][l]*B[l][j] for l in range(n)),F(0))
               for j in range(n)] for i in range(n)]
        ck = -sum((AB[i][i] for i in range(n)),F(0))/k
        c.append(ck)
        B = [[AB[i][j]+(ck if i==j else 0) for j in range(n)] for i in range(n)]
    signs = [q>0 for q in c if q]
    return sum(a!=b for a,b in zip(signs,signs[1:]))


def _actual(d,rows,slope,row,t,tau):
    Y = [[F(y)+(F(t)*slope[j] if i==row else 0) for j,y in enumerate(r)]
         for i,r in enumerate(rows)]
    return [[(F(tau)*d[i] if i==j else 0)-sum(x*y for x,y in zip(Y[i],Y[j]))
             for j in range(len(d))] for i in range(len(d))]


def selftest():
    import random
    # Vertex-only false acceptance: positive index one at both endpoints,
    # but zero in the middle.  Exact witness must be t=0.
    args = ([1,1],[[0,2],[2,0]],[1,0],0,-4,4,1)
    assert certify(*args)==(False,F(0))
    for t in (-4,4):
        assert _independent_index(_actual(*args[:4],t,1))==1
    # Singular fixed block, coupling vanishes only at zero.
    assert certify([1,1],[[0,F(1,2)],[1,0]],[1,0],0,-2,2,1)==(True,None)
    assert certify([1,1],[[0,1],[1,0]],[1,0],0,-2,2,1)==(False,F(0))
    assert certify([1,1],[[0,1],[1,0]],[1,0],0,1,2,1)==(True,None)
    # Zero-diagonal saddle pivot; two independent positive directions.
    assert certify([1,1,1],[[0,F(1,2)],[1,0],[1,0]],[0,0],0,-1,1,1)==(True,None)
    # Null block with identically zero coupling, strict boundary.
    assert certify([1,1],[[0,1],[1,0]],[0,0],0,-1,1,1)[0] is False
    assert certify([1],[[0]],[1],0,-1,1,0)[0] is False
    assert certify([1],[[0]],[1],0,F(-1,2),F(1,2),0)==(True,None)
    # Independent exact characteristic sign count on all sampled parameters;
    # every declined mathematical instance yields a genuine exact witness.
    rng=random.Random(2104)
    accepted=declined=checks=0
    for _ in range(260):
        n=rng.randint(1,5); m=rng.randint(1,5)
        d=[rng.randint(1,5) for _ in range(n)]
        A=[[F(rng.randint(-4,4),2) for _ in range(m)] for _ in range(n)]
        v=[F(rng.randint(-3,3),2) for _ in range(m)]
        r=rng.randrange(n); b=rng.randrange(n); tau=F(rng.randint(1,4),4)
        ok,w=certify(d,A,v,r,-2,2,b,tau)
        if ok:
            accepted+=1
            assert w is None
            for j in range(-6,7):
                assert _independent_index(_actual(d,A,v,r,F(j,3),tau))>=n-b
                checks+=1
        else:
            declined+=1
            assert -2<=w<=2
            assert _independent_index(_actual(d,A,v,r,w,tau))<n-b
            checks+=1
    for bad in (True,0.5,2**129):
        try:
            certify([bad],[[0]],[0],0,0,0,0)
        except (ValueError,OverflowError):
            pass
        else:
            raise AssertionError("bad input accepted")
    print(f"affine-row Schur: {accepted} accepted, {declined} declined; "
          f"{checks} independent rational inertia comparisons; explicit cases passed")


if __name__ == "__main__":
    selftest()
