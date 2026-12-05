# Similarity-time consistency audit for the zero-trace ESS route

**Date:** 2026-12-05

**Status:** exact chain-rule and local-energy coefficient audit. This is a correction to the time-coordinate convention in the open zero-trace ESS contribution; it is not a new profile-existence or blow-up theorem.

## 1. General similarity-time parameter

Set \(\tau=T-t>0\), \(y=x/\sqrt{\tau}\), and
\[
u(t,x)=\tau^{-1/2}W(s,y),\qquad p(t,x)=\tau^{-1}q(s,y),
\qquad s=-a\log\tau,\quad a>0.
\]
At fixed physical \(x\),
\[
\frac{ds}{dt}=\frac{a}{\tau},\qquad
\frac{dy}{dt}=\frac{y}{2\tau}.
\]
Consequently
\[
\partial_tu=\tau^{-3/2}
\left(a\,\partial_sW+\frac12W+\frac12(y\cdot\nabla)W\right).
\]
The unforced profile equation is therefore
\[
a\,\partial_sW+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W-\nu\Delta W+\nabla q=0,
\qquad \nabla\cdot W=0. \tag{1}
\]
The repository's \`SIMILARITY_PROFILE_EQUATION_AUDIT.md\` and
\`CUTOFF_PROFILE_ENERGY_IDENTITY.md\` use \(a=1\), i.e. \(s=-\log\tau\).

## 2. The local energy identity fixes the same coefficient

For
\[
E_R(s)=\int_{B_R}|W|^2,\quad
G_R(s)=\int_{B_R}|\nabla W|^2,\quad
S_R(s)=\int_{\partial B_R}|W|^2,
\]
and boundary fluxes
\[
\Phi_{\rm nl}=\int_{\partial B_R}|W|^2W\cdot n,\quad
\Phi_p=\int_{\partial B_R}qW\cdot n,\quad
\Phi_\nu=\int_{\partial B_R}W\cdot\partial_nW,
\]
pairing (1) with \(W\), integrating over \(B_R\), and multiplying by four gives
\[
\boxed{
2a\,E_R'(s)-E_R(s)+R S_R(s)
+2\Phi_{\rm nl}+4\Phi_p-4\nu\Phi_\nu+4\nu G_R(s)=0.
} \tag{2}
\]
In particular, the coefficient of \(E_R'\) is \(2a\), not a convention-free constant.

After phase averaging and the zero-trace limit, the corresponding whole-space ODE is
\[
2a\,E_\infty'(s)-E_\infty(s)+4\nu G_\infty(s)=0. \tag{3}
\]
Its periodic solution is
\[
E_\infty(s)=\frac{2\nu}{a}
\int_0^\infty e^{-r/(2a)}G_\infty(s+r)\,dr.
\]
If \(0\leq G_\infty\leq M\), then \(0\leq E_\infty\leq4\nu M\), independently of the positive time-rescaling parameter \(a\).

## 3. Exact mismatch and correction

The open PR [#491](https://github.com/MatthewUtzig/navier-stokes/pull/491), as inspected on 2026-12-05, uses the local energy identity with \(2E_R'\) in its whole-space ODE argument, which corresponds to \(a=1\). Its physical reconstruction section instead states \(s=-\tfrac12\log\tau\), which corresponds to \(a=\tfrac12\).

There are two consistent repairs:

1. **Preferred repository convention:** change the physical reconstruction to \(s=-\log\tau\). Then (1) and (2) have the existing coefficients, and the periodic energy formula is
   \[
   E_\infty(s)=2\nu\int_0^\infty e^{-r/2}G_\infty(s+r)\,dr.
   \]
2. **Retain half-log time:** use \(a=\tfrac12\) throughout. The coefficient in (2) becomes \(E_R'\), and (3) becomes
   \[
   E_\infty'-E_\infty+4\nu G_\infty=0,\qquad
   E_\infty(s)=4\nu\int_0^\infty e^{-r}G_\infty(s+r)\,dr.
   \]

Both conventions give the same bound \(E_\infty\leq4\nu M\). Thus the zero-trace-to-\(L^3\)-to-ESS strategy is unchanged once the convention is made consistent. The mismatch is a real derivation/documentation defect, but it does not by itself refute the conditional zero-trace conclusion.

## 4. What is invariant under this correction

For every \(a>0\), the spatial similarity scaling remains
\[
\|u(t)\|_p^p=\tau^{(3-p)/2}\|W(s)\|_p^p,\qquad
\|\nabla u(t)\|_2^2=\tau^{-1/2}\|\nabla W(s)\|_2^2.
\]
In particular, \(L^3\) remains critical and the gradient \(L^2\) norm retains the \(\tau^{-1/4}\) scaling. Only the parameterization and period of similarity time change.

## 5. Validation boundary

The companion checker verifies the exact rational time-derivative coefficient, the two corresponding periodic ODE kernels, their common \(4\nu M\) bound, and the invariant spatial scaling exponents. It does not verify the pressure/shell estimates, the passage to the whole-space ODE, suitability, the ESS theorem, or existence of the profile. The zero-trace result remains conditional on those separate analytic and manuscript hypotheses.

## 6. Source-PR provenance correction

The two companion files
\`DSS_PRESSURE_GAUGE_ELIMINATION_FROM_PROFILE_DECAY_20261205.md\` and
\`DSS_EVERY_SPHERE_SHELL_LAW_DERIVATIVE_REMAINDER_20261205.md\` were both
introduced by merged PR [#480](https://github.com/MatthewUtzig/navier-stokes/pull/480),
merge commit \`f88398f92d1aff5b4f0ac8aee800e9256b9a6641\`. PR #472 is titled
“Add all-order odd-parity DSS coefficient recursion”; it is not the source
of those two companion lemmas. The provenance sentence in PR #491 should
therefore cite #480. This is a traceability correction, separate from the
time-coordinate defect.
