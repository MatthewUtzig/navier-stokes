"""Physical R3 low-band persistence and spectral debt receipts.

Inputs must be verified bounds on one classical, finite-energy unforced
trajectory. No trajectory or live worker authentication is created here.
"""
from fractions import Fraction
import re

from shear_bkm_negative_control import exp_neg_bounds

_RAT = re.compile(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?", re.ASCII)
_SCALE = 1 << 40


def _q(v):
    if type(v) is int:
        if v.bit_length() > 200:
            raise ValueError("oversized integer")
        return Fraction(v)
    if type(v) is not str or len(v)>64 or not _RAT.fullmatch(v):
        raise ValueError("expected bounded exact rational")
    return Fraction(v)


def _down(v):
    return Fraction((v.numerator*_SCALE)//v.denominator,_SCALE)


def _receipt(v):
    out=str(v)
    if len(out)>128:
        out=str(_down(v))
    if len(out)>128:
        raise ValueError("receipt exceeds arithmetic size")
    return out


def low_band_persistence(viscosity,cutoff_lambda,duration,energy_upper,
                         initial_low_norm_lower,force_constant_upper):
    """Uniform lower bounds on low Fourier L2 norm and energy fraction.

    cutoff_lambda is K^2 in the unitary R3 Fourier convention.
    The force bound ||P_{<=K} Leray div(u tensor u)||_2 <= c*E is
    independently guaranteed by c >= K^(5/2)/27, checked algebraically.
    """
    nu,L,dt,E,r,c=map(_q,(viscosity,cutoff_lambda,duration,energy_upper,
                         initial_low_norm_lower,force_constant_upper))
    if not (nu>0 and L>0 and dt>0 and E>0 and r>=0 and r*r<=E and c>0):
        raise ValueError("invalid energy, frequency or time enclosure")
    if (27*c)**4<L**5:
        raise ValueError("force constant does not dominate cutoff bound")
    # exp_neg_bounds is the exact alternating-series/range-reduction helper.
    elo=Fraction(exp_neg_bounds(str(nu*L*dt))[0])
    floor=max(Fraction(0),elo*r-c*E*(1-elo)/(nu*L))
    norm=_down(floor)
    fraction=_down(norm*norm/E)
    return {"low_norm_lower":_receipt(norm),"low_fraction_lower":_receipt(fraction)}


def one_low_band_debt(duration,low_fraction,mean_lower,cutoff_lambda):
    """Integrated lower bound on Var(lambda)/q without a high-band receipt."""
    dt,a,q,L=map(_q,(duration,low_fraction,mean_lower,cutoff_lambda))
    if not (dt>0 and 0<=a<=1 and q>0 and L>=0):
        raise ValueError("invalid one-band enclosure")
    if q<=L or a==0:
        return "0"
    if a==1:
        raise ValueError("unit low-band mass contradicts mean above cutoff")
    return _receipt(dt*a*(q-L)**2/((1-a)*q))
