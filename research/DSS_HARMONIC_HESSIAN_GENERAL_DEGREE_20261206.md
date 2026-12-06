# General-degree harmonic Hessian maximum for D_m stress tails

**Date:** 2026-12-06  
**Classification:** exact analytic maximization for the harmonic polynomial
\[
H_m(x,y,z)=z(x+iy)^m,\qquad m\ge 2.
\]
This generalizes the degree-39 / m=38 constant audit. It sharpens a geometric multiplier constant only; it does not prove a nonzero stress multipole, a profile, or Navier–Stokes blowup.

## Hessian and sphere reduction

Write w=x+iy and t=|z|^2 on S^2, so |w|^2=1-t. The nonzero entries are
\[
(H_m)_{xx}=m(m-1)zw^{m-2},\quad
(H_m)_{xy}=i m(m-1)zw^{m-2},\quad
(H_m)_{yy}=-m(m-1)zw^{m-2},
\]
and
\[
(H_m)_{xz}=m w^{m-1},\qquad
(H_m)_{yz}=i m w^{m-1},
\]
with symmetric counterparts. Counting both off-diagonal entries in the Frobenius norm gives
\[
\|D^2H_m\|_F^2=4m^2\left((m-1)^2t(1-t)^{m-2}+(1-t)^{m-1}\right)=4f_m(t).
\]

For m>2,
\[
f_m'(t)=(1-t)^{m-3}
\left[m^2(m-1)^2(1-(m-1)t)-m^2(m-1)(1-t)\right].
\]
The bracket is affine and strictly decreasing. Its unique zero is
\[
t_* = \frac{m^2(m-1)^2-m^2(m-1)}
{(m-1)(m^2(m-1)^2-m^2)}=\frac1m.
\]
The derivative is positive before 1/m and negative after it. The endpoint values are smaller, so this is the global maximum. For m=2, f_2(t)=4 is constant, and the same maximum formula below remains valid (though the maximizer is not unique).

At t=1/m,
\[
f_m(1/m)=m^2(m-1)\left(\frac{m-1}{m}\right)^{m-2}.
\]
Therefore the exact sharp constant is
\[
\boxed{
C_m:=\sup_{\omega\in S^2}\|D^2H_m(\omega)\|_F
=2m\sqrt{m-1}\left(\frac{m-1}{m}\right)^{(m-2)/2}.
}
\]
The same bound holds for the conjugate harmonic. For complex vectors F,G,
\[
|F_iG_j\partial_i\partial_j\overline{H_m}|
\le C_m |F|_2|G|_2.
\]

## Consequence and limits

Any D_m stress-multipole estimate using this fixed harmonic Hessian may replace a coarse angular Hessian constant by C_m (or a rigorously certified rational upper bound for C_m). At m=38 this recovers
\[
C_{38}=76\sqrt{37}(37/38)^{18}<287.
\]
The improvement is uniform in the coefficient fields and angular sectors, but all coefficient-field Sobolev bounds and the finite multipole sum remain separate obligations. A smaller tail bound is not a proof that the exact profile's resonant coefficient is nonzero.

## Verification

`check_dss_harmonic_hessian_general_degree.py` checks the derivative root, exact maximum value, endpoint comparison, and the m=38 specialization using rational arithmetic for m=2,...,512. The m=2 constant case is handled separately. This is an algebraic regression of the displayed formulas, not a numerical PDE computation.
