"""Construct polynomial free-copy state maps and an exact inertia identity."""
from fractions import Fraction as F
from bernstein_cell_bound import load, require
from bernstein_characteristic_bound import add_scaled
from b41_parametric_signed_tree import zeros, parse_matrix, matrix_terms
from b41_polynomial_state_maps import (
    keys, state, eye, rect, mm, graph, pullback, terms
)

SCHEMA="navier_stokes.polynomial_free_copy.v1"


def unit(k,i):
    return [{(0,0):F(1)} if i==j else {} for j in range(k)]


def verify(data):
    keys(data,"schema old copied initial_slaved duplicate_form_terms")
    require(data["schema"]==SCHEMA,"invalid polynomial free-copy schema")
    raw=data["old"]
    keys(raw,"a b form_terms L_terms")
    a,b,M,L=state(raw)
    c,a0=data["copied"],data["initial_slaved"]
    require(type(c) is int and 1<=c<=b and a+b+2*c<=4,
            "invalid copy count or ambient cap")
    require(type(a0) is int and 1<=a0 and a0+b+c<=4,
            "invalid initial transport dimension")
    n,m,N=a+b,a+b+c,a+b+2*c
    Mt=parse_matrix(m,data["duplicate_form_terms"])
    D=[unit(n,i if i<a+c else i-c) for i in range(m)]
    require(pullback(Mt,D)==M,"duplicated diagonal restriction disagrees")

    W=[[Mt[min(i,j),max(i,j)] for j in range(m)]
       for i in range(a+c,a+2*c)]
    Mnew=zeros(N)
    def aug(i):
        return i if i<a else i+c
    for (i,j),p in Mt.items():
        Mnew[aug(i),aug(j)]=dict(p)
    for i in range(c):
        Mnew[a+i,a+c+i]={(0,0):F(1)}
        Mnew[a+i,a+2*c+i]={(0,0):F(-1)}

    # Pointwise invertible polynomial coordinate change:
    # old raw variables, h, d -> z, chi, f, f', u.
    P=[unit(N,i if i<a+c else i-c) for i in range(m)]
    Pmid=[[dict(p) for p in row] for row in P]
    for i in range(c):
        P[a+c+i][n+c+i]={(0,0):F(-1)}
        Pmid[a+c+i][n+c+i]={(0,0):F(-1,2)}
    X=mm(W,Pmid,N)
    for i in range(c):
        add_scaled(X[i][n+i],{(0,0):F(1)})
    R=P[:a]+X+P[a:]
    expected=zeros(N)
    for ij,p in M.items():
        expected[ij]=dict(p)
    for i in range(c):
        expected[n+i,n+c+i]={(0,0):F(1)}
    require(pullback(Mnew,R)==expected,"hyperbolic congruence failure")

    C=[unit(b+c,i if i<c else i+c) for i in range(b)]
    LC=mm(L,C,b+c)
    S=graph(eye(a),LC,b+c)
    for i in range(c):
        row=[]
        for p,q in zip(S[a+i],S[a+c+i]):
            r={}
            add_scaled(r,p,F(1,2)); add_scaled(r,q,F(1,2))
            row.append(r)
        S[a+c+i]=row
    X=mm(W,S,m)
    A=eye(a)+[r[:a] for r in X]
    Lnew=LC+[r[a:] for r in X]
    Pold=[z+l for z,l in zip(eye(a),LC)]+[r+e for r,e in zip(rect(b,a),C)]
    require(pullback(M,Pold)==pullback(Mnew,graph(A,Lnew,b+c)),
            "state graph equality failure")

    # The polynomial chain input cap is stricter than the internal
    # arithmetic cap; never publish a step that its parser rejects.
    for M0 in (A,Lnew,C):
        require(all(p<=2 and q<=2 and len(v)<=96
                    for _,_,p,q,v in terms(M0)),
                "constructed map outside chain input cap")
    step=dict(a=a+c,b=b+c,form_terms=matrix_terms(N,Mnew),L_terms=terms(Lnew),
              state_map_terms=terms(A),free_from_initial_terms=[],
              free_from_new_terms=terms(C))
    return dict(status="CONSTRUCTED",diagonal_restriction_verified=True,
                exact_hyperbolic_congruence_verified=True,
                state_graph_equality_verified=True,inertia_increment=[c,c,0],
                congruence_terms=terms(R),step=step,
                initial_slaved=a0,
                actual_PDE_IsState_verified=False,upstream_mapping_verified=False,
                full_certificate_verified=False,dispatch_authorized=False)


if __name__=="__main__":
    import json
    import sys
    print(json.dumps(verify(load(sys.argv[1])),sort_keys=True))
