"""Bounded exact polynomial state transport with correlated graph maps."""
from fractions import Fraction as F
from bernstein_cell_bound import load, rat, require, power_to_bernstein
from bernstein_characteristic_bound import add_scaled, verify as verify_psd
from bernstein_principal_minor_bound import multiply
from b41_parametric_signed_tree import (
    pairs, zeros, add, parse_matrix, matrix_input, prepare, _verify_prepared
)

SCHEMA="navier_stokes.polynomial_state_maps.v1"
MAX_MAP_DEG=6
MAX_ARITH_DEG=14


def keys(data, names):
    require(type(data) is dict and set(data)==set(names.split()),"invalid fields")


def cap(p, degree=MAX_ARITH_DEG):
    require(all(0<=a<=degree and 0<=b<=degree and
                v.numerator.bit_length()<=2048 and v.denominator.bit_length()<=2048
                for (a,b),v in p.items()),"polynomial arithmetic cap exceeded")
    return p


def rect(n,m):
    return [[{} for _ in range(m)] for _ in range(n)]


def eye(n):
    return [[{(0,0):F(1)} if i==j else {} for j in range(n)] for i in range(n)]


def parse_map(n,m,terms):
    require(type(terms) is list and len(terms)<=9*n*m,"invalid map term count")
    out=rect(n,m)
    for t in terms:
        require(type(t) is list and len(t)==5,"invalid map term")
        i,j,a,b,v=t
        require(all(type(k) is int for k in (i,j,a,b)) and
                0<=i<n and 0<=j<m and 0<=a<=2 and 0<=b<=2 and
                (a,b) not in out[i][j],"invalid or duplicate map index")
        out[i][j][a,b]=rat(v)
    return [[{k:v for k,v in p.items() if v} for p in r] for r in out]


def terms(A):
    return [[i,j,a,b,str(v)] for i,row in enumerate(A)
            for j,p in enumerate(row) for (a,b),v in sorted(p.items()) if v]


def transpose(A,k):
    return [[r[j] for r in A] for j in range(k)]


def mm(A,B,k,degree=MAX_MAP_DEG):
    out=rect(len(A),k)
    for i,row in enumerate(A):
        for j in range(k):
            for t,p in enumerate(row):
                add_scaled(out[i][j],multiply(p,B[t][j]))
            cap(out[i][j],degree)
    return out


def plus(A,B):
    out=[[dict(p) for p in row] for row in A]
    for i,row in enumerate(B):
        for j,p in enumerate(row):
            add_scaled(out[i][j],p)
            cap(out[i][j],MAX_MAP_DEG)
    return out


def graph(Z,L,b):
    a0=len(Z[0])
    return [z+l for z,l in zip(Z,L)]+[r+e for r,e in zip(rect(b,a0),eye(b))]


def pullback(M,P):
    n=len(P); k=len(P[0])
    full=[[M[min(i,j),max(i,j)] for j in range(n)] for i in range(n)]
    MP=mm(full,P,k,MAX_ARITH_DEG)
    R=mm(transpose(P,k),MP,k,MAX_ARITH_DEG)
    require(all(R[i][j]==R[j][i] for i,j in pairs(k)),"pullback symmetry failure")
    return {(i,j):R[i][j] for i,j in pairs(k)}


def state(raw):
    a,b=raw["a"],raw["b"]
    require(type(a) is int and type(b) is int and a>=1 and b>=0 and a+b<=4,
            "invalid state dimensions")
    return a,b,parse_matrix(a+b,raw["form_terms"]),parse_map(a,b,raw["L_terms"])


def quotient_bound(Z,L,gauge,threshold):
    a0=len(Z[0])
    z=[r for i,r in enumerate(Z) if i not in gauge]
    l=[r for i,r in enumerate(L) if i not in gauge]
    U=F(0)
    for row in l:
        for p in row:
            U+=max(abs(v) for r in power_to_bernstein(p) for v in r)**2
    scale=threshold/(1+U)
    M=mm(transpose(z,a0),z,a0,MAX_ARITH_DEG)
    for row in M:
        for p in row:
            for k in list(p):
                p[k]*=scale
                if not p[k]:
                    del p[k]
            cap(p)
    return dict(free_map_frobenius_squared_bound=str(U),metric_scale=str(scale),
                retained_state_map_terms=terms(z),conditional_lower_metric_terms=terms(M))


def verify(data):
    keys(data,"schema initial steps model_q_terms tree max_depth max_cells")
    require(data["schema"]==SCHEMA,"invalid polynomial state schema")
    depth,cells=data["max_depth"],data["max_cells"]
    require(type(depth) is int and 0<=depth<=6 and type(cells) is int and
            1<=cells<=256,"invalid global budget")
    raw=data["initial"]
    keys(raw,"a b form_terms L_terms")
    a,b,M,L=state(raw)
    a0=a; Z=eye(a)
    steps=data["steps"]
    require(type(steps) is list and len(steps)<=8,"invalid step count")
    visited=done=0
    initial=bound=False
    check_status=None
    def result(**extra):
        return dict(status="INCONCLUSIVE",visited_cells=visited,steps_checked=done,
                    initial_IsState_assumed=data["model_q_terms"] is None,
                    base_state_nonpositive_assumed=data["model_q_terms"] is None,
                    finite_dimensional_initial_IsState_verified=initial,
                    state_to_tree_comparison_verified=bound,
                    conditional_terminal_nonnegative=False,
                    finite_dimensional_model_nonnegative_verified=False,
                    actual_PDE_IsState_verified=False,upstream_mapping_verified=False,
                    full_certificate_verified=False,dispatch_authorized=False)|extra
    def check(n,D):
        nonlocal visited,check_status
        if visited>=cells:
            check_status="CELL_CAP"
            return False
        if any(n*a>12 or n*b>12 or a>6 or b>6 or len(str(v))>96
               for p in D.values() for (a,b),v in p.items()):
            check_status="COMPARISON_CAP"
            return False
        receipt=verify_psd(matrix_input(n,D,depth,cells-visited))
        visited+=receipt["visited"]; check_status=receipt["status"]
        return check_status=="CERTIFIED"
    if data["model_q_terms"] is not None:
        Q=parse_matrix(a,data["model_q_terms"])
        D=zeros(a+b); add(D,Q)
        add(D,pullback(M,graph(Z,L,b)),F(-1))
        if not check(a+b,D):
            return result(reason="initial-model-not-certified",comparison_status=check_status)
        initial=True
    for j,s in enumerate(steps):
        keys(s,"a b form_terms L_terms state_map_terms free_from_initial_terms free_from_new_terms")
        a1,b1,M1,L1=state(s)
        require(a0+b1<=4,"transport coordinate cap")
        A=parse_map(a1,a,s["state_map_terms"])
        B=parse_map(b,a0,s["free_from_initial_terms"])
        C=parse_map(b,b1,s["free_from_new_terms"])
        Z1=mm(A,Z,a0)
        P0=[x+y for x,y in zip(plus(Z,mm(L,B,a0)),mm(L,C,b1))]
        P0 += [x+y for x,y in zip(B,C)]
        D=pullback(M,P0); add(D,pullback(M1,graph(Z1,L1,b1)),F(-1))
        if not check(a0+b1,D):
            return result(reason="state-step-not-certified",failed_step=j,
                          comparison_status=check_status)
        a,b,M,L,Z=a1,b1,M1,L1,Z1
        done+=1
    at,bt,gauge,threshold,td,tc,residuals,root=prepare(data["tree"])
    require((at,bt)==(a,b),"terminal state/tree dimension mismatch")
    T=zeros(a+b); add(T,root)
    for R in residuals:
        add(T,R)
    D=zeros(a+b); add(D,M); add(D,T,F(-1))
    if not check(a+b,D):
        return result(reason="state-to-tree-not-certified",comparison_status=check_status)
    bound=True
    remaining=min(tc,cells-visited)
    if not remaining:
        return result(reason="global-cell-cap")
    r=_verify_prepared((a,b,gauge,threshold,min(depth,td),remaining,residuals,root))
    visited+=r["visited_cells"]
    if r["status"]!="CERTIFIED":
        return result(reason="terminal-tree-not-certified",tree_receipt=r)
    return result(status="CERTIFIED",conditional_terminal_nonnegative=True,
                  finite_dimensional_model_nonnegative_verified=initial,
                  strict_if_nonzero_retained_final_state=(a>len(gauge)),
                  final_state_map_terms=terms(Z),tree_receipt=r,
                  **quotient_bound(Z,L,gauge,threshold))


if __name__=="__main__":
    import json
    import sys
    print(json.dumps(verify(load(sys.argv[1])),sort_keys=True))
