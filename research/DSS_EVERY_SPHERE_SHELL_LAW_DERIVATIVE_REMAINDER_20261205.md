# Derivative control of the DSS every-sphere energy remainder

**Date:** 2026-12-05
**Scope:** Prove the \(O(R^{-2})\) derivative bound for the phase-averaged local-energy boundary remainder, and hence the every-sphere shell law.
**Dependency:** The pressure gauge and decay lemma in DSS_PRESSURE_GAUGE_ELIMINATION_FROM_PROFILE_DECAY_20261205.md.

## 1. Phase-averaged energy identity

Let \(P\) be a full DSS period. For a profile periodic up to an orthogonal isometry, integrals over \(B_R\) and \(\partial B_R\) are invariant under the isometry, so the corresponding scalar quantities are \(P\)-periodic. Define
\[
\bar E(R)=\frac1P\int_0^P\int_{B_R}|W|^2\,dy\,ds,\qquad
\bar G(R)=\frac1P\int_0^P\int_{B_R}|\nabla W|^2\,dy\,ds,
\]
and
\[
\bar S(R)=\bar E'(R)
=\frac1P\int_0^P\int_{\partial B_R}|W|^2\,dS\,ds,\qquad
\bar T(R)=\bar G'(R)
=\frac1P\int_0^P\int_{\partial B_R}|\nabla W|^2\,dS\,ds.
\]

Multiplying the profile equation by \(W\), integrating over \(B_R\), and averaging over one period removes the time derivative. With
\[
\Phi_{\rm nl}(s,R)=\int_{\partial B_R}|W|^2W\cdot n\,dS,
\]
\[
\Phi_p(s,R)=\int_{\partial B_R}q\,W\cdot n\,dS,\qquad
\Phi_\nu(s,R)=\int_{\partial B_R}W\cdot\partial_nW\,dS,
\]
the resulting identity is
\[
\bar E(R)-4\nu\bar G(R)
=R\bar S(R)+\bar{\mathcal R}(R),
\]
where
\[
\bar{\mathcal R}(R)
=\frac1P\int_0^P
\left(2\Phi_{\rm nl}+4\Phi_p-4\nu\Phi_\nu\right)(s,R)\,ds.
\]
This is the corrected sign and coefficient convention used by the zero-trace global-energy argument.

## 2. Radial derivative of each boundary flux

The profile bounds and Remark 1.2 give, uniformly in \(s\) and \(\theta\),
\[
|W(R\theta)|\leq CR^{-1},\quad
|\nabla W(R\theta)|\leq CR^{-2},\quad
|\nabla^2W(R\theta)|\leq CR^{-3}.
\]
The pressure-gauge lemma gives
\[
|q(R\theta)-c(s)|\leq CR^{-2},\qquad
|\nabla q(R\theta)|\leq CR^{-3}.
\]
The \(c(s)\) term contributes zero to \(\Phi_p\), because
\[
\int_{\partial B_R}W\cdot n\,dS=0.
\]

Write each flux as
\[
\Phi(R)=R^2\int_{\mathbb S^2}f(R,\theta)\,d\theta.
\]
For the nonlinear flux,
\[
f_{\rm nl}=|W|^2W\cdot\theta,\qquad
|f_{\rm nl}|\leq CR^{-3},\quad
|\partial_Rf_{\rm nl}|\leq CR^{-4}.
\]
For the pressure flux,
\[
f_p=(q-c(s))W\cdot\theta,\qquad
|f_p|\leq CR^{-3},\quad
|\partial_Rf_p|
\leq |\nabla q||W|+|q-c(s)||\nabla W|
\leq CR^{-4}.
\]
For the viscous flux,
\[
f_\nu=W\cdot\partial_RW,\qquad
|f_\nu|\leq CR^{-3},\quad
|\partial_Rf_\nu|
\leq |\partial_RW|^2+|W||\partial_R^2W|
\leq CR^{-4}.
\]
Thus, for each flux and uniformly in \(s\),
\[
|\Phi'(R)|
\leq 2R\int_{\mathbb S^2}|f|\,d\theta
+R^2\int_{\mathbb S^2}|\partial_Rf|\,d\theta
\leq CR^{-2}.
\]
Averaging in \(s\) preserves this bound:
\[
\boxed{|\bar{\mathcal R}'(R)|\leq CR^{-2}.}
\]

## 3. Every-sphere shell law

The gradient tail gives
\[
0\leq\bar T(R)
=\frac1P\int_0^P\int_{\partial B_R}|\nabla W|^2\,dS\,ds
\leq CR^2R^{-4}=CR^{-2}.
\]
Differentiate the phase-averaged energy identity:
\[
\bar E'(R)-4\nu\bar G'(R)
=\bar S(R)+R\bar S'(R)+\bar{\mathcal R}'(R).
\]
Since \(\bar E'=\bar S\) and \(\bar G'=\bar T\), cancellation yields
\[
R\bar S'(R)=-4\nu\bar T(R)-\bar{\mathcal R}'(R).
\]
Consequently,
\[
|\bar S'(R)|\leq CR^{-3}.
\]
This is an explicit derivative estimate, not an inference obtained by differentiating an undifferentiated big-O remainder.

Because \(R^{-3}\) is integrable at infinity, \(\bar S(R)\) has a finite limit
\[
L=\lim_{R\to\infty}\bar S(R)\geq0.
\]
Moreover,
\[
|\bar S(R)-L|
\leq\int_R^\infty Cr^{-3}\,dr
\leq CR^{-2}.
\]
Therefore
\[
\boxed{\bar S(R)=L+O(R^{-2}).}
\]

In particular, on the zero-trace branch \(L=0\),
\[
\boxed{\bar S(R)=O(R^{-2}),}
\]
which is the shell-average decay required by DSS_ZERO_TRACE_GLOBAL_ENERGY_ODE.md.

## 4. Why the pressure derivative matters

The pressure contribution to the remainder has size \(O(R^{-1})\), but that alone does not justify differentiating it. The shell law needs \(\bar{\mathcal R}'(R)=O(R^{-2})\). This follows only after controlling the radial derivative of the pressure integrand. The pressure-gauge elimination lemma supplies both
\[
q-c(s)=O(R^{-2}),\qquad \nabla q=O(R^{-3}),
\]
and therefore closes precisely this pressure term.

## 5. Scope and remaining dependencies

This argument assumes the smooth DSS profile and uniform derivative tails in the manuscript, the phase-averaged local-energy identity, and the pressure-gauge lemma cited above. It proves the every-sphere shell law, but does not by itself prove \(L=0\), the global-energy ODE, the \(L^3\) continuation contradiction, existence of the DSS profile, or the full blow-up theorem.

