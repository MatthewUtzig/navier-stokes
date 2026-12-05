"""Sufficient rational checks for complex input/front error comparisons.

Local realified comparison, with explicit nonnegative complex-index errors.
Still reference-only: actual PDE leaf correspondence is not verified.
"""
from fractions import Fraction as F
from b41_descartes_index import ZERO, add, neg, rat
from check_real_signed_tree import require
from check_real_interval_signed_tree import (
    array, interval, matrix, vector, abs_upper, robust_psd,
)
from complex_node_weighted_realification import certify_complex_node


def allocation_matrix(coords,m,raw=None):
    """P>=0, P|y|<=|Ey| coordinatewise, by a rational row norm test."""
    n=len(coords)
    P=[]
    if raw is not None:
        array(raw,n,n)
    for i,(a,b,_) in enumerate(coords):
        owned={k for k in (a,b) if k is not None}
        if raw is None:
            p=[(F(1) if len(owned)==1 else F(7,10)) if k in owned else F(0)
               for k in range(m)]
        else:
            p=[rat(x) for x in array(raw[i],m,m)]
        require(all(x>=0 and (x==0 or k in owned) for k,x in enumerate(p)),
                "invalid error allocation support")
        # Two distinct real/imag coordinates form an exact Euclidean norm;
        # aliased nonpivot indices contribute sqrt(2)|y_k|.
        cap=2 if a is not None and a==b else 1
        require(sum(x*x for x in p)<=cap,"error allocation row norm exceeded")
        P.append(p)
    return P


def pullback_error(coords,P,C,t_lower,m):
    """Nonnegative real B with |y|^T B|y| <= t |Ey|^T C |Ey|.

    Exact diagonal ownership identity retains the full diagonal budget;
    use P only for off-diagonal complex-index errors.
    """
    n=len(coords)
    B=[[F(0)]*m for _ in range(m)]
    for i,(a,b,_) in enumerate(coords):
        for k in (a,b):
            if k is not None:
                B[k][k]+=t_lower*C[i][i][0]
    for i in range(n):
        for j in range(n):
            if i==j:
                continue
            e=t_lower*C[i][j][0]
            for k in range(m):
                for l in range(m):
                    B[k][l]+=e*P[i][k]*P[j][l]
    return B


def comparison_bound(A,B):
    """Sufficient test y^T A y <= |y|^T B |y| for an interval A."""
    m=len(A)
    # Diagonal part alone may cover an indefinite or correlated defect.
    D=[[add((B[i][i],B[i][i]) if i==j else ZERO,neg(A[i][j]))
        for j in range(m)] for i in range(m)]
    if robust_psd(D)[0]:
        return "diagonal-psd"
    if all((A[i][j][1] if i==j else abs_upper(A[i][j]))<=B[i][j]
           for i in range(m) for j in range(m)):
        return "entrywise"
    return None


def difference(A,B):
    return [[add(a,neg(b)) for a,b in zip(x,y)] for x,y in zip(A,B)]


def certify_complex_enclosure(data,actual_input,actual_front,input_error,front_error,
                              allocation=None):
    """Check normalized PassesComplexNodeEnclosure comparison hypotheses.

    Input and front are real symmetric outward boxes in the same real
    coordinates as the local node. E,F error boxes are nonnegative
    symmetric matrices in the complex coordinates.
    """
    r=certify_complex_node(data)
    n,m=len(data["coords"]),r["n_real"]
    I,H=matrix(actual_input,m),matrix(actual_front,m)
    C,D=matrix(input_error,n),matrix(front_error,n)
    require(all(x[0]>=0 for M in (C,D) for row in M for x in row),
            "negative comparison error")
    w,rad=vector(data["weight"],n),vector(data["radius"],n)
    costs=[]
    for i in range(n):
        extra=sum((C[i][j][1]+D[i][j][1])*
                  (F(1) if i==j else w[i][1]/w[j][0]) for j in range(n))
        v=r["row_cost_upper"][i]+extra
        require(v<=rad[i][0],f"complex row {i} combined radius exceeded")
        costs.append(v)
    P=allocation_matrix(data["coords"],m,allocation)
    t_lower=interval(data["factor"])[0]
    B=pullback_error(data["coords"],P,C,t_lower,m)
    G=pullback_error(data["coords"],P,D,t_lower,m)
    inp=comparison_bound(difference(r["real_input"],I),B)
    front=comparison_bound(difference(H,r["real_front"]),G)
    require(inp is not None,"complex input error comparison not certified")
    require(front is not None,"complex front error comparison not certified")
    return dict(r,status="reference-enclosed-local-only-verified",
                actual_node_enclosures_verified=True,
                input_comparison=inp,front_comparison=front,
                input_error_lower=B,front_error_lower=G,
                row_cost_upper=costs)
