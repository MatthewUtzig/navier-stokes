# Quantitative recurrence-defect gap for spatially periodic DSS profiles

**Date:** 2026-12-06  
**Status:** exact conditional estimate for smooth unforced fixed-cell profiles.  
**Prerequisites:** the general real-matrix lattice norm identity in DSS_GENERAL_REAL_MATRIX_LATTICE_NORM_IDENTITY_20261206.md.

## 1. Setup

Let q(s,z) be a smooth divergence-free field on the unit torus satisfying the exact fixed-cell unforced profile equation

\[
q_s+\frac12q+\ell(s)^{-1}(q\cdot\nabla)q
=-\ell(s)^{-1}\nabla\pi+\nu\ell(s)^{-2}\Delta q.
\]

Its energy identity is

\[
X'(s)+X(s)=-2\nu\ell(s)^{-2}G(s),
\quad X(s)=\|q(s)\|_2^2,\quad G(s)=\|\nabla q(s)\|_2^2.
\]

Let A be any invertible real matrix and Q orthogonal. Assume q(s,.) is periodic under both Z3 and A Z3, so the Fourier-support lemma gives

\[
\|Qq(s,A\cdot)\|_2=\|q(s)\|_2.
\]

Define the recurrence defect

\[
E_s(z)=q(s+T,z)-Qq(s,Az).
\]

## 2. Exact defect lower bound

Integrating the energy identity with the factor e^s yields

\[
X(s+T)=e^{-T}X(s)-2\nu I_T(s),
\]

where

\[
I_T(s)=\int_s^{s+T}e^{-(s+T-\sigma)}
\ell(\sigma)^{-2}G(\sigma)\,d\sigma\ge0.
\]

By the reverse triangle inequality and norm preservation,

\[
\begin{aligned}
\|E_s\|_2
&\ge \left|\|q(s+T)\|_2-\|Qq(s,A\cdot)\|_2\right|\\
&\ge \|q(s)\|_2-
\sqrt{e^{-T}\|q(s)\|_2^2-2\nu I_T(s)}.
\end{aligned}
\]

For nonzero q(s), set \(d_T=2\nu I_T(s)/X(s)\). Then

\[
\boxed{
\frac{\|E_s\|_2}{\|q(s)\|_2}
\ge 1-\sqrt{e^{-T}-d_T}
\ge 1-e^{-T/2}.
}
\]

The radicand must be nonnegative for a solution; equivalently \(d_T\le e^{-T}\).

This is a quantitative obstruction: a nonzero exact unforced fixed-cell solution cannot be approximately recurrent with a relative L2 defect below \(1-e^{-T/2}\). Viscous dissipation strengthens the lower bound through d_T.

## 3. Consequences for numerical and approximate DSS searches

For a candidate periodic fixed-cell profile with period T:
- If its measured recurrence residual is smaller than \((1-e^{-T/2})\|q(s)\|_2\), it cannot satisfy the exact unforced profile equation under the stated period-lattice hypotheses.
- A nonzero exact DSS recurrence (zero defect) is impossible.
- A candidate with small recurrence defect must either violate the exact spatial period-lattice assumptions, have a non-negligible PDE/energy residual, include a forcing/boundary flux term, or fail the smooth fixed-cell hypotheses.
- The dissipation-aware bound can be used as a certificate sanity check before expensive interval verification.

This gives a quantitative filter, not a blow-up construction.

## 4. Scope

The estimate applies only when:
1. q is smooth and divergence-free on the fixed torus;
2. the displayed unforced fixed-cell equation holds exactly;
3. q has both spatial period lattices Z3 and A Z3;
4. A is invertible and Q orthogonal;
5. the recurrence defect is measured in the same fixed-cell L2 norm.

It does not apply to the whole-space decaying Alpöge–Buckmaster profile, a localized/glued torus solution with nonzero interface terms, or a forced equation unless the corresponding residual/forcing contribution is added to the energy balance.

No numerical certificate or whole-space blow-up claim is contradicted by this lemma.
