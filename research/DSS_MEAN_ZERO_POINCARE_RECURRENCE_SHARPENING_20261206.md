# Mean-zero Poincaré sharpening of the fixed-cell DSS recurrence defect

**Date:** 2026-12-06  
**Status:** conditional analytic lemma for the fixed-cell equation; not a blow-up theorem and not a claim that a physical DSS profile lives on a fixed torus.

## Setup

Let $\mathbb T^3=(\mathbb R/\mathbb Z)^3$ and let $q$ be a sufficiently regular divergence-free solution of
\[
q_s+\frac12q+\ell(s)^{-1}(q\cdot\nabla)q
=-\ell(s)^{-1}\nabla\pi+\nu\ell(s)^{-2}\Delta q,
\qquad \ell(s)=Le^{s/2},\quad L,\nu>0.
\]
Write $m(s)=\int_{\mathbb T^3}q(s,x)\,dx$ (unit volume) and $v=q-m$. Let $R$ be an orthogonal integer-lattice automorphism of the torus and set
\[
U_Rv(x)=R v(R^{-1}x),\qquad
D_R(s,T)=\|q(s+T)-R q(s,R^{-1}\cdot)\|_2.
\]
The map $U_R$ is an $L^2$ isometry and preserves zero mean.

## Mean/fluctuation splitting

Averaging the equation gives
\[
m'(s)+\tfrac12m(s)=0,
\qquad m(s+T)=e^{-T/2}m(s).
\]
The fluctuation $v$ satisfies the same equation with the additional transport $(m\cdot\nabla)v$. Its $L^2$ pairing with $v$ vanishes because $m$ is spatially constant and $v$ is periodic. The self-transport and pressure pairings also vanish. Thus
\[
\frac{d}{ds}\|v\|_2^2+\|v\|_2^2
=-2\nu L^{-2}e^{-s}\|\nabla v\|_2^2.
\]
Since $v$ has zero mean, the unit-torus Poincaré inequality gives
\[
\|\nabla v\|_2^2\geq4\pi^2\|v\|_2^2.
\]
Integrating the resulting scalar differential inequality yields
\[
\|v(s+T)\|_2
\leq
\exp\!\left[-\frac T2
-4\pi^2\nu L^{-2}e^{-s}(1-e^{-T})\right]\|v(s)\|_2.
\]

## Sharpened recurrence obstruction

Constants and mean-zero fields are orthogonal in $L^2$, and the torus rotation preserves this splitting. Applying the reverse triangle inequality separately to the two components gives
\[
\boxed{
D_R(s,T)^2\geq
(1-e^{-T/2})^2\|m(s)\|_2^2
+
\left(1-e^{-T/2-4\pi^2\nu L^{-2}e^{-s}(1-e^{-T})}\right)^2
\|v(s)\|_2^2.}
\]
Here $\|m\|_2=|m|$ because the torus has unit volume. In particular, if $q$ is mean-zero and nonzero, its recurrence defect is strictly larger than the baseline drift-only obstruction for every $T>0$ and $\nu>0$.

A rational lower bound avoids evaluating exponentials. Put $a=\nu L^{-2}e^{-s}>0$ and
\[
x_0=\frac T2+36a\frac{T}{1+T}.
\]
Using $4\pi^2>36$, $1-e^{-T}\geq T/(1+T)$, and $1-e^{-x}\geq x/(1+x)$ for $x\geq0$, we obtain
\[
D_R(s,T)^2\geq
\left(\frac{T}{T+2}\right)^2\|m(s)\|_2^2
+
\left(\frac{x_0}{1+x_0}\right)^2\|v(s)\|_2^2.
\]
All coefficients in this last inequality are rational whenever $T$ and $a$ are rational.

## Proof boundary and significance

This improves the fixed-cell recurrence estimate by isolating the spatially constant mode and exploiting the spectral gap on the mean-zero component. It is a rigorous quantitative obstruction to near-recurrence in this particular fixed-cell model, and it identifies the zero-mean case as the strongest regime.

It does **not** rule out a backward discretely self-similar Navier–Stokes profile in physical space. Such a conclusion would require proving that the physical solution induces precisely this fixed-cell equation with the same torus lattice and similarity-time identification. A changing similarity lattice, a different domain identification, or insufficient regularity invalidates that transfer. Nor does this lemma supply profile existence or blow-up.

## Verification

The companion script checks the rational coefficient bounds and monotonicity inequalities exactly using Python Fraction. It does not numerically approximate the PDE, prove Poincaré for the continuum, or verify a candidate profile. The analytic proof above supplies those separate arguments.
