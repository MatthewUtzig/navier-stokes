# Fixed-cell DSS recurrence defect: mean/fluctuation Poincaré refinement

**Date:** 2026-12-06  
**Status:** conditional analytic lemma; no blow-up or global-regularity conclusion  
**Parent:** `MASTER_PROMPT.md`; exact unforced 3D Navier–Stokes research  
**Scope:** smooth divergence-free solutions of the stated fixed-cell pullback equation on the unit three-torus

## 1. Setup

Let \(\ell(s)=L e^{s/2}\), with \(L>0\), and let \(q(s,z)=W(s,\ell(s)z)\) be a smooth divergence-free field on \(\mathbb T^3=(\mathbb R/\mathbb Z)^3\). Assume the exact fixed-cell equation
\[
q_s+\frac12q+\ell^{-1}(q\cdot\nabla)q
=-\ell^{-1}\nabla\pi+\nu\ell^{-2}\Delta q,
\qquad \nabla\cdot q=0.
\]
All integrations below are over the unit torus. Define the spatial mean and mean-zero fluctuation
\[
m(s)=\int_{\mathbb T^3}q(s,z)\,dz,\qquad v(s,z)=q(s,z)-m(s).
\]
Set \(E_0=\|q(0)\|_2^2\), and suppose \(E_0>0\). Let
\[
\alpha=\frac{|m(0)|^2}{E_0}\in[0,1],\qquad
\gamma=\frac{8\pi^2\nu}{L^2}>0.
\]

## 2. Mean and fluctuation equations

Integrating the PDE over the torus eliminates transport, pressure gradient and Laplacian:
\[
m'(s)+\frac12m(s)=0,
\qquad m(s)=e^{-s/2}m(0).
\]
Pair the PDE with \(v\). Since \(v\) has zero mean, \(\int v\cdot q=\|v\|_2^2\). Also
\[
\int (q\cdot\nabla)q\cdot v
=\int (q\cdot\nabla)q\cdot q
-\int (q\cdot\nabla)q\cdot m=0,
\]
where the first term is the integral of a divergence and the second vanishes by periodicity and \(\nabla\cdot q=0\). Pressure and diffusion integrate by parts in the usual way. Thus
\[
\frac12\frac{d}{ds}\|v\|_2^2+\frac12\|v\|_2^2
=-\nu\ell(s)^{-2}\|\nabla v\|_2^2.
\]
On the unit torus, the sharp first nonzero Laplacian eigenvalue is \(4\pi^2\), so Poincaré gives
\[
\|\nabla v\|_2^2\ge4\pi^2\|v\|_2^2.
\]
Consequently
\[
\frac{d}{ds}\|v\|_2^2+
\left(1+8\pi^2\nu L^{-2}e^{-s}\right)\|v\|_2^2\le0,
\]
and integration yields
\[
\|v(T)\|_2^2\le
e^{-T-\gamma(1-e^{-T})}\|v(0)\|_2^2.
\]
The mean evolves exactly, \(|m(T)|^2=e^{-T}|m(0)|^2\). Orthogonality of mean and fluctuation therefore gives the two-mode energy estimate
\[
\boxed{
\frac{\|q(T)\|_2^2}{E_0}
\le e^{-T}\left[\alpha+(1-\alpha)e^{-\gamma(1-e^{-T})}\right].
}
\]

## 3. Strengthened recurrence defect

Let \(R\) be an orthogonal lattice symmetry of the unit torus and define
\[
\delta_T=\|q(T)-R q(0,R^{-1}\cdot)\|_2.
\]
The symmetry preserves the \(L^2\) norm. By the reverse triangle inequality,
\[
\delta_T\ge\left|\|q(0)\|_2-\|q(T)\|_2\right|.
\]
The energy estimate above has \(\|q(T)\|_2\le\|q(0)\|_2\), hence
\[
\boxed{
\frac{\delta_T}{\|q(0)\|_2}
\ge
1-e^{-T/2}
\sqrt{\alpha+(1-\alpha)e^{-\gamma(1-e^{-T})}}.
}
\]
This strictly improves the baseline \(1-e^{-T/2}\) whenever the initial field has a nonzero mean-zero component (\(\alpha<1\)), because viscosity and the torus spectral gap dissipate that component in addition to the similarity damping. The improvement is not asserted for spatially constant fields (\(\alpha=1\)); those have no fluctuation to dissipate.

## 4. Rational upper envelope for reproducible comparisons

For \(T>0\), \(e^{-T}\le(1+T)^{-1}\) and
\[
1-e^{-T}\ge\frac{T}{1+T}.
\]
Using \(e^{-x}\le(1+x)^{-1}\) again gives the fully rational upper envelope
\[
\boxed{
\frac{\|q(T)\|_2^2}{E_0}
\le
U(T,\alpha,\gamma)
:=
\frac{\alpha}{1+T}
+\frac{1-\alpha}{1+(1+\gamma)T}.
}
\]
Here \(\gamma\) may be replaced by any certified rational lower bound for \(8\pi^2\nu/L^2\). This rational envelope is convenient for exact regression and certificate arithmetic. It is an auxiliary bound; the exact exponential inequality in Section 3 is sharper.

A rational number \(c\in[0,1]\) is a certified lower bound for the normalized defect whenever
\[
U(T,\alpha,\gamma)\le(1-c)^2,
\]
because then \(\sqrt{\|q(T)\|_2^2/E_0}\le1-c\).

## 5. Scope and non-implications

This is a conditional estimate for a smooth solution of the exact fixed-cell equation. It does **not** show that a whole-space backward DSS profile in the Alpöge–Buckmaster construction induces this fixed-cell torus equation. In particular, moving similarity lattices, whole-space cutoff errors, boundary fluxes, residual forcing, or defect measures cannot be discarded without a separate theorem.

The estimate is an obstruction to exact/near recurrence in this fixed-cell model. It is not a blow-up construction, does not verify the Alpöge–Buckmaster certificate, and does not settle the Clay problem.

## 6. Reproducibility

Run:
```sh
PYTHONDONTWRITEBYTECODE=1 python3 -B -W error research/check_fixed_cell_dss_poincare_mode_defect.py
```
The checker uses only `fractions.Fraction` and exact rational inequalities. It validates the rational envelope and sample rational defect lower bounds; the analytic Poincaré and energy estimates are proved above, not numerically inferred.
