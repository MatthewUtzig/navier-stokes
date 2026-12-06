# Energy-class pressure-gauge Liouville lemma for 3D DSS profiles

**Date:** 2026-12-06  
**Status:** Conditional distributional theorem under global homogeneous Sobolev control. No pointwise spatial decay or Hessian decay is assumed. Not a blow-up theorem.

## 1. Theorem

Let I be a bounded open interval, \(\nu>0\), and let W be divergence-free on \(I\times\mathbb R^3\). Suppose
\[
W\in L^2(I;\dot H^1(\mathbb R^3))
\]
and, in distributions,
\[
\partial_s W+aW+b(y\cdot\nabla)W-\nu\Delta W
+\operatorname{div}(W\otimes W)+\nabla q=0,
\tag{1}
\]
where a,b are fixed real constants. Define the canonical pressure
\[
q_0=R_iR_j(W_iW_j),\qquad
-\Delta q_0=\partial_i\partial_j(W_iW_j),
\tag{2}
\]
with the standard Riesz-transform convention.

Then
\[
\boxed{\nabla_y(q-q_0)=0}
\tag{3}
\]
as a distribution on \(I\times\mathbb R^3\). Thus the pressure ambiguity is a function of similarity time alone.

The result requires no pointwise algebraic decay of W, no pointwise decay of \(\nabla W\) or \(D^2W\), and no a priori pressure gauge at infinity.

## 2. Function-space facts

By the homogeneous Sobolev inequality in three dimensions,
\[
\|W(s)\|_6\le C\|\nabla W(s)\|_2.
\]
Thus \(W\in L^2_sL^6_y\), \(\nabla W\in L^2_sL^2_y\), and
\[
F=W\otimes W\in L^1_sL^3_y,
\qquad
\nabla F\in L^1_sL^{3/2}_y,
\]
because
\[
\|\nabla F(s)\|_{3/2}
\le C\|W(s)\|_6\|\nabla W(s)\|_2.
\]
Riesz transforms are bounded on L^p for 1<p<infinity. Hence
\[
q_0\in L^1_sL^3_y,
\qquad
\nabla q_0=R_iR_j\nabla F_{ij}
\in L^1_sL^{3/2}_y.
\tag{4}
\]
Taking divergence of (1), using div W=0 and div(y·∇W)=0, shows that h=q-q0 is harmonic in y distributionally.

## 3. Radial averaging proof

Fix \(y_0\in\mathbb R^3\), choose nonnegative radial \(\eta\in C_c^\infty(B_1)\) with integral one, and put
\[
\eta_R(y)=R^{-3}\eta((y-y_0)/R).
\]
For any smooth compactly supported time test \(\phi\), the time-averaged harmonic distribution
\[
H_\phi(y)=\int_I\phi(s)h(s,y)\,ds
\]
is harmonic. The mean-value property for radial averages gives
\[
\int_I\phi(s)\int\eta_R(y)\nabla h(s,y)\,dy\,ds
=\nabla H_\phi(y_0).
\tag{5}
\]

Rearrange (1):
\[
\nabla h=-\partial_sW-aW-b(y\cdot\nabla)W
+\nu\Delta W-\operatorname{div}F-\nabla q_0.
\]
Each term on the right has a vanishing radial-average bound as R tends to infinity.

### Time derivative and zeroth order

Move \(\partial_s\) onto \(\phi\). Hölder gives
\[
\left|\int\phi'(s)\int\eta_R W\right|
\le C R^{-1/2}\|\phi'\|_2\|W\|_{L^2_sL^6_y},
\]
because \(\|\eta_R\|_{6/5}=O(R^{-1/2})\). The aW term has the same rate.

### Similarity drift

\[
\left|\int\phi(s)\int\eta_R(y)(y\cdot\nabla)W\,dy\,ds\right|
\le C R^{-1/2}\|\phi\|_2\|\nabla W\|_{L^2_sL^2_y},
\]
since \(\|y\eta_R\|_2=O(R^{-1/2})\) for fixed y0.

### Viscosity

Move the Laplacian onto the test kernel:
\[
\left|\int\phi\int W\Delta\eta_R\right|
\le C R^{-5/2}\|\phi\|_2\|W\|_{L^2_sL^6_y},
\]
using \(\|\Delta\eta_R\|_{6/5}=O(R^{-5/2})\).

### Nonlinearity

Use divergence form and \(F\in L^1_sL^3_y\):
\[
\left|\int\phi\int F:\nabla\eta_R\right|
\le C R^{-2}\|\phi\|_\infty\|F\|_{L^1_sL^3_y},
\]
because \(\|\nabla\eta_R\|_{3/2}=O(R^{-2})\).

### Canonical pressure

By (4) and \(\|\eta_R\|_3=O(R^{-2})\),
\[
\left|\int\phi\int\eta_R\nabla q_0\right|
\le C R^{-2}\|\phi\|_\infty
\|\nabla q_0\|_{L^1_sL^{3/2}_y}.
\]

All five bounds tend to zero. Equation (5) therefore implies \(\nabla H_\phi(y_0)=0\). Since \(\phi\) and \(y_0\) are arbitrary, (3) follows.

## 4. Why this is useful

The previous algebraic-decay pressure-gauge lemmas required weighted pointwise envelopes and local Hölder control to force the radial average of \(\nabla q_0\) to vanish. Here the global energy-class condition \(W\in L^2_s\dot H^1_y\) supplies the needed integrability directly through Sobolev embedding and L^p boundedness of Riesz transforms.

For a candidate weak-DSS profile, this offers a simpler pressure-normalization route if the profile equation and this global homogeneous Sobolev bound are available. It does not prove those hypotheses from a hypothetical singular Navier--Stokes solution.

## 5. Exact scaling receipts

In dimension three, the normalized test functions obey
\[
\|\eta_R\|_{6/5}=R^{-1/2}\|\eta\|_{6/5},\quad
\|y\eta_R\|_2=O(R^{-1/2}),\quad
\|\Delta\eta_R\|_{6/5}=R^{-5/2}\|\Delta\eta\|_{6/5},
\]
\[
\|\nabla\eta_R\|_{3/2}=R^{-2}\|\nabla\eta\|_{3/2},\qquad
\|\eta_R\|_3=R^{-2}\|\eta\|_3.
\]
These exponents are the reason the proof closes without pointwise decay. The checker accompanying this note verifies the scaling exponents and Hölder conjugacies exactly.

## 6. Claim boundary

The theorem fixes only the spatial pressure gauge, conditional on (1) and \(W\in L^2(I;\dot H^1)\). It does not construct a nonzero weak-DSS profile, prove compactness or uniqueness of such a profile, establish profile-to-solution stability, produce smooth finite-energy initial data whose evolution tracks it, or prove finite-time blow-up. It is not a counterexample to global regularity.

No PDE simulation, numerical certificate, or Lean proof is claimed. P=NP has no demonstrated bearing on this functional-analytic pressure normalization.
