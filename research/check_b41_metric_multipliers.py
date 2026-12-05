"""Metric-guided rational witness generation for the #518 Schur test."""
from fractions import Fraction as F
from math import isqrt
from check_b41_lifted_schur import MAX_DIM, exact, matrix, spd, certificate

def sqrt_upper(q, bits):
    q = exact(q)
    if q < 0 or type(bits) is not int or not 1 <= bits <= 64:
        raise ValueError("radicand or precision")
    scale = 1 << bits
    # isqrt(floor(q*scale^2))+1 is strictly above sqrt(q)*scale.
    return F(isqrt(q.numerator*scale*scale//q.denominator)+1, scale)

def inverse_spd(g):
    n = len(g)
    if not 1 <= n <= MAX_DIM:
        raise ValueError("dimension")
    g = matrix(g,n,n)
    if not spd(g):
        raise ValueError("nonpositive metric base")
    a = [row+[F(i==j) for j in range(n)] for i,row in enumerate(g)]
    for j in range(n):
        p = a[j][j]
        a[j] = [v/p for v in a[j]]
        for i in range(n):
            if i != j:
                z = a[i][j]
                a[i] = [v-z*w for v,w in zip(a[i],a[j])]
    return [row[n:] for row in a]

def norm2(v,x):
    return sum(v[p]*x[p][q]*v[q] for p in range(len(v)) for q in range(len(v)))

def choose_multipliers(k_basis,c,r,metric,bits=24):
    """Return rational multipliers, and an upper bound on trace penalty."""
    n = len(k_basis)
    if not 1 <= n <= MAX_DIM or len(c) != n:
        raise ValueError("dimension")
    k,m = len(k_basis[0]),len(c[0])
    if not 1 <= k <= n or not 1 <= m <= MAX_DIM:
        raise ValueError("dimension")
    K = matrix(k_basis,n,k)
    C,R = (matrix(v,n,m) for v in (c,r))
    X = matrix(metric,k,k)
    if not spd(X):
        raise ValueError("nonpositive metric")
    if any(v < 0 for row in R for v in row):
        raise ValueError("negative radius")
    L = [sqrt_upper(norm2(row,X),bits) for row in K]
    A = [[F(0)]*m for _ in range(n)]
    upper = F(0)
    for j in range(m):
        b = [sum(C[i][j]*K[i][p] for i in range(n)) for p in range(k)]
        bp = sqrt_upper(norm2(b,X),bits)
        h = bp+sum(R[i][j]*L[i] for i in range(n))
        upper += h*h
        for i in range(n):
            A[i][j] = R[i][j]*h/L[i]
    return A,upper

def automatic_certificate(d,k_basis,c,r,eta=0,required=1,bits=24):
    """Construct and independently verify a witness at one fixed precision."""
    n = len(d)
    if not 1 <= n <= MAX_DIM or len(k_basis) != n:
        raise ValueError("dimension")
    k = len(k_basis[0])
    if not 1 <= k <= n:
        raise ValueError("dimension")
    K = matrix(k_basis,n,k)
    d = list(map(exact,d))
    eta = exact(eta)
    if min(d)<=0 or eta<0:
        raise ValueError("diagonal or margin")
    G = [[sum(d[i]*K[i][p]*K[i][q] for i in range(n))
          -(eta if p==q else 0) for q in range(k)] for p in range(k)]
    X = inverse_spd(G)
    A,upper = choose_multipliers(K,c,r,X,bits)
    M,w = certificate(d,K,c,r,A,eta,required)
    return A,M,w,upper
