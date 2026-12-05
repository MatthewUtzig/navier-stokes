"""Construct exact polynomial StateNullFormStep saddle-form witnesses."""
from fractions import Fraction as F
from bernstein_cell_bound import load, require
from bernstein_characteristic_bound import add_scaled
from b41_parametric_signed_tree import zeros, add, parse_matrix, matrix_terms, pairs
from b41_polynomial_state_maps import (
    keys, state, parse_map, eye, rect, mm, plus, pullback, terms
)

SCHEMA="navier_stokes.polynomial_null_multiplier.v1"


def scaled(p,c):
    return {k:c*v for k,v in p.items() if c*v}


def verify(data):
    keys(data,"schema old initial_slaved constraint_count negative_form_terms constraint_terms right_inverse_terms kernel_terms kernel_left_terms")
    require(data["schema"]==SCHEMA,"invalid null-multiplier schema")
    raw=data["old"]
    keys(raw,"a b form_terms L_terms")
    a,b,M,L=state(raw)
    r,a0=data["constraint_count"],data["initial_slaved"]
    require(type(r) is int and 1<=r<=a and a+b+r<=4,
            "invalid constraint count or augmented cap")
    require(type(a0) is int and 1<=a0 and a0+b+r<=4,
            "invalid initial transport dimension")
    k=a-r; n=a+b; N=n+r; h=k+b
    C=parse_map(r,a,data["constraint_terms"])
    J=parse_map(a,r,data["right_inverse_terms"])
    K=parse_map(a,k,data["kernel_terms"])
    W=parse_map(k,a,data["kernel_left_terms"])
    require(mm(C,J,r)==eye(r),"constraint right inverse failure")
    require(mm(C,K,k)==rect(r,k),"kernel identity failure")
    require(mm(W,K,k)==eye(k) and mm(W,J,r)==rect(k,r),
            "kernel coordinate inverse failure")
    require(plus(mm(K,W,a),mm(J,C,a))==eye(a),"coordinate completeness failure")

    H=zeros(n); add(H,M); add(H,parse_matrix(a,data["negative_form_terms"]))
    Mnew=zeros(N); add(Mnew,H)
    for i in range(r):
        for j in range(a):
            Mnew[j,n+i]=dict(C[i][j])

    # First use z=K y+J t, retaining u. Then shift the multiplier.
    S=[x+z+y for x,z,y in zip(K,rect(a,b),J)]
    S += [x+y+z for x,y,z in zip(rect(b,k),eye(b),rect(b,r))]
    B=pullback(H,S)
    P=[row+extra for row,extra in zip(S,rect(n,r))]
    for i in range(r):
        row=[]
        for j in range(n):
            q=B[min(h+i,j),max(h+i,j)]
            row.append(scaled(q,F(-1) if j<h else F(-1,2)))
        P.append(row+eye(r)[i])
    expected=zeros(N)
    for ij in pairs(h):
        expected[ij]=dict(B[ij])
    for i in range(r):
        expected[h+i,n+i]={(0,0):F(1)}
    require(pullback(Mnew,P)==expected,"saddle congruence failure")

    step=dict(a=a,b=b+r,form_terms=matrix_terms(N,Mnew),
              L_terms=terms([row+extra for row,extra in zip(L,rect(a,r))]),
              state_map_terms=terms(eye(a)),free_from_initial_terms=[],
              free_from_new_terms=terms([row+extra for row,extra in zip(eye(b),rect(b,r))]))
    for _,_,p,q,v in step["form_terms"]:
        require(p<=2 and q<=2 and len(v)<=96,"constructed form outside input cap")
    restriction={(i,j):B[i,j] for i,j in pairs(h)}
    return dict(status="CONSTRUCTED",constraint_coordinates_verified=True,
                exact_saddle_congruence_verified=True,
                restriction_dimension=h,restriction_terms=matrix_terms(h,restriction),
                inertia_increment_vs_restriction=[r,r,0],congruence_terms=terms(P),
                step=step,initial_slaved=a0,
                reachable_constraint_verified=False,reachable_negative_form_verified=False,
                actual_PDE_IsState_verified=False,upstream_mapping_verified=False,
                full_certificate_verified=False,dispatch_authorized=False)


if __name__=="__main__":
    import json
    import sys
    print(json.dumps(verify(load(sys.argv[1])),sort_keys=True))
