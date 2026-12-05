"""Bounded rational state transport and terminal-tree binding.

Assumes the initial PDE IsState unless a separate finite-dimensional
quadratic test is requested. No claim of upstream state correspondence.
"""
from fractions import Fraction as F
from b41_descartes_index import ZERO, add, neg, scale, rat
from b41_sparse_weighted_inertia import bounded
from check_real_signed_tree import require
from check_real_interval_signed_tree import array, keys, matrix, robust_psd
from check_mixed_interval_signed_tree import verify_mixed_tree, difference

MAX_STATE_ROWS,MAX_STEPS=16,32


def dimensions(raw):
    a,b=raw["slaved"],raw["free"]
    require(type(a) is int and type(b) is int and a>=1 and b>=0 and a+b<=MAX_STATE_ROWS,
            "invalid state dimensions")
    return a,b


def rect(raw,n,m):
    return [[rat(x) for x in array(row,m,m)] for row in array(raw,n,n)]


def identity(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]


def point_sum(values):
    q=F(0)
    for x in values:
        q=bounded(q+x)
    return q


def isum(values):
    a,b=ZERO
    for x,y in values:
        a,b=bounded(a+x),bounded(b+y)
    return a,b


def mm(A,B,k):
    return [[point_sum(x*B[i][j] for i,x in enumerate(row) if x and B[i][j])
             for j in range(k)] for row in A]


def plus(A,B):
    return [[bounded(x+y) for x,y in zip(a,b)] for a,b in zip(A,B)]


def pullback(M,P):
    """Interval enclosure of P^T M P with point rational P."""
    n,k=len(P),len(P[0])
    # Matrix-vector products with zero coefficients skipped.
    MP=[[isum(scale(M[i][j],P[j][l]) for j in range(n) if P[j][l])
         for l in range(k)] for i in range(n)]
    R=[[ZERO]*k for _ in range(k)]
    for i in range(k):
        for j in range(i,k):
            R[i][j]=R[j][i]=isum(scale(MP[r][j],P[r][i]) for r in range(n) if P[r][i])
    return R


def point_pullback(M,P):
    return [[v[0] for v in row] for row in
            pullback([[(x,x) for x in row] for row in M],P)]


def verify_chain(data):
    keys(data,"initial steps")
    raw=data["initial"]
    keys(raw,"slaved free form L")
    a,b=dimensions(raw)
    a0=a
    M=matrix(raw["form"],a+b)
    L=rect(raw["L"],a,b)
    Z=identity(a0)
    receipts=[]
    for j,s in enumerate(array(data["steps"],0,MAX_STEPS)):
        keys(s,"slaved free form L state_map free_from_initial free_from_new")
        a1,b1=dimensions(s)
        require(a0+b1<=MAX_STATE_ROWS,"transport coordinate budget exceeded")
        M1=matrix(s["form"],a1+b1)
        L1=rect(s["L"],a1,b1)
        A=rect(s["state_map"],a1,a)
        B=rect(s["free_from_initial"],b,a0)
        C=rect(s["free_from_new"],b,b1)
        Z1=mm(A,Z,a0)
        old_left=plus(Z,mm(L,B,a0))
        old_right=mm(L,C,b1)
        P0=[x+y for x,y in zip(old_left,old_right)]+[x+y for x,y in zip(B,C)]
        P1=[x+y for x,y in zip(Z1,L1)]+[[F(0)]*a0+row for row in identity(b1)]
        D=difference(pullback(M,P0),pullback(M1,P1))
        ok,radius=robust_psd(D)
        require(ok,f"state step {j} PSD comparison not certified")
        receipts.append({"step":j,"old_slaved":a,"old_free":b,
                         "new_slaved":a1,"new_free":b1,
                         "comparison_psd":True,"radius_budget":radius})
        a,b,M,L,Z=a1,b1,M1,L1,Z1
    return {"status":"reference-state-transport-verified",
            "initial_slaved":a0,"final_slaved":a,"final_free":b,
            "final_form":M,"final_L":L,"state_map":Z,
            "step_receipts":receipts,"initial_IsState_assumed":True,
            "actual_PDE_IsState_verified":False,"upstream_mapping_verified":False,
            "dispatch_authorized":False}


def verify_quadratic_initial(initial,Q):
    """Check a finite-dimensional model Q(xi)=xi^T Q xi, not a PDE state."""
    keys(initial,"slaved free form L")
    a,b=dimensions(initial)
    M=matrix(initial["form"],a+b)
    L=rect(initial["L"],a,b)
    Q=matrix(Q,a)
    P=[x+y for x,y in zip(identity(a),L)]+[[F(0)]*a+row for row in identity(b)]
    E=[[Q[i][j] if i<a and j<a else ZERO for j in range(a+b)] for i in range(a+b)]
    require(robust_psd(difference(E,pullback(M,P)))[0],
            "finite-dimensional initial state inequality not certified")
    return {"finite_dimensional_initial_IsState_verified":True,
            "actual_PDE_IsState_verified":False}


def verify_chain_to_tree(data,tree,tau,gauge=(),omit_rows=(),model_Q=None):
    s=verify_chain(data)
    require(tree.get("n")==s["final_slaved"]+s["final_free"] and
            tree.get("bad_dimension")==s["final_free"],
            "terminal tree and transported state dimensions disagree")
    r=verify_mixed_tree(tree,tau,s["final_L"],gauge,omit_rows)
    require(robust_psd(difference(s["final_form"],r["total_form"]))[0],
            "terminal state-to-tree form comparison not certified")
    M=r["Q_lower_metric"]
    retained=r["retained_slaved_indices"]
    Z=[s["state_map"][i] for i in retained]
    if M is None:
        lower=None
    elif not retained:
        lower=[[F(0)]*s["initial_slaved"] for _ in range(s["initial_slaved"])]
    else:
        lower=point_pullback(M,Z)
    initial=False
    if model_Q is not None:
        verify_quadratic_initial(data["initial"],model_Q)
        initial=True
    return {"status":r["status"],"transport_receipt":s,"tree_receipt":r,
            "state_to_tree_comparison_verified":True,
            "finite_dimensional_initial_IsState_verified":initial,
            "initial_IsState_assumed":not initial,
            "actual_PDE_IsState_verified":False,"upstream_mapping_verified":False,
            "dispatch_authorized":False,"initial_Q_lower_metric":lower,
            "strict_if_nonzero_retained_final_state":r["strict_if_nonzero_retained_state"]}
