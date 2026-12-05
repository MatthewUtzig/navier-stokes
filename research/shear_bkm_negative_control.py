"""Exact rational enclosures for an explicit unforced periodic shear.

u=(sum_k a_k exp(-nu*k*k*t) sin(k*y),0,0) on the 2*pi torus.
All a_k>0. This is a regular negative control, not a blow-up example.
"""
from fractions import Fraction
import re

_RAT = re.compile(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?", re.ASCII)
_EXP_SCALE = 1 << 80
_OUT_SCALE = 1 << 40


def _q(v):
    if type(v) is int:
        if v.bit_length() > 200:
            raise ValueError("oversized integer")
        return Fraction(v)
    if type(v) is not str or len(v)>64 or not _RAT.fullmatch(v):
        raise ValueError("expected bounded exact rational")
    return Fraction(v)


def _down(v, scale):
    return Fraction((v.numerator*scale)//v.denominator,scale)


def _up(v, scale):
    return -_down(-v,scale)


def _exp_neg(x):
    if x < 0:
        raise ValueError("negative exponent argument")
    if x == 0:
        return Fraction(1),Fraction(1)
    y,k=x,0
    while y>1:
        y/=2
        k+=1
    # Alternating Taylor enclosure on [0,1].
    term,total=Fraction(1),Fraction(1)
    for j in range(1,32):
        term *= -y/j
        total += term
    lo=max(Fraction(0),_down(total,_EXP_SCALE))
    total += term*(-y/32)
    hi=min(Fraction(1),_up(total,_EXP_SCALE))
    for _ in range(k):
        lo=_down(lo*lo,_EXP_SCALE)
        hi=min(Fraction(1),_up(hi*hi,_EXP_SCALE))
    return lo,hi


def exp_neg_bounds(x):
    return tuple(str(v) for v in _exp_neg(_q(x)))


def _params(viscosity,modes):
    nu=_q(viscosity)
    if nu<=0 or type(modes) is not list or not 1<=len(modes)<=16:
        raise ValueError("invalid viscosity or mode list")
    out={}
    for row in modes:
        if type(row) is not dict or set(row)!={"k","amplitude"}:
            raise ValueError("invalid mode fields")
        k,a=row["k"],_q(row["amplitude"])
        if type(k) is not int or not 1<=k<=64 or k in out or a<=0:
            raise ValueError("invalid or duplicate mode")
        out[k]=a
    return nu,sorted(out.items())


def _outputs(lo,hi):
    out=(str(_down(lo,_OUT_SCALE)),str(_up(hi,_OUT_SCALE)))
    if any(len(v)>128 for v in out):
        raise ValueError("enclosure exceeds receipt size")
    return out


def weighted_shear_bkm_bounds(viscosity,modes,endpoints,weights):
    """Outward bounds for integral w(t)||curl u(t)||_inf on a finite grid."""
    nu,modes=_params(viscosity,modes)
    if type(endpoints) is not list or not 2<=len(endpoints)<=65:
        raise ValueError("invalid partition")
    if type(weights) is not list or len(weights)!=len(endpoints)-1:
        raise ValueError("invalid weight count")
    ts,ws=list(map(_q,endpoints)),list(map(_q,weights))
    if ts[0]<0 or any(a>=b for a,b in zip(ts,ts[1:])) or any(w<0 for w in ws):
        raise ValueError("invalid time grid or weight")
    lo=hi=Fraction(0)
    for k,a in modes:
        vals=[_exp_neg(nu*k*k*t) for t in ts]
        coef=a/(nu*k)
        for j,w in enumerate(ws):
            l0,h0=vals[j]
            l1,h1=vals[j+1]
            lo += w*coef*max(Fraction(0),l0-h1)
            hi += w*coef*(h0-l1)
    return _outputs(lo,hi)


def total_shear_bkm_mass(viscosity,modes):
    """Exact integral of physical vorticity sup norm over [0,infinity)."""
    nu,modes=_params(viscosity,modes)
    return str(sum((a/(nu*k) for k,a in modes),Fraction(0)))


def _energies(nu,modes,t):
    return [(k,a*a*l,a*a*h) for k,a in modes
            for l,h in [_exp_neg(2*nu*k*k*t)]]


def _freq(energies):
    emin=sum((l for _,l,_ in energies),Fraction(0))
    emax=sum((h for _,_,h in energies),Fraction(0))
    zmin=sum((k*k*l for k,l,_ in energies),Fraction(0))
    zmax=sum((k*k*h for k,_,h in energies),Fraction(0))
    kmin,kmax=energies[0][0],energies[-1][0]
    if emax<=0:
        raise ValueError("invalid energy enclosure")
    lo=max(Fraction(kmin*kmin),zmin/emax)
    hi=Fraction(kmax*kmax) if emin<=0 else min(Fraction(kmax*kmax),zmax/emin)
    return _outputs(lo,hi)


def shear_spectral_enclosures(viscosity,modes,start,end):
    """Conservative endpoint q bounds and uniform band/mean enclosures."""
    nu,modes=_params(viscosity,modes)
    a,b=_q(start),_q(end)
    if not 0<=a<b:
        raise ValueError("invalid physical interval")
    ea,eb=_energies(nu,modes,a),_energies(nu,modes,b)
    qa,qb=_freq(ea),_freq(eb)
    emax=sum((h for _,_,h in ea),Fraction(0))
    bands=[]
    for k,l,_ in eb:
        w=_down(l/emax,_OUT_SCALE)
        if w>0:
            bands.append({"mass":str(w),"lo":k*k,"hi":k*k})
    # q is decreasing because stretching vanishes on this shear.
    return {"q_start":qa,"q_end":qb,"q_uniform":[qb[0],qa[1]],
            "bands":bands}
