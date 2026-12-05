"""Exact multiband spectral moment certificates for physical BKM receipts.

The input band fractions and mean enclosure must be independently verified
on one actual trajectory. The optimizer is sharp for abstract probability
measures, not an existence proof for PDE solutions.
"""
from fractions import Fraction
import re

_RAT = re.compile(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?", re.ASCII)
_MAX_BANDS = 16
_SCALE = 1 << 40


def _q(v):
    if type(v) is int:
        if v.bit_length() > 200:
            raise ValueError("oversized integer")
        return Fraction(v)
    if type(v) is not str or len(v) > 64 or not _RAT.fullmatch(v):
        raise ValueError("expected exact bounded rational")
    return Fraction(v)


def _bands(raw):
    if type(raw) is not list or len(raw) > _MAX_BANDS:
        raise ValueError("invalid band count")
    out = []
    for r in raw:
        if type(r) is not dict or set(r) != {"mass", "lo", "hi"}:
            raise ValueError("invalid band fields")
        w, lo = _q(r["mass"]), _q(r["lo"])
        hi = None if r["hi"] is None else _q(r["hi"])
        if not (w > 0 and lo >= 0 and (hi is None or hi >= lo)):
            raise ValueError("invalid band mass or range")
        out.append((w, lo, hi))
    out.sort(key=lambda b: b[1])
    for (_, _, hi), (_, lo, _) in zip(out, out[1:]):
        if hi is None or hi >= lo:
            raise ValueError("closed bands must be disjoint")
    gamma = 1-sum((w for w, _, _ in out), Fraction(0))
    if gamma < 0:
        raise ValueError("band lower masses exceed total probability")
    return out, gamma


def _project(z, lo, hi):
    value = max(z, lo)
    return value if hi is None else min(value, hi)


def _mean(z, bands, gamma):
    return gamma*z + sum((w*_project(z, lo, hi) for w,lo,hi in bands), Fraction(0))


def _dual(q, z, bands):
    distance = sum((w*(z-_project(z,lo,hi))**2 for w,lo,hi in bands), Fraction(0))
    return (distance-(q-z)**2)/q


def spectral_debt_at_mean(mean, raw_bands):
    """Sharp minimum variance/mean at an exact positive mean.

    Returns exact dual shift and a matching finite atomic probability
    measure. Atom ordering is canonical by band lower endpoint.
    """
    q = _q(mean)
    if q <= 0:
        raise ValueError("mean must be positive")
    bands, gamma = _bands(raw_bands)
    points = sorted({Fraction(0)} | {lo for _,lo,_ in bands} |
                    {hi for _,_,hi in bands if hi is not None})
    if q < _mean(points[0], bands, gamma):
        raise ValueError("mean below feasible range")
    z = None
    for a,b in zip(points, points[1:]):
        fa, fb = _mean(a,bands,gamma), _mean(b,bands,gamma)
        if q == fa:
            z = a
            break
        if fa < q <= fb:
            z = a+(q-fa)*(b-a)/(fb-fa)
            break
    if z is None:
        last = points[-1]
        f = _mean(last,bands,gamma)
        if q == f:
            z = last
        elif q > f:
            slope = gamma+sum((w for w,_,hi in bands if hi is None), Fraction(0))
            if slope <= 0:
                raise ValueError("mean above feasible range")
            z = last+(q-f)/slope
        else:
            raise ValueError("unresolved mean interval")
    atoms = [_project(z,lo,hi) for _,lo,hi in bands]
    if _mean(z,bands,gamma) != q:
        raise ValueError("mean reconstruction mismatch")
    second = gamma*z*z+sum((w*x*x for (w,_,_),x in zip(bands,atoms)), Fraction(0))
    variance = second-q*q
    debt = variance/q
    if debt < 0 or debt != _dual(q,z,bands):
        raise ValueError("primal/dual mismatch")
    return {"shift":str(z), "band_atoms":[str(x) for x in atoms],
            "remainder_mass":str(gamma), "remainder_atom":str(z),
            "variance":str(variance), "debt":str(debt)}


def uniform_spectral_debt(mean_lower, mean_upper, raw_bands, shift, duration=1):
    """Exact lower bound on integrated variance/mean on a time interval.

    The same band mass lower bounds and mean range must hold a.e. on
    the interval. Any nonnegative rational shift gives a sound bound;
    no optimality of the shift is required.
    """
    qlo,qhi,z,dt = map(_q,(mean_lower,mean_upper,shift,duration))
    if not (0 < qlo <= qhi and z >= 0 and dt > 0):
        raise ValueError("invalid mean, shift or duration")
    bands,_ = _bands(raw_bands)
    bound = dt*max(Fraction(0),min(_dual(qlo,z,bands),_dual(qhi,z,bands)))
    if len(str(bound)) > 128:
        bound = Fraction((bound.numerator*_SCALE)//bound.denominator,_SCALE)
    if len(str(bound)) > 128:
        raise ValueError("bound exceeds receipt size")
    return str(bound)
