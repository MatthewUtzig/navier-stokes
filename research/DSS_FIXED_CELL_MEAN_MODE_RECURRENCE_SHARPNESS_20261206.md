# Sharpness of the fixed-cell recurrence defect: constant mean mode

**Date:** 2026-12-06  
**Status:** exact equality example for the fixed-cell recurrence lemma; not a physical blow-up profile.

## Claim

The drift-only lower bound
\[
D_R(s,T)\geq(1-e^{-T/2})\|q(s)\|_2
\]
is sharp on the full fixed-cell divergence-free class. It cannot be improved uniformly without excluding the spatially constant mode.

## Equality example

On the unit torus, take
\[
q(s,x)=m_0e^{-s/2},
\]
where $m_0\in\mathbb R^3$ is nonzero. This field is divergence-free and spatially constant. The nonlinear, pressure-gradient, and Laplacian terms all vanish, while
\[
q_s+\tfrac12q=0.
\]
It therefore solves the fixed-cell equation
\[
q_s+\tfrac12q+\ell(s)^{-1}(q\cdot\nabla)q
=-\ell(s)^{-1}\nabla\pi+\nu\ell(s)^{-2}\Delta q
\]
for every $L,\nu>0$ and $\ell(s)=Le^{s/2}$.

Choose a lattice-preserving orthogonal map $R$ with $Rm_0=m_0$ (in particular, $R=I$). Then
\[
D_R(s,T)
=\|q(s+T)-Rq(s)\|_2
=(1-e^{-T/2})|m_0|e^{-s/2}
=(1-e^{-T/2})\|q(s)\|_2.
\]
Equality holds for every $s$ and $T>0$.

## Consequence

The mean/fluctuation sharpening in the companion result is genuinely mode-selective:
- the constant mean mode has exactly the drift-only defect;
- every nonzero mean-zero fluctuation has the strictly stronger Poincaré-enhanced defect when $\nu>0$.

Thus the mean-zero hypothesis is not cosmetic. Any theorem claiming a strictly improved coefficient for arbitrary torus fields must either remove the constant mode or account for its exact equality case.

## Proof boundary

This is a fixed-cell model example. It does not imply that a physical periodic Navier–Stokes solution induces this fixed-cell equation, and it does not provide a blow-up solution.
