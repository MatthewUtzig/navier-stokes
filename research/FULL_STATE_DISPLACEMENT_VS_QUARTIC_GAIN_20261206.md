# Full-state displacement versus newborn quartic gain

Date: 2026-12-06 UTC
Status: exact local expansion conditional on the stated smooth weighted-space solution; not a blow-up theorem.

## Purpose

Record a structural obstruction to iterating a positive pure-swirl source event by resetting the meridional current to zero. The result is relevant to same-trajectory recurrence, not to the existence of a single positive source event.

## Setup

Use the axisymmetric lifted variables
\[
F=u^\theta/r,\qquad G=\omega^\theta/r,\qquad
T=-\partial_z(-\Delta_5)^{-1},\qquad
\mathcal K=-\partial_{zz}(-\Delta_5)^{-1}.
\]
At a pure-swirl initial section take \(G(0)=0\) and
\[
F_0^2=H_0=f_0(r^2)+f_1(r^2)\cos z,
\quad f_1(x)=(x-9/4)e^{-x},
\quad w_1(x)=-\tfrac14e^{-x},
\]
with
\[
f_0(x)=\left(\frac{2251}{1000}+\frac{13}{10}x^5\right)e^{-x}.
\]
For \(B=-\partial_r^2-3r^{-1}\partial_r=-8\partial_x-4x\partial_{xx}\), direct differentiation gives
\[
(B+1)w_1=f_1.
\]
Hence
\[
\partial_zH_0=-f_1(r^2)\sin z\ne0,
\qquad \mathcal K H_0=w_1(r^2)\cos z\ne0.
\]

Assume a smooth solution exists on a short interval in spaces that justify differentiating the tagged-current equation
\[
(\partial_s+b\cdot\nabla-\epsilon\Delta_5)G_{src}
=\partial_z(F^2),\qquad G_{src}(0)=0.
\]
Then
\[
G_{src}(s)=s\partial_zH_0+O(s^2),
\qquad
U_{src}(s)=TG_{src}(s)=s\mathcal K H_0+O(s^2).
\]
Thus the full state displacement is nonzero and order \(s\).

## Exact leading norms

With reduced measure \(dm_5=r^3drdz\), and the periodic core convention,
\[
\|\partial_zH_0\|_2^2
=\frac\pi2\int_0^\infty x(x-9/4)^2e^{-2x}dx
=\frac{33\pi}{128},
\]
and
\[
\|\mathcal K H_0\|_2^2
=\frac\pi2\int_0^\infty \frac{x}{16}e^{-2x}dx
=\frac\pi{128}.
\]
The ratio of the squared leading coefficients is exactly 1/33. The fixed angular normalization multiplies both by the same factor.

## Comparison with the source action

For the newborn quartic balance, write
\[
N_\epsilon(s)=\frac c2s^2-\epsilon d_0s
+O(s^3+\epsilon s^2),\qquad c,d_0>0.
\]
In the activation regime \(\epsilon\ll s\), the gain is order \(s^2\), whereas the generated omitted state is order \(s\).

Therefore a procedure that evolves to a positive event and then resets \(G\) and \(U\) to zero discards a leading-order component larger than the event gain. Such a reset is not a valid Navier–Stokes evolution.

## Correct next problem

A same-history renewal argument must construct an actual return map on the full state \((F,G)\), including the nonlocal Hodge field. It must control:
1. the old-current contribution to the signed quartic action;
2. the full-state return distance in a norm controlling the quartic receiver;
3. the inter-event evolution and dissipation;
4. a quantitative invariant cone, contraction, or positive action increment.

No such return mechanism is established here. This is a no-reset obstruction, not a no-blow-up theorem.

## Independent exact arithmetic check

For integer \(n\ge0\),
\[
\int_0^\infty x^n e^{-2x}dx=\frac{n!}{2^{n+1}}.
\]
Expanding \(x(x-9/4)^2\) gives 33/64; the second integral is 1/64. The companion checker verifies these rational values and the Taylor threshold below.

## Taylor remainder correction

If \(|\sigma''(s)|\le M_2\) and \(\sigma(0)=0,\sigma'(0)=c>0\), then
\[
\sigma(s)\ge cs-\tfrac12M_2s^2.
\]
To guarantee \(\sigma(s)\ge cs/2\) for every \(s\in[0,2\delta]\), it is sufficient to require
\[
2M_2\delta\le c.
\]
The weaker condition \(M_2\delta\le c\) is insufficient on the full interval.

## Verification classification

- Exact: operator identities and rational integrals for the stated periodic core.
- Conditional: short-time Taylor expansions under smooth weighted-space bounds.
- Not proved: uniform estimates for a compactly supported datum, same-history recurrence, or finite-time blow-up.
