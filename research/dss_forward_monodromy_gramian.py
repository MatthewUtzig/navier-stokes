"""Exact rational 3x3 forward-monodromy/Gramian certificate.

Checks supplied enclosures only. Does not integrate an ODE or certify a PDE.
"""
from fractions import Fraction as F
from itertools import product
import re

SCHEMA = "navier_stokes.forward_monodromy_gramian.v1"
_KEYS = {"schema", "monodromy", "forward_gramian", "metric", "q", "r", "m", "c"}
N = 3
ZERO = (F(0), F(0))


def _require(ok, reason):
    if not ok:
        raise ValueError(reason)


def _rat(x):
    if type(x) is int:
        _require(x.bit_length() <= 512, "integer_too_large")
        return F(x)
    _require(type(x) is str and 1 <= len(x) <= 128
             and re.fullmatch(r"-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?", x),
             "invalid_exact_rational")
    return F(x)


def _iv(x):
    _require(type(x) is list and len(x) == 2, "invalid_interval")
    lo, hi = map(_rat, x)
    _require(lo <= hi, "reversed_interval")
    return lo, hi


def _matrix(x, parser):
    _require(type(x) is list and len(x) == N
             and all(type(row) is list and len(row) == N for row in x),
             "invalid_matrix_shape")
    return tuple(tuple(parser(v) for v in row) for row in x)


def _symmetric(a):
    return all(a[i][j] == a[j][i] for i in range(N) for j in range(N))


def _det(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def _psd(a):
    # For real symmetric 3x3 matrices, all principal minors >= 0 iff PSD.
    return (_symmetric(a) and all(a[i][i] >= 0 for i in range(N))
            and all(a[i][i]*a[j][j]-a[i][j]**2 >= 0
                    for i in range(N) for j in range(i+1,N))
            and _det(a) >= 0)


def _pd(a):
    return (_symmetric(a) and a[0][0] > 0
            and a[0][0]*a[1][1]-a[0][1]**2 > 0 and _det(a) > 0)


def _iadd(x, y):
    return x[0]+y[0], x[1]+y[1]


def _iscale(c, x):
    p, q = c*x[0], c*x[1]
    return min(p,q), max(p,q)


def _imul(x, y):
    z = [a*b for a,b in product(x,y)]
    return min(z), max(z)


def _isquare(x):
    lo, hi = x
    return (F(0) if lo <= 0 <= hi else min(lo*lo, hi*hi),
            max(lo*lo, hi*hi))


def _gram_box(M, P):
    """Symmetric interval enclosure of M P M^T, exact rational endpoints."""
    G = [[ZERO]*N for _ in range(N)]
    for i in range(N):
        for j in range(i,N):
            v = ZERO
            if i == j:
                for a in range(N):
                    v = _iadd(v, _iscale(P[a][a], _isquare(M[i][a])))
                    for b in range(a+1,N):
                        v = _iadd(v, _iscale(2*P[a][b], _imul(M[i][a],M[i][b])))
            else:
                for a in range(N):
                    for b in range(N):
                        v = _iadd(v, _iscale(P[a][b], _imul(M[i][a],M[j][b])))
            G[i][j] = G[j][i] = v
    return tuple(tuple(row) for row in G)


def _affine_box(box, factor, P, metric_factor):
    return tuple(tuple(_iadd(_iscale(factor,box[i][j]),
                            (metric_factor*P[i][j],)*2)
                       for j in range(N)) for i in range(N))


def robust_psd(box):
    """Exact iff for an independent real symmetric 3x3 interval box."""
    _require(_symmetric(box), "nonsymmetric_interval_box")
    for tail in product((-1,1), repeat=N-1):
        s = (1,)+tail
        corner = tuple(tuple(box[i][j][0 if s[i]*s[j] == 1 else 1]
                             for j in range(N)) for i in range(N))
        if not _psd(corner):
            return False
    return True


def verify(data):
    """Return CERTIFIED only for all four supplied interval inequalities."""
    result = {"status": "REJECTED", "source_enclosures_verified": False,
              "full_pde_certificate_verified": False, "dispatch_authorized": False}
    try:
        _require(type(data) is dict and set(data) == _KEYS
                 and data["schema"] == SCHEMA, "invalid_schema")
        M = _matrix(data["monodromy"], _iv)
        Q = _matrix(data["forward_gramian"], _iv)
        P = _matrix(data["metric"], _rat)
        q,r,m,c = (_rat(data[k]) for k in ("q","r","m","c"))
        _require(_pd(P), "metric_not_positive_definite")
        _require(_symmetric(Q), "nonsymmetric_forward_gramian")
        _require(0 < q < 1 and r > 1 and r*q >= 1 and 0 < m <= c,
                 "invalid_metric_scalars")
        G = _gram_box(M,P)
        checks = {
            "expansion": robust_psd(_affine_box(G,q,P,-1)),
            "forward_upper": robust_psd(_affine_box(G,-1,P,r)),
            "gramian_lower": robust_psd(_affine_box(Q,1,P,-m)),
            "gramian_upper": robust_psd(_affine_box(Q,-1,P,c)),
        }
        result["checks"] = checks
        if not all(checks.values()):
            result["status"] = "INCONCLUSIVE"
            result["reason"] = "interval_box_not_certified"
            return result
        lo,hi = m/(r-1), c*q/(1-q)
        _require(0 < lo <= hi, "inconsistent_covariance_scales")
        result.update(status="CERTIFIED", covariance_lower_scale=str(lo),
                      covariance_upper_scale=str(hi), width_lower_scale=str(1/hi),
                      width_upper_scale=str(1/lo), tail_factor=str(hi),
                      tail_ratio=str(q))
        return result
    except (ValueError, ZeroDivisionError) as exc:
        result["reason"] = str(exc)
        return result
