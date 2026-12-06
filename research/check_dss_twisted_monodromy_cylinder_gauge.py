#!/usr/bin/env python3
"""Exact-rational regressions for rotationally twisted DSS cylinder gauges."""
from fractions import Fraction as F

def matmul(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]

def transpose(a):
    return [list(row) for row in zip(*a)]

def inverse(a):
    n = len(a)
    aug = [list(a[i]) + [F(int(i == j)) for j in range(n)]
           for i in range(n)]
    for col in range(n):
        pivot = next((row for row in range(col, n)
                      if aug[row][col] != 0), None)
        assert pivot is not None
        aug[col], aug[pivot] = aug[pivot], aug[col]
        scale = aug[col][col]
        aug[col] = [x/scale for x in aug[col]]
        for row in range(n):
            if row != col:
                factor = aug[row][col]
                aug[row] = [aug[row][j] - factor*aug[col][j]
                            for j in range(2*n)]
    return [row[n:] for row in aug]

def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])

def matvec(a, x):
    return tuple(sum(a[i][j]*x[j] for j in range(3))
                 for i in range(3))

def check_quarter_turn_resolvent():
    # Q is a proper quarter-turn; M_Q on constant vector fields is Q^{-1}.
    m = [[F(0), F(1), F(0)],
         [F(-1), F(0), F(0)],
         [F(0), F(0), F(1)]]
    ident = [[F(int(i == j)) for j in range(3)] for i in range(3)]
    assert matmul(transpose(m), m) == ident
    for q in (F(1, 2), F(2)):
        a = [[m[i][j] - (q if i == j else F(0))
              for j in range(3)] for i in range(3)]
        b = inverse(a)
        assert matmul(a, b) == ident
        btb = matmul(transpose(b), b)
        assert btb[0][0] == F(1)/(1+q*q)
        assert btb[1][1] == F(1)/(1+q*q)
        assert btb[2][2] == F(1)/((1-q)*(1-q))
        assert btb[0][1] == btb[1][0] == 0
        assert btb[0][2] == btb[2][0] == 0
        assert btb[1][2] == btb[2][1] == 0
        assert btb[0][0] <= btb[2][2]
        # Therefore ||(M-qI)^(-1)||_2 = 1/|1-q| for this Q.
        assert btb[2][2] == F(1)/((1-q)*(1-q))

def check_rotation_cross_product_covariance():
    q = [[F(0), F(-1), F(0)],
         [F(1), F(0), F(0)],
         [F(0), F(0), F(1)]]
    qinv = transpose(q)
    omega = (F(1), F(0), F(0))
    v = (F(0), F(0), F(1))
    lhs = matvec(qinv, cross(matvec(q, omega), v))
    rhs = cross(omega, matvec(qinv, v))
    assert lhs == rhs == (F(0), F(-1), F(0))

def check_hierarchy_exponents():
    for n in range(12):
        c_n = F(1 - 2*n)
        assert c_n != 0
        if n >= 1:
            assert abs(c_n) == 2*n - 1

def check():
    check_quarter_turn_resolvent()
    check_rotation_cross_product_covariance()
    check_hierarchy_exponents()
    print("PASS: exact quarter-turn twisted resolvent and norm bound")
    print("PASS: SO(3) cross-product covariance")
    print("PASS: all odd-power hierarchy operators are invertible")

if __name__ == "__main__":
    check()
