"""Basis-free terminal metric for weighted rational negative columns."""
from fractions import Fraction as F
from b41_weighted_adaptive_cover import adaptive_terminal_fallback
from b41_descartes_index import rat
from b41_basis_free_terminal_metric import inverse_spd
from b41_weighted_gram_inertia import weighted_shift_intervals, certify_weighted


def weighted_terminal_certificate(diagonal,box,weights,tau,L,gauge=()):
    """Conditional on H >= D-ZWZ^T, exact gauge independence, and IsState."""
    # Validate even discarded coordinates/columns.
    weighted_shift_intervals(diagonal,box,weights,tau)
    d=[rat(x) for x in diagonal]
    tau=rat(tau)
    n,a=len(d),len(L)
    b=n-a
    if not 1<=a<=n or any(len(row)!=b for row in L):
        raise ValueError("invalid state graph shape")
    L=[[rat(x) for x in row] for row in L]
    if any(type(i) is not int or not 0<=i<a for i in gauge) or len(set(gauge))!=len(gauge):
        raise ValueError("invalid gauge indices")
    A=[i for i in range(a) if i not in gauge]
    R=A+list(range(a,n))
    common={"normalized_b41_bound_assumed":True,
            "state_and_gauge_independence_assumed":True,
            "upstream_mapping_verified":False,"retained_slaved_indices":A}
    if not A:
        return dict(common,pass_certificate=True,bad_index_upper=None,
                    quotient_metric=[],Q_lower_metric=[],
                    strict_if_nonzero_retained_state=True)
    r=certify_weighted([d[i] for i in R],[box[i] for i in R],weights,b,tau)
    if not r["pass"]:
        adaptive=adaptive_terminal_fallback([d[i] for i in R],
                     [box[i] for i in R],weights,b,tau)
        if adaptive is not None:
            r={"pass":True,"bad_index_upper":b}
            common["adaptive_index_cover"]=adaptive
    common["bad_index_upper"]=r["bad_index_upper"]
    if not r["pass"]:
        return dict(common,pass_certificate=False,quotient_metric=None,
                    Q_lower_metric=None,strict_if_nonzero_retained_state=False)
    G=[[(1/d[i] if i==j else F(0))+
        sum((L[i][k]*L[j][k]/d[a+k] for k in range(b)),F(0))
        for j in A] for i in A]
    M=inverse_spd(G)
    return dict(common,pass_certificate=True,quotient_metric=M,
                Q_lower_metric=[[(1-tau)*x for x in row] for row in M],
                strict_if_nonzero_retained_state=True)


def sparse_weighted_terminal_certificate(diagonal,columns,tau,L,gauge=(),omit_rows=()):
    """Sparse index path; small dense state metric remains bounded at 16 rows."""
    from b41_sparse_weighted_inertia import parse,certify_sparse_weighted
    d,active,tau,omit=parse(diagonal,columns,tau,omit_rows)
    n,a=len(d),len(L)
    b=n-a
    if not 1<=a<=n<=16 or any(len(row)!=b for row in L):
        raise ValueError("invalid or oversized state graph")
    L=[[rat(x) for x in row] for row in L]
    if any(type(i) is not int or not 0<=i<a for i in gauge) or len(set(gauge))!=len(gauge):
        raise ValueError("invalid gauge indices")
    A=[i for i in range(a) if i not in gauge]
    R=A+list(range(a,n))
    common={"normalized_b41_bound_assumed":True,
            "state_and_gauge_independence_assumed":True,
            "upstream_mapping_verified":False,"retained_slaved_indices":A}
    if not A:
        return dict(common,pass_certificate=True,bad_index_upper=None,
                    quotient_metric=[],Q_lower_metric=[],
                    strict_if_nonzero_retained_state=True)
    index={i:k for k,i in enumerate(R)}
    reduced=[{"weight":(u,u),
              "entries":[(index[i],v[0],v[1]) for i,v in z.items() if i in index]}
             for _,u,z in active]
    r=certify_sparse_weighted([d[i] for i in R],reduced,b,tau,
                              omit_rows=[index[i] for i in omit if i in index])
    common["bad_index_upper"]=r["bad_index_upper"]
    if not r["pass"]:
        return dict(common,pass_certificate=False,quotient_metric=None,
                    Q_lower_metric=None,strict_if_nonzero_retained_state=False)
    G=[[(1/d[i] if i==j else F(0))+
        sum((L[i][k]*L[j][k]/d[a+k] for k in range(b)),F(0))
        for j in A] for i in A]
    M=inverse_spd(G)
    return dict(common,pass_certificate=True,quotient_metric=M,
                Q_lower_metric=[[(1-tau)*x for x in row] for row in M],
                strict_if_nonzero_retained_state=True)
