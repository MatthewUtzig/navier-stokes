# Fixed-cell DSS recurrence defect: corrected and sharpened rational bounds

**Date:** 2026-12-06  
**Status:** exact analytic inequalities and rational regression; conditional PDE lemma only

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

## Rational hierarchy

Let \(x=T/2>0\) and \(S_n(x)=\sum_{k=0}^n x^k/k!\). Positivity of the exponential series gives \(e^x\ge S_n(x)>0\), hence

\[
e^{-x}\le S_n(x)^{-1},\qquad 1-e^{-x}\ge 1-S_n(x)^{-1}.
\]

For any \(L^2\)-isometric orthogonal torus symmetry \(R\), reverse triangle inequality therefore yields

\[
\|q(s+T)-Rq(s,R^{-1}\cdot)\|_2\ge\left(1-\frac1{S_n(T/2)}\right)\|q(s)\|_2.
\]

Since \(S_n(x)\) strictly increases with \(n\) for \(x>0\), these rational lower bounds strictly improve with Taylor degree. Degree one recovers \(T/(T+2)\). Degree four gives

\[
\boxed{\frac{192T+48T^2+8T^3+T^4}{384+192T+48T^2+8T^3+T^4}}.
\]

All coefficients and evaluations are rational when \(T\) is rational. No floating-point exponential is needed.

## Regression defect corrected

A prior auxiliary checker used \(1/(1+T)\) as an upper bound for \(e^{-T/2}\). This is false in general: at \(T=1\), the proposed upper bound is \(1/2\), while \(e^{-1/2}>1/2\) by \(e^{-x}>1-x\) for \(x>0\). The PDE energy identity and first-degree \(T/(T+2)\) recurrence-defect formula remain correct; that regression assertion was overly strong.

The replacement exact-rational checker is research/check_fixed_cell_dss_recurrence_bound.py. It verifies the hierarchy through degree eight, the degree-four closed form, strict improvement over the first-degree bound, and the symbolic counterexample to the former envelope.

## Scope boundary

This is a conditional fixed-cell torus identity. It does **not** establish that a whole-space backward discretely self-similar profile, moving similarity lattice, or physical blow-up solution induces this exact fixed-cell equation or recurrence. It does not prove blow-up or global regularity. Any application to a candidate DSS construction must first verify domain identification, period/rotation action, regularity, pressure and boundary/defect terms.
