# Axisymmetric polynomial-tail selection rule excludes all higher forced pressure resonances

**Date:** 2026-12-05
**Status:** conditional all-orders degree theorem with exact-rational regression.

## 1. Pressure-order indexing

Use a differentiated stationary axisymmetric expansion
\[
W=\sum_{n\ge0}W_n,\qquad
W_0=a\sim r^{-1},\qquad W_n\sim r^{-(2n+1)}\quad(n\ge1).
\]
The pressure coefficient at order \(n\) has radial degree \(-2(n+1)\), and its Poisson source has radial degree \(-2n-4\). The spherical-harmonic multiplier is
\[
-\Delta(r^{-2(n+1)}P_l)=
\left(l(l+1)-2(n+1)(2n+1)\right)r^{-2n-4}P_l.
\]
The resonant angular degree is therefore
\[
\boxed{l=2n+1.}
\]

The leading field has component degrees \((1,0,0)\) in the representation
\[
W_n=r^{-(2n+1)}(F_n(c)e_r+hG_n(c)e_\theta+hJ_n(c)e_\phi),
\quad c=\cos\theta,\ h=\sin\theta.
\]
The first correction has the exceptional bounds \((\deg F_1,\deg G_1,\deg J_1)\le(2,1,1)\). For every \(n\ge2\), the inductive class is
\[
\boxed{\deg F_n\le2n-1,\qquad
\deg G_n,\deg J_n\le2n-2.}
\]
This class includes the gradient of a free harmonic pressure mode \(r^{-2n}P_{2n-1}\) from the preceding pressure order: its radial and tangential components have degrees \(2n-1\) and \(2n-2\), respectively. Free harmonic modes are not discarded.

## 2. Leading-field interaction

For \(n\ge2\), direct spherical differentiation of
\((a\cdot\nabla)W_n+(W_n\cdot\nabla)a\) gives radial and polar coefficients
\[
B_{0n}=-(2n+2)\alpha cF_n
+\frac\alpha2(1-c^2)F_n'
-2\sigma(1-c^2)J_n,
\]
\[
H_{0n}=-(2n+1)\alpha cG_n
+\frac\alpha2(1-c^2)G_n'
-2\sigma cJ_n.
\]
Its divergence source is
\[
S_{0n}=-(2n+1)B_{0n}-\frac d{dc}((1-c^2)H_{0n}).
\]
The component degree bounds imply
\[
\deg B_{0n}\le2n,\quad \deg H_{0n}\le2n-1,
\quad\boxed{\deg S_{0n}\le2n.}
\]

## 3. Interactions among correction fields

For \(i,j\ge1\), put \(k=i+j\) and write the radial/polar/azimuthal coefficient triples as \((F_i,G_i,J_i)\) and \((F_j,G_j,J_j)\). The symmetric cross-convection has radial and polar coefficients
\[
B_{ij}=-(2k+2)F_iF_j
-(1-c^2)(G_iF_j'+G_jF_i')
-2(1-c^2)(G_iG_j+J_iJ_j),
\]
\[
H_{ij}=-2jF_iG_j-2iF_jG_i+2cG_iG_j
-(1-c^2)(G_iG_j)'-2cJ_iJ_j.
\]
The divergence source is
\[
S_{ij}=-(2k+1)B_{ij}-\frac d{dc}((1-c^2)H_{ij}).
\]
For \(i,j\ge2\), the inductive degree class gives \(\deg S_{ij}\le2k-2\). If one index is 1, its exceptional radial degree two gives the weaker but sufficient bound \(\deg S_{1j}\le2k-1\). For \(i=j=1\), the first-order source has degree at most four. Hence every correction-correction interaction contributing at pressure order \(k\ge2\) has degree at most \(2k\).

## 4. Induction and resonance exclusion

At pressure order \(n\ge2\), the source is the sum of the leading-field interaction \(S_{0n}\) and correction-correction interactions with indices adding to \(n\). Sections 2–3 show
\[
\boxed{\deg S_n\le2n.}
\]
But the only resonant spherical harmonic is \(l=2n+1\), which is one degree higher. Therefore its projection vanishes identically:
\[
\boxed{\text{No higher forced logarithmic pressure resonance occurs for }n\ge2.}
\]
The exceptional first pressure correction \(n=1\) can have a forced \(l=3\) resonance; the swirl calculation gives its cancellation condition \(\sigma^2/\alpha^2=31/60\). At all subsequent orders, free resonant harmonic pressure terms are still permitted. Their gradients populate the next velocity coefficient with exactly the degree class required to close the induction, but they do not force a logarithm.

## 5. What the theorem does and does not say

This is an all-orders algebraic selection rule conditional on the stationary axisymmetric differentiated expansion and the stated polynomial degree hierarchy. It does not establish that an actual DSS profile exists, that it has this hierarchy, or that a free harmonic coefficient is zero. It does not establish global matching, finite-energy initial data, stability, or blow-up. Non-axisymmetric angular modes require a separate representation and are outside this theorem.

The immediate research bottleneck is no longer the appearance of new higher odd pressure logarithms in this class. It is the existence and global matching of the profile, its free harmonic coefficients, and compatibility with the required finite-energy/stability construction.

## 6. Reproducibility

Run:

    python3 -B research/check_dss_all_higher_pressure_resonances.py
    python3 -B research/test_dss_all_higher_pressure_resonances.py

The exact-rational checker samples every pressure order from 2 through 8 and every correction-index split at each order. It verifies the displayed degree bounds, not the PDE expansion hypotheses or profile existence.
