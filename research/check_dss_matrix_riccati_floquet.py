#!/usr/bin/env python3
"""Exact-rational matrix Riccati and Lyapunov-tail algebra checks."""
from fractions import Fraction as F
from itertools import product

I = [[F(i == j) for j in range(3)] for i in range(3)]
Z = [[F(0) for _ in range(3)] for _ in range(3)]


def T(a):
    return [list(r) for r in zip(*a)]


def add(a, b):
    return [[x+y for x, y in zip(u, v)] for u, v in zip(a, b)]


def scale(c, a):
    return [[c*x for x in r] for r in a]


def sub(a, b):
    return add(a, scale(-1, b))


def mul(a, b):
    return [[sum(x*y for x, y in zip(r, c)) for c in zip(*b)] for r in a]


def inv(a):
    n = len(a)
    rows = [list(r)+[F(i == j) for j in range(n)] for i, r in enumerate(a)]
    for i in range(n):
        pivot = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[pivot] = rows[pivot], rows[i]
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for j in range(n):
            if j != i:
                c = rows[j][i]
                rows[j] = [x-c*y for x, y in zip(rows[j], rows[i])]
    return [r[n:] for r in rows]


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


def quad(x, a):
    return mul(mul(T(x), a), x)[0][0]


def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def pd(a):
    return (a == T(a) and a[0][0] > 0
            and a[0][0]*a[1][1]-a[0][1]**2 > 0 and det3(a) > 0)


def psd(a):
    return (a == T(a) and all(a[i][i] >= 0 for i in range(3))
            and all(a[i][i]*a[j][j]-a[i][j]**2 >= 0
                    for i in range(3) for j in range(i+1, 3))
            and det3(a) >= 0)


riccati = scaling = squares = tail = 0
for nu, t, u in product((F(1,100), F(1,3), F(2)),
                         (F(-2), F(0), F(3,2)),
                         (F(-1), F(0), F(4,3))):
    L = [[F(1), t, F(0)], [u, F(2), F(1)], [F(0), F(1), F(1)]]
    A = add(I, mul(L, T(L)))
    assert pd(A)
    Ap = [[t, u, F(2)], [u, F(1), t], [F(2), t, -u]]
    K = [[F(0), F(1), t], [F(-1), F(0), u], [-t, -u, F(0)]]
    C = inv(A)
    # A B = 2 nu A^2 - A'/2 + K, with K skew.
    B = mul(C, add(sub(scale(2*nu, mul(A,A)), scale(F(1,2), Ap)), K))
    assert Ap == sub(scale(4*nu, mul(A,A)), add(mul(A,B), mul(T(B),A)))
    Cp = scale(-1, mul(mul(C,Ap),C))
    assert Cp == sub(add(mul(B,C), mul(C,T(B))), scale(4*nu,I))
    assert tr(mul(A,Cp)) == 2*tr(B)-4*nu*tr(A)
    riccati += 1
    for theta in (F(1,5), F(1,2), F(4,5)):
        At = scale(theta,A)
        Q = sub(add(scale(theta/2,Ap),
                    scale(F(1,2),add(mul(At,B),mul(T(B),At)))),
                scale(2*nu,mul(At,At)))
        assert Q == scale(2*nu*theta*(1-theta),mul(A,A))
        assert pd(Q)
        Qi = inv(Q)
        scaling += 1
        for h in ([[F(0)],[F(0)],[F(0)]],
                  [[F(1)],[F(-2)],[F(3,2)]],
                  [[F(2,3)],[t],[u]]):
            l = mul(At,h)
            penalty = quad(l,Qi)/4
            assert penalty == theta*quad(h,I)/(8*nu*(1-theta))
            shift = scale(F(1,2),mul(Qi,l))
            for r in ([[F(1)],[F(-2)],[F(0)]], scale(-1,shift)):
                assert quad(r,Q)+mul(T(r),l)[0][0]+penalty == quad(add(r,shift),Q)
                squares += 1

# Nonnormal inverse monodromy, spectral radius <1 but norm >1.
N = [[F(1,2),F(2),F(0)],[F(0),F(1,2),F(0)],[F(0),F(0),F(1,3)]]
# P - N P N^T = I, solved exactly by triangular substitution.
p22 = 1/(1-F(1,4))
p12 = p22/(1-F(1,4))
p11 = (1+2*p12+4*p22)/(1-F(1,4))
P = [[p11,p12,F(0)],[p12,p22,F(0)],[F(0),F(0),1/(1-F(1,9))]]
assert pd(P) and sub(P,mul(mul(N,P),T(N))) == I
q = F(99,100)
assert psd(sub(scale(q,P),mul(mul(N,P),T(N))))
C0 = I
assert psd(sub(P,C0))
# Exact infinite covariance is P; finite sums obey the certified PSD tail.
power = I
partial = Z
for n in range(0,16):
    remainder = sub(P,partial)
    assert psd(remainder)
    assert psd(sub(scale(q**n/(1-q),P),remainder))
    partial = add(partial,mul(mul(power,C0),T(power)))
    power = mul(N,power)
    tail += 1
assert (riccati,scaling,squares,tail)==(27,81,486,16)
print(f"PASS riccati={riccati}, scaling={scaling}, squares={squares}, tail={tail}")
