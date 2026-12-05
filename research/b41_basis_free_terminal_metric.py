"""Conditional B.41 basis-free terminal metric, exact rational reference."""
from fractions import Fraction as F
from b41_weighted_adaptive_cover import adaptive_terminal_fallback
from b41_descartes_index import rat, gram_shift_intervals
from b41_interval_schur_inertia import certify


def inverse_spd(A):
    # Every leading principal minor is positive for an SPD matrix.
    n=len(A)
    aug=[list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        p=aug[i][i]
        if p<=0:
            raise ValueError("nonpositive elimination pivot")
        aug[i]=[v/p for v in aug[i]]
        for j in range(n):
            if j!=i:
                c=aug[j][i]
                aug[j]=[x-c*y for x,y in zip(aug[j],aug[i])]
    return [row[n:] for row in aug]


def terminal_certificate(diagonal, box, tau, L, gauge=()):
    """Conditional terminal bound after exact gauge quotient.

    H >= D - YY^T, outward Y box, IsState and gauge independence
    are assumptions, not established by this routine. Index and
    strict D-metric margin are checked on the retained coordinates.
    """
    # Validate even entries discarded by the gauge reduction.
    gram_shift_intervals(diagonal,box,tau)
    d=[rat(v) for v in diagonal]
    tau=rat(tau)
    n=len(d)
    a=len(L)
    b=n-a
    if not 1<=a<=n or any(len(row)!=b for row in L):
        raise ValueError("invalid state graph shape")
    L=[[rat(v) for v in row] for row in L]
    if any(type(i) is not int or not 0<=i<a for i in gauge) or len(set(gauge))!=len(gauge):
        raise ValueError("invalid gauge indices")
    A=[i for i in range(a) if i not in gauge]
    R=A+list(range(a,n))
    common={"normalized_b41_bound_assumed":True,
            "state_and_gauge_independence_assumed":True,
            "upstream_mapping_verified":False,
            "retained_slaved_indices":A}
    if not A:
        return dict(common,pass_certificate=True,
                    bad_index_upper=None,quotient_metric=[],
                    Q_lower_metric=[],strict_if_nonzero_retained_state=True)
    receipt=certify([d[i] for i in R],[box[i] for i in R],b,tau)
    if not receipt["pass"]:
        adaptive=adaptive_terminal_fallback([d[i] for i in R],
                     [box[i] for i in R],[(1,1)]*len(box[0]),b,tau)
        if adaptive is not None:
            receipt={"pass":True,"bad_index_upper":b}
            common["adaptive_index_cover"]=adaptive
    common["bad_index_upper"]=receipt["bad_index_upper"]
    if not receipt["pass"]:
        return dict(common,pass_certificate=False,quotient_metric=None,
                    Q_lower_metric=None,strict_if_nonzero_retained_state=False)
    # G = J D_R^-1 J^T, J = [I,-L_A].
    G=[[(1/d[i] if i==j else F(0)) +
        sum((L[i][k]*L[j][k]/d[a+k] for k in range(b)),F(0))
        for j in A] for i in A]
    M=inverse_spd(G)
    return dict(common,pass_certificate=True,quotient_metric=M,
                Q_lower_metric=[[(1-tau)*x for x in row] for row in M],
                strict_if_nonzero_retained_state=True)
