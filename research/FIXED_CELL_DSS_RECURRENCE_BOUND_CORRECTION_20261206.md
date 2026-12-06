# Correction: fixed-cell DSS recurrence envelope

**Date:** 2026-12-06  
**Status:** exact correction to an auxiliary rational regression; conditional PDE lemma only

## Energy identity

For a sufficiently smooth divergence-free solution on the fixed unit torus,

\[
q_s+\tfrac12q+\ell(s)^{-1}(q\cdot\nabla)q=-\ell(s)^{-1}\nabla\pi+\nu\ell(s)^{-2}\Delta q,\quad \ell(s)=Le^{s/2},
\]

periodic integration by parts gives

\[
\frac{d}{ds}\|q(s)\|_2^2+\|q(s)\|_2^2=-2\nu\ell(s)^{-2}\|\nabla q(s)\|_2^2\le0.
\]

Thus \(\|q(s+T)\|_2\le e^{-T/2}\|q(s)\|_2\).

## Correct rational envelope

For \(T>0\), \(e^{T/2}\ge1+T/2\), hence

\[
e^{-T/2}\le\frac{1}{1+T/2}.
\]

For any \(L^2\)-isometric orthogonal torus symmetry \(R\), reverse triangle inequality gives

\[
\|q(s+T)-Rq(s,R^{-1}\cdot)\|_2\ge(1-e^{-T/2})\|q(s)\|_2\ge\frac{T}{T+2}\|q(s)\|_2.
\]

## Regression defect corrected

A prior auxiliary checker used \(1/(1+T)\) as an upper bound for \(e^{-T/2}\). This is false in general. At \(T=1\), the proposed upper bound is \(1/2\), while \(e^{-1/2}>1/2\), since \(e^{-x}>1-x\) for every \(x>0\). The PDE energy identity and the separate \(T/(T+2)\) recurrence-defect formula remain correct; the regression assertion was overly strong.

The replacement exact-rational checker is research/check_fixed_cell_dss_recurrence_bound.py. It checks the valid rational envelope and defect coefficient and records the T=1 counterexample symbolically without evaluating exponentials numerically.

## Scope boundary

This is a conditional fixed-cell torus identity. It does **not** establish that a whole-space backward discretely self-similar profile, moving similarity lattice, or physical blow-up solution induces this exact fixed-cell equation or recurrence. It does not prove blow-up or global regularity. Any application to a candidate DSS construction must first verify the domain identification, period/rotation action, regularity, pressure and boundary/defect terms.
