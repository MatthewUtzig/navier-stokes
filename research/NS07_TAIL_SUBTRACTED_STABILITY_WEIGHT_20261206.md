# Tail-subtracted similarity norm: optional residual decomposition for positive-trace DSS profiles

**Task:** NS-07-S5 (tail subtraction / modulation-adapted stability)  
**Date:** 2026-12-06  
**Status:** conditional norm-design lemma and explicit missing asymptotic hypothesis. No positive decay rate is currently established for the DSS trace.

## 1. The conflict to resolve

For a profile with \(|W(s,y)|\lesssim |y|^{-1}\), a polynomial weight
\[
\rho_\beta(y)=(1+|y|^2)^{-\beta}
\]
has finite weighted kinetic energy only for \(\beta>1/2\). But the similarity-drift energy coefficient tends to
\[
a_\beta(\infty)=\frac{2\beta-1}{4}>0.
\]
Thus the direct weighted-energy method cannot simultaneously include the full \(r^{-1}\) tail and obtain negative drift energy at infinity.

## 2. Conditional tail decomposition

Suppose one can construct a divergence-free leading-tail corrector \(T(s,y)\) such that
\[
W=T+\mathcal R
\]
and, uniformly in phase for \(r\ge R_0\),
\[
|\mathcal R(s,y)|\le C r^{-1-\delta},\qquad
|\nabla\mathcal R(s,y)|\le C r^{-2-\delta}
\tag{2.1}
\]
for some \(\delta>0\). The corrector should carry the leading \(r^{-1}\) asymptotic trace, rather than being an arbitrary subtraction.

For a homogeneous leading term \(T(s,r\theta)=r^{-1}A(s,\theta)\), the divergence-free constraint is
\[
A_r(s,\theta)+\operatorname{div}_{\mathbb S^2}A_{\tan}(s,\theta)=0.
\tag{2.2}
\]
A cutoff of \(T\) is not automatically solenoidal; a Bogovskii correction on its cutoff annulus is needed, as in NS-07-S2.

## 3. A weight interval with both integrability and negative drift

For the residual \(\mathcal R\), the weighted kinetic-energy tail obeys
\[
\begin{aligned}
\int_{|y|\ge R_0}\rho_\beta|\mathcal R|^2\,dy
&\le C\int_{R_0}^\infty
r^{-2\beta}r^{-2-2\delta}r^2\,dr\\
&=C\int_{R_0}^\infty r^{-2\beta-2\delta}\,dr.
\end{aligned}
\]
It is finite exactly when
\[
\beta>\frac12-\delta.
\tag{3.1}
\]
The same calculation with the gradient bound gives an even better tail for \(\nabla\mathcal R\).

The weight remains \(A_2\) when \(-3/2<\beta<3/2\), and its similarity-drift coefficient is still
\[
a_\beta(r)=-\frac14+\frac{\beta}{2}\frac{r^2}{1+r^2}.
\]
Choose
\[
\boxed{
\max\!\left(\frac12,\frac12-\delta\right)<\beta<\frac32.
}
\tag{3.2}
\]
This interval is nonempty for every \(\delta>0\). Then:
- \(\rho_\beta|\mathcal R|^2\) is integrable at infinity;
- \(\rho_\beta\) is an \(A_2\) weight, so the weighted pressure estimate remains available;
- the asymptotic similarity-drift coefficient is strictly positive and therefore dissipative in the energy identity:
\[
a_\beta(\infty)=\frac{2\beta-1}{4}>0.
\]

For example, if \(0<\delta<1\), choosing \(\beta=1/2-\delta/2\) gives residual energy decay \(r^{-1-\delta}\) in the radial integrand and drift coefficient \(-\delta/4\).

## 4. What must be proved to use this route

The positive trace law
\[
\int_0^P\int_{\mathbb S^2}|rW(s,r\theta)|^2\,d\theta\,ds\to L>0
\]
does **not** imply (2.1). The existing \(r^{-1}\) and \(r^{-2}\) envelopes only bound the rescaled trace; they do not provide convergence to a leading angular-phase field at any positive algebraic rate.

A usable proof therefore needs all of the following:

1. **Trace extraction:** establish a meaningful angular-phase limit \(A(s,\theta)\), at least along the relevant DSS sequence.
2. **Rate:** prove a quantitative remainder estimate with some \(\delta>0\), not merely subsequential weak convergence.
3. **Solenoidal corrector:** extend the leading trace to a divergence-free \(T\), then construct compactly supported solenoidal \(T_R\) with controlled Bogovskii corrections.
4. **Equation defect:** show that the leading corrector solves the asymptotic transport-drift equation closely enough that the residual equation has an integrable forcing term.
5. **Matched comparison:** compare \(W-T\) with \(u_R-T_R\), so the difference does not retain the nonintegrable \(r^{-1}\) tail outside the cutoff.
6. **Nonlinear stability:** close the weighted residual energy estimate with the negative drift term and the pressure/nonlinear errors, uniformly up to the candidate singular time.

Without these steps, choosing \(\beta<1/2\) for the full profile is invalid: the full \(r^{-1}\) tail is not in that weighted \(L^2\) space.

## 5. Why this is a useful next target

This identifies a concrete way to reconcile the positive-trace obstruction with finite-energy gluing: do not put the entire global DSS tail into the perturbation norm. Isolate its leading \(r^{-1}\) component, and measure only the faster-decaying residual in a weight whose similarity drift is dissipative at infinity.

It is a conditional design principle, not a completed stability theorem. The key new analytic target is a positive-rate asymptotic expansion of the DSS profile at spatial infinity. No such rate is currently established.

## 6. Evidence boundary

The weight interval and drift coefficient follow by direct integration and the \(A_2\) power-weight criterion. The existence of \(A\), the rate \(\delta>0\), the solenoidal leading corrector, and the residual nonlinear stability estimate are open. No profile construction, external certificate verification, finite-energy blow-up theorem, or P=NP implication is claimed.
