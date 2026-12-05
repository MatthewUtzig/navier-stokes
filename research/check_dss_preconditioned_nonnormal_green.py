"""Exact synthetic arithmetic checks for the preconditioned Green lemma.
Input bounds must be independently certified; not a PDE verifier.
"""
from fractions import Fraction as Q


def suffix_bounds(cells, jumps, eps):
    """Return E0 and a squared L2 error upper bound, exact rationals."""
    if not cells or len(jumps) != len(cells) - 1:
        raise ValueError("bad partition")
    if eps < 0 or any(j < 0 for j in jumps):
        raise ValueError("negative error budget")
    g, b, e2sq = Q(1), Q(eps), Q(0)
    for i in reversed(range(len(cells))):
        h, m, d = map(Q, cells[i])
        if h <= 0 or m < 0 or d < 0 or m*h >= 1:
            raise ValueError("invalid rational cell enclosure")
        if i < len(cells) - 1:
            b += jumps[i]
        g /= 1-m*h
        b += h*d
        e0 = g*b
        e2sq += h*e0**2
    return e0, e2sq


def evaluation_bound(b, q0, e0, e2, e2sq):
    b, q0, e0, e2, e2sq = map(Q, (b, q0, e0, e2, e2sq))
    if min(b, q0, e0, e2, e2sq) < 0 or e2**2 < e2sq:
        raise ValueError("invalid outward bounds")
    q = q0+e0
    if q >= 1:
        raise ValueError("Neumann threshold not certified")
    return (b+e2)/(1-q)


def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(2))
             for j in range(2)] for i in range(2)]


def integ_product(a,b):
    # Each polynomial is represented by ascending monomial coefficients.
    return sum(Q(x*y,i+j+1) for i,x in enumerate(a)
               for j,y in enumerate(b))


def check():
    I = [[Q(1),Q(0)],[Q(0),Q(1)]]
    M = [[Q(2),Q(1)],[Q(0),Q(1,2)]]
    H = [[I[i][j]-M[i][j] for j in range(2)] for i in range(2)]
    C = [[Q(-1),Q(-2)],[Q(0),Q(2)]]
    assert mm(C,H) == I and mm(H,C) == I
    P = [[(-2,1),(-2,0)],[(0,0),(1,1)]]
    for t in (Q(0),Q(1,3),Q(1,2),Q(1)):
        V = [[I[i][j]+(1-t)*(M[i][j]-I[i][j]) for j in range(2)]
             for i in range(2)]
        assert mm(C,V) == [[a+b*t for a,b in row] for row in P]
    G = [[sum(integ_product(P[i][k],P[j][k]) for k in range(2))
          for j in range(2)] for i in range(2)]
    assert G == [[Q(19,3),Q(-3)],[Q(-3),Q(7,3)]]
    a,d = 8-G[0][0],8-G[1][1]
    assert a>0 and d>0 and a*d-G[0][1]**2 == Q(4,9)
    assert Q(17,6)**2 > 8
    assert suffix_bounds([(Q(1),0,0)],[],0) == (0,0)
    assert evaluation_bound(Q(17,6),0,0,0,0) == Q(17,6)

    cells = [(Q(1,2),Q(1,2),Q(1,16)),(Q(1,2),Q(1,4),Q(1,8))]
    j,eps = Q(1,32),Q(1,32)
    e0,e2sq = suffix_bounds(cells,[j],eps)
    # Independent explicit expansion of the two suffixes.
    b1 = eps+Q(1,2)*Q(1,8)
    g1 = Q(8,7)
    b0 = b1+j+Q(1,2)*Q(1,16)
    g0 = Q(4,3)*g1
    assert e0 == g0*b0 == Q(5,21)
    assert e2sq == (e0**2+(g1*b1)**2)/2 == Q(481,14112)
    assert evaluation_bound(3,Q(1,10),e0,Q(1,5),e2sq) == Q(672,139)
    for bad in (
        lambda: suffix_bounds([(1,1,0)],[],0),
        lambda: suffix_bounds([(1,0,-1)],[],0),
        lambda: suffix_bounds([(1,0,0)],[-1],0),
        lambda: evaluation_bound(3,Q(1,2),Q(1,2),1,1),
        lambda: evaluation_bound(3,0,0,Q(1,2),1),
    ):
        try:
            bad()
        except ValueError:
            pass
        else:
            raise AssertionError("accepted invalid certificate arithmetic")
    print("PASS: exact Gram, endpoint, suffix error, and rejection fixtures")


if __name__ == "__main__":
    check()
