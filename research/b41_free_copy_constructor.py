"""Construct exact StateFreeCopyStep witnesses and hyperbolic congruence."""
from fractions import Fraction as F
from bernstein_cell_bound import load, require
from b41_parametric_signed_tree import pairs, zeros, parse_matrix, matrix_terms
from b41_parametric_state_chain import keys, state, identity, mm, graph, pullback

SCHEMA="navier_stokes.free_copy_constructor.v1"


def strings(M):
    return [[str(x) for x in row] for row in M]


def unit(k,i):
    return [F(j==i) for j in range(k)]


def verify(data):
    keys(data,"schema old copied initial_slaved duplicate_form_terms")
    require(data["schema"]==SCHEMA,"invalid free-copy schema")
    raw=data["old"]
    keys(raw,"a b form_terms L")
    a,b,M,L=state(raw)
    c,a0=data["copied"],data["initial_slaved"]
    require(type(c) is int and 1<=c<=b and a+b+2*c<=4,
            "invalid copy count or ambient cap")
    require(type(a0) is int and 1<=a0 and a0+b+c<=4,
            "invalid initial transport dimension")
    n,m,N=a+b,a+b+c,a+b+2*c
    Mt=parse_matrix(m,data["duplicate_form_terms"])

    # D maps (z,f,u) to (z,f,f,u). No trusted diagonal identity.
    D=[unit(n,i if i<a+c else i-c) for i in range(m)]
    require(pullback(Mt,D)==M,"duplicated diagonal restriction disagrees")

    # Row W = second-copy coordinate rows of Mt. Only these rows need
    # be constant for the exact state witness to have constant maps.
    W=[]
    for i in range(a+c,a+2*c):
        row=[]
        for j in range(m):
            p=Mt[min(i,j),max(i,j)]
            require(all(k==(0,0) for k in p),"nonconstant copy row")
            row.append(p.get((0,0),F(0)))
        W.append(row)

    # Construct augmented (z,chi,f,f',u) quadratic form directly.
    Mnew=zeros(N)
    def aug(i):
        return i if i<a else i+c
    for (i,j),p in Mt.items():
        Mnew[aug(i),aug(j)]=dict(p)
    for i in range(c):
        Mnew[a+i,a+c+i]={(0,0):F(1)}
        Mnew[a+i,a+2*c+i]={(0,0):F(-1)}

    # For a canonical vector (z,f,u,h,d), let f'=f-d, chi=h+W p_mid.
    # This is an invertible triangular coordinate transform, giving
    # old form plus 2 h^T d, with no numerical spectral calculation.
    P=[unit(N,i if i<a+c else i-c) for i in range(m)]
    Pmid=[r[:] for r in P]
    for i in range(c):
        P[a+c+i][n+c+i]-=1
        Pmid[a+c+i][n+c+i]-=F(1,2)
    X=mm(W,Pmid,N)
    for i in range(c):
        X[i][n+i]+=1
    R=P[:a]+X+P[a:]
    expected=zeros(N)
    for ij,p in M.items():
        expected[ij]=dict(p)
    for i in range(c):
        expected[n+i,n+c+i]={(0,0):F(1)}
    require(pullback(Mnew,R)==expected,"hyperbolic congruence failure")

    # Choose old free variables (f,u) from the new free (f,f',u).
    C=[unit(b+c,i if i<c else i+c) for i in range(b)]
    LC=mm(L,C,b+c)
    S=[z+l for z,l in zip(identity(a),LC)]
    S += [[F(0)]*a+r for r in identity(b+c)]
    for i in range(c):
        S[a+c+i]=[(x+y)/2 for x,y in zip(S[a+i],S[a+c+i])]
    X=mm(W,S,m)
    A=identity(a)+[r[:a] for r in X]
    Lnew=LC+[r[a:] for r in X]
    Pold=[z+l for z,l in zip(identity(a),LC)]
    Pold += [[F(0)]*a+r for r in C]
    require(pullback(M,Pold)==pullback(Mnew,graph(A,Lnew,b+c)),
            "state graph equality failure")
    step=dict(a=a+c,b=b+c,form_terms=matrix_terms(N,Mnew),L=strings(Lnew),
              state_map=strings(A),free_from_initial=[["0"]*a0 for _ in range(b)],
              free_from_new=strings(C))
    return dict(status="CONSTRUCTED",diagonal_restriction_verified=True,
                exact_hyperbolic_congruence_verified=True,
                state_graph_equality_verified=True,inertia_increment=[c,c,0],
                congruence=strings(R),step=step,
                actual_PDE_IsState_verified=False,upstream_mapping_verified=False,
                full_certificate_verified=False,dispatch_authorized=False)


if __name__=="__main__":
    import json
    import sys
    print(json.dumps(verify(load(sys.argv[1])),sort_keys=True))
