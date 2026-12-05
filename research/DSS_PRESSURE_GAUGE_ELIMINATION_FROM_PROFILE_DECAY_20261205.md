# Elimination of nonconstant harmonic pressure gauges from DSS profile decay

**Date:** 2026-12-05
**Scope:** Derive the canonical whole-space pressure gauge directly from the smooth profile equation and its uniform spatial decay.
**Status:** Conditional analytic lemma; this closes the pressure-normalization assumption used by the zero-trace global-energy route, but does not by itself prove blow-up or exclude zero trace.

## 1. Hypotheses and claim

Let \((W,q)\) be a smooth solution of the profile equation
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\nu\Delta W,\qquad
\nabla\cdot W=0,
\]
on \(\mathbb R_s\times\mathbb R^3_y\). Assume the uniform profile bounds from the manuscript:
\[
|W(s,y)|\leq C(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\leq C(1+|y|)^{-2},
\]
and the smoothness/derivative decay supplied by Remark 1.2, in particular
\[
|\Delta W(s,y)|\leq C(1+|y|)^{-3}.
\]
All constants are uniform in \(s\).

Let \(N(y)=(4\pi|y|)^{-1}\), so that \(-\Delta N=\delta_0\), and define the decaying pressure
\[
q_c(s,\cdot)=\partial_i\partial_jN*(W_iW_j)(s,\cdot).
\]
Then
\[
\Delta q_c=-\partial_i\partial_j(W_iW_j)=\Delta q.
\]
The claim is
\[
\boxed{q(s,y)=q_c(s,y)+c(s)}
\]
for a scalar function \(c(s)\). In particular, the profile equation itself excludes every nonconstant harmonic pressure addition. No separate pressure-gauge hypothesis or relative-periodicity assumption is needed.

## 2. Decay of the canonical pressure

Set
\[
F_i=\partial_j(W_iW_j)=W_j\partial_jW_i.
\]
The second identity uses \(\nabla\cdot W=0\). Thus \(|F(s,y)|\leq C(1+|y|)^{-3}\), and integration by parts gives
\[
q_c=\partial_iN*F_i.
\]
The kernel \(K_i=\partial_iN\) satisfies
\[
|K(z)|\leq C|z|^{-2},\qquad
|\nabla K(z)|\leq C|z|^{-3}.
\]

A key cancellation is the bounded centered-ball moment:
\[
\left|\int_{B_a}F_i\,dy\right|
=\left|\int_{\partial B_a}W_i(W\cdot n)\,dS\right|
\leq C,\qquad a\geq1.
\]
Indeed, \(|W|^2\leq Ca^{-2}\) on \(\partial B_a\), whose area is \(4\pi a^2\).

Fix \(|x|=R\geq2\) and split the convolution into four regions.

1. **Inner ball \(|y|\leq R/2\).** Expand
   \[
   K(x-y)=K(x)+O(|y|R^{-3}).
   \]
   The constant term is \(O(R^{-2})\) by the bounded moment. The remainder is bounded by
   \[
   CR^{-3}\int_{|y|\leq R/2}|y||F(y)|\,dy
   \leq CR^{-3}\int_0^{R/2}\frac{r^3}{(1+r)^3}\,dr
   \leq CR^{-2}.
   \]

2. **Kernel-near region \(|x-y|<R/2\).** Here \(|y|\geq R/2\), so \(|F(y)|\leq CR^{-3}\). Since
   \[
   \int_{|z|<R/2}|z|^{-2}\,dz\leq CR,
   \]
   this contribution is \(O(R^{-2})\).

3. **Middle region \(R/2<|y|\leq2R\), \(|x-y|\geq R/2\).** Both factors are pointwise controlled by \(CR^{-3}\) and \(CR^{-2}\), respectively, and the region has volume \(O(R^3)\). The contribution is \(O(R^{-2})\).

4. **Far region \(|y|>2R\).** Here \(|x-y|\geq|y|/2\), so the contribution is bounded by
   \[
   C\int_{2R}^{\infty}r^{-2}r^{-3}r^2\,dr
   \leq CR^{-2}.
   \]

Therefore
\[
\boxed{|q_c(s,x)|\leq C(1+|x|)^{-2}}
\]
uniformly in \(s\).

## 3. Gradient decay of the canonical pressure

The pressure Poisson equation and incompressibility give
\[
\Delta q_c
=-\partial_iF_i
=-\partial_iW_j\,\partial_jW_i.
\]
Consequently,
\[
|\Delta q_c(s,y)|\leq C(1+|y|)^{-4}.
\]

For \(|x|=R\geq2\), apply the standard interior gradient estimate to \(q_c\) on \(B_{R/4}(x)\):
\[
|\nabla q_c(s,x)|
\leq C\left(
R^{-1}\|q_c(s)\|_{L^\infty(B_{R/4}(x))}
+R\|\Delta q_c(s)\|_{L^\infty(B_{R/4}(x))}
\right).
\]
Every point of this ball has radius comparable to \(R\). The pressure and Poisson bounds therefore yield
\[
\boxed{|\nabla q_c(s,x)|\leq C(1+|x|)^{-3}.}
\]

This step uses only the first-derivative tail of \(W\): the identity
\(\partial_iF_i=\partial_iW_j\,\partial_jW_i\) removes second derivatives from the pressure source.

## 4. Elimination of the harmonic pressure

Let \(h=q-q_c\). Since \(q\) and \(q_c\) solve the same Poisson equation,
\[
\Delta_y h(s,\cdot)=0
\]
for every \(s\).

Subtract the canonical pressure from the profile equation:
\[
\partial_sW+\nabla h=G,
\]
where
\[
G=-\frac12W-\frac12(y\cdot\nabla)W
 -(W\cdot\nabla)W+\nu\Delta W-\nabla q_c.
\]
The profile, Laplacian and pressure-gradient bounds show
\[
|G(s,y)|\leq C(1+|y|)^{-1}
\]
uniformly in \(s\).

For any finite interval \(a<b\), define
\[
H_{a,b}(y)=\int_a^b h(s,y)\,ds.
\]
It is harmonic in \(y\). Integrating the profile equation in \(s\) gives
\[
\nabla H_{a,b}(y)
=\int_a^bG(s,y)\,ds-\big(W(b,y)-W(a,y)\big).
\]
The uniform \(W=O(|y|^{-1})\) and \(G=O(|y|^{-1})\) bounds imply
\[
|\nabla H_{a,b}(y)|\leq C_{a,b}|y|^{-1}
\quad\text{as }|y|\to\infty.
\]
Each component of \(\nabla H_{a,b}\) is an entire harmonic function, bounded and tending to zero at infinity. Liouville's theorem gives
\[
\nabla H_{a,b}\equiv0.
\]
This holds for every finite interval \([a,b]\). Differentiating with respect to \(b\), using smoothness in \(s\), yields
\[
\nabla h(b,y)=0
\]
for every \(b,y\). Hence \(h(s,y)=c(s)\), proving the claim.

## 5. Consequences for the zero-trace energy route

The profile pressure is necessarily the decaying Leray/Riesz pressure up to a time-only gauge:
\[
q(s,y)-c(s)=q_c(s,y),\qquad
|q(s,y)-c(s)|\leq C(1+|y|)^{-2}.
\]
Thus the canonical-pressure condition used in
DSS_ZERO_TRACE_GLOBAL_ENERGY_ODE.md is derived from the profile equation and its uniform tails, rather than being an independent assumption.

The local-energy pressure flux is gauge-invariant:
\[
\int_{\partial B_R}c(s)\,W\cdot n\,dS
=c(s)\int_{\partial B_R}W\cdot n\,dS=0
\]
by incompressibility. The phase-resolved shell-flux identity therefore uses the same pressure flux for every admissible pressure representative.

## 6. Assumptions and limitations

- The argument requires a smooth profile pressure solving the stated profile equation and uniform-in-\(s\) bounds on \(W\), \(\nabla W\), and \(\Delta W\).
- It does not require \(W\) to be periodic in \(s\), nor does it require the zero-trace hypothesis.
- It does not require an a priori canonical pressure gauge.
- It does not prove the zero-trace energy identity, the \(L^3\) continuation step, existence of the DSS profile, or the Navier–Stokes blow-up theorem.

**Research conclusion:** the nonconstant harmonic-pressure ambiguity can be eliminated directly. This closes the pressure-normalization gate in the zero-trace global-energy argument, subject to the other independent hypotheses of that argument.

