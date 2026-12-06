# Moving-torus similarity energy: exact scaling and fixed-cell obstruction boundary

**Date:** 2026-12-06  
**Status:** exact change-of-variables identity for a smooth unforced solution on the physical unit torus; not a blow-up result.

## Purpose

The fixed-cell recurrence lemmas apply only when the similarity-variable field solves the stated PDE on one fixed torus. A physical periodic solution near a candidate singular time does not produce a fixed similarity torus: the similarity cell expands. This note derives the exact energy scaling and records the resulting obstruction to transferring fixed-cell decay arguments.

## Similarity variables

Let $u$ be a smooth unforced Navier–Stokes solution on the physical unit torus $\mathbb T^3=(\mathbb R/\mathbb Z)^3$ for $t<T_*$. Put
\[
\tau=T_*-t,\qquad s=-\log\tau,\qquad y=x/\sqrt\tau,
\qquad u(x,t)=\tau^{-1/2}W(s,y),
\qquad p(x,t)=\tau^{-1}P(s,y).
\]
The similarity cell is
\[
Q_s=\tau^{-1/2}[0,1]^3=[0,e^{s/2}]^3,
\]
with opposite faces identified. Its side length is $e^{s/2}$, not a fixed unit length. The transformed field is periodic on this expanding lattice.

Direct differentiation gives
\[
W_s+\tfrac12 y\cdot\nabla W+\tfrac12W
+(W\cdot\nabla)W+\nabla P=\nu\Delta W,
\qquad \nabla\cdot W=0.
\]

## Exact physical-energy relation

Define
\[
E_u(t)=\int_{\mathbb T^3}|u(x,t)|^2\,dx,
\qquad
E_W(s)=\int_{Q_s}|W(s,y)|^2\,dy.
\]
Since $dx=\tau^{3/2}dy$ and $|u|^2=\tau^{-1}|W|^2$,
\[
\boxed{E_u(t)=\tau^{1/2}E_W(s),\qquad E_W(s)=e^{s/2}E_u(t).}
\]
For a smooth unforced solution the physical energy equality is
\[
\frac{d}{dt}E_u(t)=-2\nu\int_{\mathbb T^3}|\nabla_xu|^2\,dx.
\]
Also $\nabla_xu=\tau^{-1}\nabla_yW$, hence
\[
\int_{\mathbb T^3}|\nabla_xu|^2dx
=\tau^{-1/2}\int_{Q_s}|\nabla_yW|^2dy.
\]
Using $dt/ds=\tau$ and differentiating $E_W=e^{s/2}E_u$ yields
\[
\boxed{
\frac{d}{ds}E_W(s)
=\frac12E_W(s)-2\nu\int_{Q_s}|\nabla_yW|^2dy.}
\]
This identity includes the moving-cell geometry through the exact change of variables; it is not the fixed-unit-torus energy identity.

## Consequences for recurrence arguments

1. Physical energy monotonicity gives only
   \[
   E_W(s)\leq e^{s/2}E_u(t_0),
   \]
   not a uniform-in-$s$ bound on similarity-cell $L^2$ energy.
2. The first nonzero eigenvalue on the expanding cell is
   \[
   \lambda_1(Q_s)=4\pi^2e^{-s}.
   \]
   Thus Poincaré gives $\|\nabla W\|_2^2\geq4\pi^2e^{-s}\|W-\bar W\|_2^2$, with a spectral gap that degenerates as $s\to\infty$.
3. Substituting this into the energy identity does not yield the fixed-cell exponential contraction. The positive $\tfrac12E_W$ term and shrinking spectral gap prevent that inference.

Therefore, the fixed-cell mean-zero Poincaré recurrence obstruction proved elsewhere is valid for its own fixed-cell model, but it cannot be applied to a physical periodic blow-up scenario without a separate theorem identifying a fixed lattice and controlling all rescaling/interface terms.

## Verification boundary

The formulas above follow from the stated smooth change of variables and the classical physical energy equality. The companion exact-rational checker validates the scaling exponents and rational cell-gap factor; it does not prove existence of a singular solution, a profile, or any transfer from a physical solution to a fixed-cell equation.
