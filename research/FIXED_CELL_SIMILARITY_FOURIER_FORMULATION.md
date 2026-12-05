# Fixed-cell formulation for moving-lattice similarity profiles

**Date:** 2026-12-05
**Status:** exact coordinate/Fourier derivation; not an existence result
**Scope:** rewrite the unforced backward-similarity equation on a fixed unit torus, avoiding the common mistake of treating the expanding similarity lattice as stationary.

## 1. Moving-cell similarity equation

Let \(\tau=T-t\), \(s=-\log\tau\), \(y=x/\sqrt\tau\), and
\[
u(t,x)=\tau^{-1/2}W(s,y),\qquad p(t,x)=\tau^{-1}P(s,y).
\]
For a physical torus of side length \(L\), the similarity-coordinate period is
\[
\ell(s)=L/\sqrt{\tau}=L e^{s/2},\qquad \ell'/\ell=1/2.
\]
The profile equation on the moving lattice \(\ell(s)\mathbb Z^3\) is
\[
W_s+\tfrac12 W+\tfrac12(y\cdot\nabla_y)W
 +(W\cdot\nabla_y)W=-\nabla_yP+\nu\Delta_yW,
\quad \nabla_y\cdot W=0.
\]

## 2. Pullback to a fixed unit torus

Define \(z=y/\ell(s)\) and \(q(s,z)=W(s,\ell(s)z)\), with
\(\pi(s,z)=P(s,\ell(s)z)\). The chain rule at fixed \(y\) gives
\[
W_s|_y=q_s-\frac{\ell'}{\ell}z\cdot\nabla_zq
      =q_s-\tfrac12 z\cdot\nabla_zq.
\]
Also \(y\cdot\nabla_yW=z\cdot\nabla_zq\),
\(\nabla_y=\ell^{-1}\nabla_z\), and
\(\Delta_y=\ell^{-2}\Delta_z\). The moving-cell derivative and similarity
drift cancel exactly. Thus
\[
q_s+\tfrac12q+\ell^{-1}(q\cdot\nabla_z)q
=-\ell^{-1}\nabla_z\pi+\nu\ell^{-2}\Delta_zq,
\qquad \nabla_z\cdot q=0
\]
on the fixed unit torus.

This is an equivalent coordinate formulation for a sufficiently regular
field with the stated moving-periodicity. It is not a fixed-profile ansatz:
\(q\) remains time-dependent, and the coefficients \(\ell^{-1}\) and
\(\ell^{-2}\) vary with similarity time.

## 3. Leray-projected Fourier system

Write
\[
q(s,z)=\sum_{n\in\mathbb Z^3}\widehat q_n(s)e^{2\pi i n\cdot z},
\qquad n\cdot\widehat q_n=0.
\]
For \(n\ne0\), let \(\mathbb P_n=I-n\otimes n/|n|^2\). The projected
mode equation is
\[
\partial_s\widehat q_n+\tfrac12\widehat q_n
+\frac{2\pi i}{\ell(s)}\mathbb P_n
 \sum_{m+k=n}(\widehat q_m\cdot k)\widehat q_k
+\nu\frac{4\pi^2|n|^2}{\ell(s)^2}\widehat q_n=0.
\]
The zero mode obeys \(\partial_s\widehat q_0+\tfrac12\widehat q_0=0\):
the spatial mean of the periodic divergence-free transport term and the
Laplacian both vanish. The pressure gradient has zero mean.

The physical similarity wave number is
\(2\pi|n|/\ell(s)\), decreasing like \(e^{-s/2}\). Therefore the
viscous damping coefficient of a fixed unit-cell mode decreases like
\(e^{-s}\), while the nonlinear coefficient decreases like \(e^{-s/2}\).
This coefficient evolution is essential when interpreting long-time
numerical experiments in similarity coordinates.

## 4. Research value and limitations

This formulation supplies a fixed-domain spectral-Galerkin starting point
for the moving-torus problem. It avoids comparing Fourier coefficients from
different moving lattices as if they belonged to one fixed physical frequency
grid. It also gives direct regression targets for the time derivative,
nonlinear coefficient, pressure projection, and viscous symbol.

It does **not** establish a nontrivial periodic profile, finite-time
singularity, global regularity, or stability. Any Galerkin computation must
still control truncation, aliasing, residuals, and the limit as the cutoff
increases. In particular, the decaying viscous coefficient in similarity
coordinates is not a proof that viscosity becomes negligible in a way that
permits blow-up.

## 5. Exact checks

Run:
`python3 -B research/check_fixed_cell_similarity_fourier.py`

The checker uses exact rational arithmetic for the lattice rate, chain-rule
cancellation, and coefficient powers. It is an algebraic regression test,
not a PDE solver or proof.
