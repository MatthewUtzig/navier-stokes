"""Exact whole-cell bounds from a polynomial moving-center velocity jet.

Uniform velocity/gradient errors are supplied hypotheses, not PDE verification.
"""
from fractions import Fraction as F
from math import comb
from dss_forward_ode_box import SCHEMA as ODE_SCHEMA, rat, iv, require

SCHEMA = "navier_stokes.dss_center_jet_boxes.v1"
ZERO = F(0)
HALF = F(1,2)


def poly(x):
    require(type(x) is list and 1 <= len(x) <= 9, "invalid_polynomial_degree")
    return tuple(map(rat,x))


def vec(x,parse):
    require(type(x) is list and len(x)==3, "invalid_vector_shape")
    return tuple(map(parse,x))


def mat(x,parse):
    return vec(x,lambda row:vec(row,parse))


def evaluate(a,t):
    return sum((v*t**k for k,v in enumerate(a)),ZERO)


def diff(a,h):
    return tuple(k*a[k]/h for k in range(1,len(a))) or (ZERO,)


def add_poly(*terms):
    n=max(len(p) for _,p in terms)
    return tuple(sum((c*p[k] for c,p in terms if k<len(p)),ZERO) for k in range(n))


def bernstein(a):
    n=len(a)-1
    return tuple(sum((a[k]*F(comb(j,k),comb(n,k)) for k in range(j+1)),ZERO)
                 for j in range(n+1))


def split(b):
    l,r=[b[0]],[b[-1]]
    while len(b)>1:
        b=tuple((a+c)/2 for a,c in zip(b,b[1:]))
        l.append(b[0]); r.append(b[-1])
    return tuple(l),tuple(reversed(r))


def subdivide(b,depth):
    out=[b]
    for _ in range(depth):
        out=[x for b in out for x in split(b)]
    return out


def shifted(b,e):
    return min(b)+e[0], max(b)+e[1]


def intersect(a,b):
    v=max(a[0],b[0]),min(a[1],b[1])
    require(v[0]<=v[1], "inconsistent_endpoint_or_trace")
    return v


def trace_tighten(G):
    """Intersect diagonal intervals with exact incompressibility tr G=0."""
    a=[list(row) for row in G]
    for i in range(3):
        js=[j for j in range(3) if j!=i]
        a[i][i]=intersect(a[i][i],(-sum(a[j][j][1] for j in js),
                                     -sum(a[j][j][0] for j in js)))
    return tuple(tuple(row) for row in a)


def square_mean(b):
    n=len(b)-1
    return sum((x*y*F(comb(n,i)*comb(n,j),(2*n+1)*comb(2*n,i+j))
                for i,x in enumerate(b) for j,y in enumerate(b)),ZERO)


def uncertain_square_mean_upper(b,e):
    """Bound mean (p(t)+err(t))^2 for arbitrary err(t) in e."""
    mid=(e[0]+e[1])/2
    radius=(e[1]-e[0])/2
    g=tuple(v+mid for v in b)
    abs_mean=sum(map(abs,g),ZERO)/len(g)
    return square_mean(g)+2*radius*abs_mean+radius**2


def serialize(x):
    s=str(x)
    require(len(s)<=128,"downstream_rational_string_budget")
    return s


def box_json(a):
    return [serialize(v) for v in a]


def parse_cell(cell):
    require(type(cell) is dict and set(cell)=={
        "dt","center","velocity","gradient","velocity_error","gradient_error"},
        "invalid_jet_cell")
    h=rat(cell["dt"])
    require(h>0,"nonpositive_cell_width")
    return h,vec(cell["center"],poly),vec(cell["velocity"],poly),mat(cell["gradient"],poly),vec(cell["velocity_error"],iv),mat(cell["gradient_error"],iv)


def endpoint(a,e,t):
    z=evaluate(a,F(t))
    return z+e[0],z+e[1]


def check_joins(cells):
    """Exact C1 periodic center and necessary continuous jet compatibility."""
    for prev,nxt in zip(cells,cells[1:]+cells[:1]):
        h,c,v,G,ev,eG=prev
        k,d,w,J,ew,eJ=nxt
        for i in range(3):
            require(evaluate(c[i],F(1))==d[i][0],"center_not_periodic_C0")
            require(evaluate(diff(c[i],h),F(1))==diff(d[i],k)[0],
                    "center_not_periodic_C1")
            intersect(endpoint(v[i],ev[i],1),endpoint(w[i],ew[i],0))
        edge=tuple(tuple(intersect(endpoint(G[i][j],eG[i][j],1),
                                   endpoint(J[i][j],eJ[i][j],0))
                         for j in range(3)) for i in range(3))
        trace_tighten(edge)


def enclose_jet(data):
    result={"status":"REJECTED","source_jet_verified":False,
            "full_pde_certificate_verified":False,"dispatch_authorized":False}
    try:
        require(type(data) is dict and set(data)=={
            "schema","nu","cells","split_depth","order","round_bits"}
            and data["schema"]==SCHEMA,"invalid_schema")
        nu=rat(data["nu"])
        require(nu>0,"nonpositive_viscosity")
        depth,p,bits=data["split_depth"],data["order"],data["round_bits"]
        require(type(depth) is int and 0<=depth<=6,"invalid_split_depth")
        require(type(p) is int and 2<=p<=12,"invalid_order")
        require(type(bits) is int and 16<=bits<=96,"invalid_round_bits")
        cells=data["cells"]
        require(type(cells) is list and 1<=len(cells)<=64
                and len(cells)*(1<<depth)<=64,"cell_budget")
        parsed=[parse_cell(cell) for cell in cells]
        check_joins(parsed)
        ode_cells=[]
        energy=ZERO
        n=1<<depth
        period=sum((cell[0] for cell in parsed),ZERO)
        defect_boxes=[]
        for h,c,v,G,ev,eG in parsed:
            Bgrid=tuple(tuple(subdivide(bernstein(G[i][j]),depth)
                              for j in range(3)) for i in range(3))
            # Preserve polynomial correlations in the alternative formula
            # G_ii = -sum_{j != i} G_jj, before taking interval hulls.
            trgrid=tuple(subdivide(bernstein(add_poly(*[(F(-1),G[j][j])
                              for j in range(3) if j!=i])),depth) for i in range(3))
            terr=tuple((-sum(eG[j][j][1] for j in range(3) if j!=i),
                        -sum(eG[j][j][0] for j in range(3) if j!=i)) for i in range(3))
            hgrid=tuple(subdivide(bernstein(add_poly((HALF,c[i]),(F(1),v[i]),
                                                   (F(-1),diff(c[i],h)))),depth)
                        for i in range(3))
            for k in range(n):
                cellG=trace_tighten(tuple(tuple(
                    intersect(shifted(Bgrid[i][j][k],eG[i][j]),shifted(trgrid[i][k],terr[i]))
                    if i==j else shifted(Bgrid[i][j][k],eG[i][j])
                    for j in range(3)) for i in range(3)))
                B=tuple(tuple(tuple(z+(HALF if i==j else ZERO) for z in cellG[i][j])
                              for j in range(3)) for i in range(3))
                ode_cells.append({"dt":serialize(h/n),"B":[[box_json(a) for a in row] for row in B]})
                defect_boxes.append([box_json(shifted(hgrid[i][k],ev[i])) for i in range(3)])
                energy+=h/n*sum((uncertain_square_mean_upper(hgrid[i][k],ev[i])
                                 for i in range(3)),ZERO)
        result.update(status="ENCLOSED_CONDITIONAL_ON_JET_ERRORS",
                      ode_input={"schema":ODE_SCHEMA,"nu":serialize(nu),
                                 "cells":ode_cells,"order":p,"round_bits":bits},
                      period=serialize(period), center_defect_mean_square_upper=serialize(energy/period),
                      center_defect_boxes=defect_boxes)
        return result
    except (ValueError,ZeroDivisionError) as exc:
        result["reason"]=str(exc)
        return result
