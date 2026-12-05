"""Bounded exact-rational Peano--Baker enclosures for forward M and Q.

The supplied time-cell drift boxes are hypotheses, not verified PDE data.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial
import re

SCHEMA = "navier_stokes.forward_ode_boxes.v1"
ZERO = (F(0), F(0))
ONE = (F(1), F(1))


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def rat(x):
    if type(x) is int:
        require(x.bit_length() <= 512, "integer_too_large")
        return F(x)
    require(type(x) is str and 1 <= len(x) <= 128
            and re.fullmatch(r"-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?", x),
            "invalid_exact_rational")
    return F(x)


def iv(x):
    require(type(x) is list and len(x) == 2, "invalid_interval")
    lo, hi = map(rat,x)
    require(lo <= hi, "reversed_interval")
    return lo,hi


def matrix3(x):
    require(type(x) is list and len(x) == 3
            and all(type(row) is list and len(row) == 3 for row in x),
            "invalid_drift_shape")
    return tuple(tuple(iv(v) for v in row) for row in x)


def iadd(x,y):
    return x[0]+y[0],x[1]+y[1]


def iscale(c,x):
    a,b = c*x[0],c*x[1]
    return min(a,b),max(a,b)


def imul(x,y):
    v = [a*b for a,b in product(x,y)]
    return min(v),max(v)


def outward(x,bits):
    """Outward dyadic rounding, including negative endpoints."""
    D = 1 << bits
    a,b = x
    l = (a.numerator*D)//a.denominator
    u = -((-b.numerator*D)//b.denominator)
    require(max(l.bit_length(),u.bit_length()) <= 4096, "endpoint_budget")
    return F(l,D),F(u,D)


def identity(n):
    return tuple(tuple(ONE if i == j else ZERO for j in range(n)) for i in range(n))


def transpose(a):
    return tuple(zip(*a))


def mm(a,b,bits):
    n = len(a)
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            v = ZERO
            for k in range(n):
                v = iadd(v,imul(a[i][k],b[k][j]))
            row.append(outward(v,bits))
        out.append(tuple(row))
    return tuple(out)


def plus_scaled(a,c,b,bits):
    return tuple(tuple(outward(iadd(x,iscale(c,y)),bits)
                       for x,y in zip(u,v)) for u,v in zip(a,b))


def block(B,nu):
    # H = [[B, 4 nu I], [0, -B^T]].
    return tuple(tuple(
        B[i][j] if i < 3 and j < 3 else
        (4*nu,4*nu) if i < 3 and j == i+3 else
        iscale(-1,B[j-3][i-3]) if i >= 3 and j >= 3 else ZERO
        for j in range(6)) for i in range(6))


def structural_reach(H):
    """Positive-length support paths, not reflexive closure."""
    n = len(H)
    reach = [[H[i][j] != ZERO for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                reach[i][j] = reach[i][j] or (reach[i][k] and reach[k][j])
    return reach


def transition(H,h,order,bits):
    n = len(H)
    total = power = identity(n)
    nilpotent = False
    for k in range(1,order+1):
        power = mm(H,power,bits)
        if all(v == ZERO for row in power for v in row):
            nilpotent = True
            break
        total = plus_scaled(total,h**k/factorial(k),power,bits)
    if nilpotent:
        tail = F(0)
    else:
        L = max(sum(max(abs(a),abs(b)) for a,b in row) for row in H)
        z = h*L
        ratio = z/(order+2)
        if ratio >= 1:
            return None,None
        tail = z**(order+1)/factorial(order+1)/(1-ratio)
    reach = structural_reach(H)
    T = tuple(tuple(
        outward(iadd(total[i][j],(-tail,tail)),bits) if reach[i][j]
        else ONE if i == j else ZERO
        for j in range(n)) for i in range(n))
    return T,tail


def serialize(a):
    out = [[list(map(str,x)) for x in row] for row in a]
    require(all(len(v) <= 128 for row in out for x in row for v in x),
            "downstream_rational_string_budget")
    return out


def enclose(data):
    """Return ODE enclosures conditional on valid whole-cell drift boxes."""
    result = {"status":"REJECTED", "source_drift_verified":False,
              "full_pde_certificate_verified":False, "dispatch_authorized":False}
    try:
        require(type(data) is dict and set(data) == {
            "schema","nu","cells","order","round_bits"} and data["schema"] == SCHEMA,
            "invalid_schema")
        nu = rat(data["nu"])
        order,bits = data["order"],data["round_bits"]
        require(nu > 0, "nonpositive_viscosity")
        require(type(order) is int and 2 <= order <= 12, "invalid_order")
        require(type(bits) is int and 16 <= bits <= 96, "invalid_round_bits")
        cells = data["cells"]
        require(type(cells) is list and 1 <= len(cells) <= 64, "invalid_cell_count")
        parsed = []
        for cell in cells:
            require(type(cell) is dict and set(cell) == {"dt","B"}, "invalid_cell")
            h = rat(cell["dt"])
            require(h > 0, "nonpositive_cell_width")
            parsed.append((h,matrix3(cell["B"])))
        total = identity(6)
        tails = []
        for i,(h,B) in enumerate(parsed):
            T,tail = transition(block(B,nu),h,order,bits)
            if T is None:
                result.update(status="INCONCLUSIVE", reason="tail_ratio_not_below_one",
                              cell_index=i)
                return result
            tails.append(str(tail))
            total = mm(T,total,bits)
        M = tuple(tuple(total[i][j] for j in range(3)) for i in range(3))
        R = tuple(tuple(total[i][j+3] for j in range(3)) for i in range(3))
        raw = mm(R,transpose(M),bits)
        # Q is exactly symmetric; intersection tightens the two valid bounds.
        Q = tuple(tuple((max(raw[i][j][0],raw[j][i][0]),
                         min(raw[i][j][1],raw[j][i][1]))
                        for j in range(3)) for i in range(3))
        require(all(a <= b for row in Q for a,b in row), "empty_gramian_intersection")
        result.update(status="ENCLOSED_CONDITIONAL_ON_B_CELLS",
                      period=str(sum(h for h,_ in parsed)),
                      monodromy=serialize(M),forward_gramian=serialize(Q),
                      cell_tail_bounds=tails)
        return result
    except (ValueError,ZeroDivisionError) as exc:
        result["reason"] = str(exc)
        return result
