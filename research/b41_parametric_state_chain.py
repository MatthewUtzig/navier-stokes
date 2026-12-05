"""Correlated polynomial state transport and exact terminal-tree binding."""
from fractions import Fraction as F
from bernstein_cell_bound import load, rat, require
from bernstein_characteristic_bound import add_scaled, verify as verify_psd
from b41_parametric_signed_tree import (
    pairs, zeros, add, parse_matrix, matrix_input, prepare, _verify_prepared
)

SCHEMA="navier_stokes.parametric_state_chain.v1"


def keys(data, names):
    require(type(data) is dict and set(data)==set(names.split()),"invalid fields")


def bounded(q):
    require(q.numerator.bit_length()<=1024 and q.denominator.bit_length()<=1024,
            "point arithmetic bit cap exceeded")
    return q


def rect(data,n,m):
    require(type(data) is list and len(data)==n,"invalid matrix row count")
    require(all(type(r) is list and len(r)==m for r in data),"invalid matrix shape")
    return [[rat(v) for v in row] for row in data]


def identity(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]


def mm(A,B,k):
    return [[bounded(sum((v*B[i][j] for i,v in enumerate(row)),F(0)))
             for j in range(k)] for row in A]


def plus(A,B):
    return [[bounded(x+y) for x,y in zip(r,s)] for r,s in zip(A,B)]


def transpose(A,k):
    return [[r[j] for r in A] for j in range(k)]


def graph(Z,L,b):
    a0=len(Z[0])
    return [z+l for z,l in zip(Z,L)]+[[F(0)]*a0+r for r in identity(b)]


def pullback(M,P):
    n=len(P); k=len(P[0])
    out=zeros(k)
    for i,j in pairs(k):
        for r in range(n):
            for s in range(n):
                scale=bounded(P[r][i]*P[s][j])
                if scale:
                    add_scaled(out[i,j],M[min(r,s),max(r,s)],scale)
    return out


def state(raw):
    a,b=raw["a"],raw["b"]
    require(type(a) is int and type(b) is int and a>=1 and b>=0 and a+b<=4,
            "invalid state dimensions")
    return a,b,parse_matrix(a+b,raw["form_terms"]),rect(raw["L"],a,b)


def inverse(A):
    n=len(A)
    aug=[r[:]+e for r,e in zip(A,identity(n))]
    for i in range(n):
        p=next((j for j in range(i,n) if aug[j][i]),None)
        require(p is not None,"singular quotient metric")
        aug[i],aug[p]=aug[p],aug[i]
        q=aug[i][i]
        aug[i]=[bounded(v/q) for v in aug[i]]
        for j in range(n):
            if j!=i:
                q=aug[j][i]
                aug[j]=[bounded(x-q*y) for x,y in zip(aug[j],aug[i])]
    return [r[n:] for r in aug]


def lower_metric(Z,L,gauge,threshold):
    a0=len(Z[0])
    z=[r for i,r in enumerate(Z) if i not in gauge]
    l=[r for i,r in enumerate(L) if i not in gauge]
    if not z:
        return [["0"]*a0 for _ in range(a0)]
    gram=plus(identity(len(z)),mm(l,transpose(l,len(l[0])),len(z)))
    m=mm(transpose(z,a0),mm(inverse(gram),z,a0),a0)
    return [[str(bounded(threshold*x)) for x in r] for r in m]


def verify(data):
    keys(data,"schema initial steps model_q_terms tree max_depth max_cells")
    require(data["schema"]==SCHEMA,"invalid state-chain schema")
    depth,cells=data["max_depth"],data["max_cells"]
    require(type(depth) is int and 0<=depth<=6 and type(cells) is int and
            1<=cells<=256,"invalid global budget")
    raw=data["initial"]
    keys(raw,"a b form_terms L")
    a,b,M,L=state(raw)
    a0=a; Z=identity(a)
    steps=data["steps"]
    require(type(steps) is list and len(steps)<=8,"invalid step count")
    visited=0
    initial=False
    done=0
    bound=False
    def result(**extra):
        return dict(status="INCONCLUSIVE",visited_cells=visited,
                    steps_checked=done,initial_IsState_assumed=data["model_q_terms"] is None,
                    base_state_nonpositive_assumed=data["model_q_terms"] is None,
                    finite_dimensional_initial_IsState_verified=initial,
                    state_to_tree_comparison_verified=bound,
                    conditional_terminal_nonnegative=False,
                    finite_dimensional_model_nonnegative_verified=False,
                    actual_PDE_IsState_verified=False,upstream_mapping_verified=False,
                    full_certificate_verified=False,dispatch_authorized=False)|extra
    def check(n,D):
        nonlocal visited
        if visited>=cells:
            return False
        r=verify_psd(matrix_input(n,D,depth,cells-visited))
        visited+=r["visited"]
        return r["status"]=="CERTIFIED"
    if data["model_q_terms"] is not None:
        Q=parse_matrix(a,data["model_q_terms"])
        D=zeros(a+b)
        add(D,Q)
        add(D,pullback(M,graph(Z,L,b)),F(-1))
        if not check(a+b,D):
            return result(reason="initial-model-not-certified")
        initial=True
    for j,s in enumerate(steps):
        keys(s,"a b form_terms L state_map free_from_initial free_from_new")
        a1,b1,M1,L1=state(s)
        require(a0+b1<=4,"transport coordinate cap")
        A=rect(s["state_map"],a1,a)
        B=rect(s["free_from_initial"],b,a0)
        C=rect(s["free_from_new"],b,b1)
        Z1=mm(A,Z,a0)
        P0=[x+y for x,y in zip(plus(Z,mm(L,B,a0)),mm(L,C,b1))]
        P0 += [x+y for x,y in zip(B,C)]
        P1=graph(Z1,L1,b1)
        D=pullback(M,P0)
        add(D,pullback(M1,P1),F(-1))
        if not check(a0+b1,D):
            return result(reason="state-step-not-certified",failed_step=j)
        a,b,M,L,Z=a1,b1,M1,L1,Z1
        done+=1
    t=prepare(data["tree"])
    at,bt,gauge,threshold,td,tc,residuals,root=t
    require((at,bt)==(a,b),"terminal state/tree dimension mismatch")
    T=zeros(a+b)
    add(T,root)
    for R in residuals:
        add(T,R)
    D=zeros(a+b)
    add(D,M); add(D,T,F(-1))
    if not check(a+b,D):
        return result(reason="state-to-tree-not-certified")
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
                  conditional_initial_Q_lower_metric=lower_metric(Z,L,gauge,threshold),
                  final_state_map=[[str(x) for x in row] for row in Z],
                  tree_receipt=r)


if __name__=="__main__":
    import json
    import sys
    print(json.dumps(verify(load(sys.argv[1])),sort_keys=True))
