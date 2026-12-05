# Residual-aware Betchov–Talenti peak-enstrophy floor

**Date:** 2026-12-05
**Status:** conditional a posteriori necessary bound for smooth approximate DSS profiles; not a profile construction or blow-up theorem.
**Target:** the unforced 3D incompressible Navier–Stokes backward profile equation with a controlled residual.

## 1. Setup and residual projection

Let
\[
\mathcal L(W,q)=\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q
\]
and suppose
\[
\mathcal L(W,q)=\mathcal R,\qquad \nabla\cdot W=0,\qquad \nu>0.
\]
Assume \(W,q,\mathcal R\) are smooth and return after a period \(P\) up to a fixed orthogonal isometry, with the polynomial spatial tails used in BETCHOV_TALENTI_EXPLICIT_PEAK_ENSTROPHY_FLOOR.md. Assume the residual pairings below are integrable and continuous in similarity time.

Write
\[
\Omega=\nabla\times W,\quad
X(s)=\|\nabla W(s)\|_2=\|\Omega(s)\|_2,\quad
Y(s)=\|\Delta W(s)\|_2=\|\nabla\Omega(s)\|_2,
\]
and
\[
G(s)=X(s)^2,\qquad
e(s)=\langle\nabla\times\mathcal R(s),\Omega(s)\rangle.
\]
For decaying divergence-free \(W\),
\[
e(s)=\langle\mathcal R(s),-\Delta W(s)\rangle.
\]
The equality follows from \(\nabla\times\Omega=-\Delta W\) and curl integration by parts. It does not require \(\mathcal R\) itself to be divergence-free. Curling also removes any gradient component of the residual.

Define the dimensionless stretching-direction residual level \(\theta\) by the uniform condition
\[
\boxed{|e(s)|\le\theta\,G(s)\quad\text{for every }s\in[0,P].}\tag{R}
\]
At times where \(G(s)=0\), this condition requires \(e(s)=0\). A sufficient, stronger condition is
\[
\|\nabla\times\mathcal R(s)\|_2\le\theta X(s)
\quad\text{for every }s,
\]
by Cauchy–Schwarz. Directly certifying (R) is preferable because it controls only the residual component that enters the enstrophy identity.

## 2. Pointwise residual enstrophy identity

The residual-aware vorticity identity from RESIDUAL_AWARE_DSS_VORTICITY_ENSTROPHY.md gives
\[
\mathcal S(s)=\frac12G'(s)+\nu Y(s)^2+\frac14G(s)-e(s),
\]
where
\[
\mathcal S(s)=\int_{\mathbb R^3}(\Omega\cdot\nabla)W\cdot\Omega\,dy.
\]
The velocity-form cubic term is
\[
N(s)=\int(W\cdot\nabla)W\cdot(-\Delta W)\,dy=-\mathcal S(s).
\]
Thus
\[
\boxed{
\frac12G'(s)+\nu Y(s)^2+N(s)+\frac14G(s)=e(s).
}\tag{1}
\]
For an exact profile, \(e=0\) and (1) is the pointwise enstrophy identity.

Orthogonal return makes \(G\) periodic. Choose a time \(s_*\) where \(G\) attains its maximum. For a nonzero decaying profile, \(X_*=X(s_*)>0\), \(G'(s_*)=0\), and \(Y_*>0\). Equation (1) becomes
\[
\nu Y_*^2+\frac14X_*^2=e(s_*)-N(s_*).
\]
Using (R),
\[
\boxed{
\nu Y_*^2+\left(\frac14-\theta\right)X_*^2
\le |N(s_*)|.
}\tag{2}
\]

## 3. Betchov–Talenti cubic estimate

The Betchov identity and sharp strain Sobolev estimate established in BETCHOV_TALENTI_EXPLICIT_PEAK_ENSTROPHY_FLOOR.md give
\[
|N(s)|\le C_0X(s)^{3/2}Y(s)^{3/2},
\qquad C_0=\frac{2}{3^{9/4}\pi}.
\tag{3}
\]
For clarity, this follows from
\[
N=\frac43\int\operatorname{tr}(S^3),\qquad
|\operatorname{tr}(S^3)|\le\frac1{\sqrt6}|S|_F^3,
\]
Talenti's sharp scalar Sobolev constant on \(\mathbb R^3\), Kato's inequality, and
\[
\|S\|_2^2=\frac12X^2,\qquad
\|\nabla S\|_2^2=\frac12Y^2.
\]
The residual does not enter this spatial inequality.

Let \(a=\frac14-\theta\). If \(0\le\theta<\frac14\), then \(a>0\), and (2)–(3) imply
\[
\nu Y_*^2+aX_*^2
\le C_0X_*^{3/2}Y_*^{3/2}.
\]
Set \(z=(Y_*/X_*)^2>0\). Rearrangement gives
\[
X_*\ge C_0^{-1}\frac{\nu z+a}{z^{3/4}}.
\]
Weighted AM–GM yields
\[
(\nu z+a)^4
\ge\frac{4^4}{3^3}(\nu z)^3a
=\frac{256}{27}\nu^3a\,z^3,
\]
with equality at \(z=3a/\nu\). Therefore
\[
\frac{\nu z+a}{z^{3/4}}
\ge\frac4{3^{3/4}}\nu^{3/4}a^{1/4}.
\]
Substituting \(C_0\) gives the residual-aware peak floor:
\[
\boxed{
\max_{s\in[0,P]}\|\nabla W(s)\|_2
\ge
6\sqrt3\,\pi\,\nu^{3/4}
\left(\frac14-\theta\right)^{1/4},
\qquad 0\le\theta<\frac14.
}\tag{4}
\]
Equivalently,
\[
\boxed{
\max_s\|\nabla W(s)\|_2^4
\ge
11664\,\pi^4\nu^3\left(\frac14-\theta\right).
}\tag{5}
\]

At \(\theta=0\), (4) reduces exactly to the sharp-profile floor
\[
3\sqrt6\,\pi\,\nu^{3/4}.
\]
As \(\theta\uparrow1/4\), the lower bound degenerates to zero. For \(\theta\ge1/4\), this argument yields no positive peak-amplitude floor.

## 4. Why this is different from the existing integrated residual test

The existing residual-aware period estimate controls
\[
\|\nabla\times\mathcal R\|_{L^2_sL^2_y}
\le\theta\|\Omega\|_{L^2_sL^2_y}.
\]
That is an integrated condition. It does not by itself control the residual pairing at the particular time \(s_*\) where \(G\) is maximal. A residual may concentrate in similarity time while retaining a small space-time \(L^2\) norm.

Condition (R) is a separate, uniform-in-\(s\) requirement on the scalar enstrophy pairing. It is sufficient for the peak-time argument and is weaker than requiring a pointwise-in-time bound on the full curl-residual norm. Neither condition should be inferred from finitely many time samples without validated interpolation or derivative bounds.

## 5. Certificate-ready use

For a proposed approximate profile, a computer-assisted certificate can attempt to enclose
\[
\Theta_{\mathrm{str}}
=\sup_{s\in[0,P]}
\frac{|\langle\nabla\times\mathcal R(s),\Omega(s)\rangle|}
{\|\Omega(s)\|_2^2},
\]
with the zero-enstrophy convention specified in (R). If a rigorous enclosure gives \(\Theta_{\mathrm{str}}\le\bar\theta<1/4\), then (4)–(5) are necessary.

A candidate is excluded if its rigorously certified upper bound for the full-period peak \(X_*\) lies below the lower bound in (4). The certificate must include:
- the complete similarity-time interval, including between-node interpolation error;
- spatial truncation and tail error for the residual pairing;
- outward-rounded bounds for the numerator and denominator, with a valid treatment where \(G\) approaches zero;
- the same smoothness, decay, and orthogonal-periodicity hypotheses needed for the cutoff identities.

A finite-grid residual maximum or an ordinary floating-point quadrature is not a validated bound for \(\Theta_{\mathrm{str}}\).

## 6. Scope and limitations

- This is a necessary condition for smooth approximate profiles with the stated periodicity and decay, conditional on the uniform residual-pairing bound (R).
- It does not construct an exact profile or show that an approximate profile can be corrected to one.
- It does not verify the unpublished Alpöge–Buckmaster certificate, the profile fixed-point theorem, or the matching to smooth finite-energy initial data.
- It is not a finite-time blow-up theorem.
- The result is complementary to the integrated residual budget: the latter controls total stretching over a period; this result converts a uniform pointwise residual-pairing margin into a peak-amplitude obstruction.

## 7. Exact-rational companion

Run:

    python3 -B research/check_residual_aware_betchov_peak_floor.py

The companion checks the weighted AM–GM minimizer, exact fourth-power coefficient, zero-residual limit, and rational parameter cases. It does not verify the continuum PDE hypotheses or a numerical certificate.
