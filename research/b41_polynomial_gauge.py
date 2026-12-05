"""Exact polynomial gauge normalization, reduction and state-map witness."""
from fractions import Fraction as F
from bernstein_cell_bound import load, require
from bernstein_characteristic_bound import add_scaled
from b41_parametric_signed_tree import zeros, matrix_terms, pairs
from b41_polynomial_state_maps import (
    keys, state, parse_map, eye, rect, mm, graph, pullback, terms
)

SCHEMA="navier_stokes.polynomial_gauge.v1"


def neg(p):
    return {k:-v for k,v in p.items()}


def verify(data):
    keys(data,"schema old initial_slaved gauge null_vector_count null_terms right_inverse_terms")
    require(data["schema"]==SCHEMA,"invalid polynomial gauge schema")
    raw=data["old"]
    keys(raw,"a b form_terms L_terms")
    a,b,M,L=state(raw)
    n=a+b; a0=data["initial_slaved"]
    require(type(a0) is int and 1<=a0 and a0+b<=4,
            "invalid initial transport dimension")
    gauge=data["gauge"]
    require(type(gauge) is list and 1<=len(gauge)<a and
            all(type(j) is int and 0<=j<a for j in gauge) and
            gauge==sorted(set(gauge)),"invalid gauge coordinates")
    c=len(gauge); k=data["null_vector_count"]
    require(type(k) is int and c<=k<=4,"invalid null vector count")
    N=parse_map(a,k,data["null_terms"])
    Ki=parse_map(k,c,data["right_inverse_terms"])
    # Null vectors are embedded in the slaved coordinates only.
    full=[[M[min(i,j),max(i,j)] for j in range(n)] for i in range(n)]
    require(mm(full,N+rect(b,k),k)==rect(n,k),"supplied vectors not null")
    require(mm([N[j] for j in gauge],Ki,c)==eye(c),
            "gauge restriction has no supplied right inverse")
    G=mm(N,Ki,c)
    require([G[j] for j in gauge]==eye(c),"normalization identity failure")
    require(mm(full,G+rect(b,c),c)==rect(n,c),"normalized vectors not null")

    keep=[j for j in range(a) if j not in gauge]
    a1=len(keep); n1=a1+b
    indices=keep+list(range(a,n))
    Mnew={(i,j):dict(M[indices[i],indices[j]]) for i,j in pairs(n1)}
    # z' = z_keep - G_keep z_gauge, u unchanged.
    A=rect(a1,a)
    for i,j in enumerate(keep):
        A[i][j]={(0,0):F(1)}
        for t,g in enumerate(gauge):
            A[i][g]=neg(G[j][t])
    Lnew=mm(A,L,b)
    for mat in (A,Lnew):
        require(all(p<=2 and q<=2 and len(v)<=96
                    for _,_,p,q,v in terms(mat)),
                "constructed map outside chain input cap")
    # Congruence from (retained z, u, gauge w) to original (z,u).
    P=rect(n,n)
    for i,j in enumerate(indices):
        P[j][i]={(0,0):F(1)}
    for j in range(a):
        for t in range(c):
            P[j][n1+t]=dict(G[j][t])
    expected=zeros(n)
    for ij,p in Mnew.items():
        expected[ij]=dict(p)
    require(pullback(M,P)==expected,"gauge congruence failure")
    require(pullback(M,graph(eye(a),L,b))==
            pullback(Mnew,graph(A,Lnew,b)),"state graph equality failure")
    step=dict(a=a1,b=b,form_terms=matrix_terms(n1,Mnew),
              L_terms=terms(Lnew),state_map_terms=terms(A),
              free_from_initial_terms=[],free_from_new_terms=terms(eye(b)))
    return dict(status="CONSTRUCTED",right_inverse_verified=True,
                null_vectors_verified=True,normalized_gauge_verified=True,
                exact_gauge_congruence_verified=True,
                state_graph_equality_verified=True,
                inertia_change=[0,0,-c],normalized_null_terms=terms(G),
                congruence_terms=terms(P),step=step,initial_slaved=a0,
                actual_PDE_IsState_verified=False,upstream_mapping_verified=False,
                full_certificate_verified=False,dispatch_authorized=False)


if __name__=="__main__":
    import json
    import sys
    print(json.dumps(verify(load(sys.argv[1])),sort_keys=True))
