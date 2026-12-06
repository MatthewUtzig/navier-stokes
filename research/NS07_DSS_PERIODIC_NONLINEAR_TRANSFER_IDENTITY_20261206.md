# Corrected period-averaged nonlinear energy-transfer identity for backward DSS profiles

**Task:** NS-07-S10 (correction to NS-07-S9 / PR #818)
**Date:** 2026-12-06
**Evidence:** R1, conditional analytic correction. This is a profile-validation identity, not an existence or blow-up theorem.

## 1. Hypotheses and definitions

Let \(W:\mathbb R\times\mathbb R^3\to\mathbb R^3\) and \(q:\mathbb R\times\mathbb R^3\to\mathbb R\) satisfy
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0.
\]
Assume \(W\) is smooth and has period \(P\) up to an orthogonal return:
\[
W(s+P,y)=O\,W(s,O^Ty),\qquad O\in O(3).
\]
The scalar pressure has the corresponding rotated return, up to an irrelevant additive gauge.

For a sufficient concrete class of integrations by parts, assume uniformly in \(s\)
\[
|W(s,y)|\le C\langle y\rangle^{-1},\quad
|\nabla W(s,y)|\le C\langle y\rangle^{-2},\quad
|q(s,y)|\le C\langle y\rangle^{-2},\quad
|\nabla q(s,y)|\le C\langle y\rangle^{-3},
\]
where \(\langle y\rangle=(1+|y|^2)^{1/2}\). More generally, these pointwise assumptions may be replaced by weighted integrability together with vanishing cutoff-boundary terms for every integration by parts below.

Set \(r=|y|\), \(\rho(y)=(1+r^2)^{-1}\), and
\[
E(s)=\int_{\mathbb R^3}\rho|W|^2.
\]
Define
\[
T(s)=\int_{\mathbb R^3}\rho\,W\cdot(W\cdot\nabla W),
\qquad
\Pi(s)=\int_{\mathbb R^3}\rho\,W\cdot\nabla q.
\]
All integrals are over \(\mathbb R^3\).

## 2. The omitted weighted-diffusion commutator

The drift term paired with \(\rho W\) is
\[
\int \rho W\cdot\left(\frac12W+\frac12(y\cdot\nabla)W\right)
=\int \frac{r^2-1}{4(1+r^2)^2}|W|^2.
\]
For the diffusion term, integration by parts gives
\[
\begin{aligned}
\int \rho W\cdot(-\Delta W)
&=\int \rho|\nabla W|^2
+\frac12\int\nabla\rho\cdot\nabla|W|^2\\
&=\int \rho|\nabla W|^2
-\frac12\int(\Delta\rho)|W|^2.
\end{aligned}
\]
In three dimensions,
\[
\Delta\rho=\frac{2(r^2-3)}{(1+r^2)^3}.
\]
Consequently the diffusion contributes the additional potential
\[
\frac{3-r^2}{(1+r^2)^3}|W|^2.
\]
This term is absent from the quadratic form \(Q\) in the original PR #818 note. Thus that note's displayed identity with \(Q\) alone does not follow from pairing the stated profile equation with \(\rho W\).

## 3. Corrected quadratic form and exact gap

Combining the drift potential and diffusion commutator gives
\[
V_{\rm corr}(r)
=\frac{r^2-1}{4(1+r^2)^2}
+\frac{3-r^2}{(1+r^2)^3}
=\frac{r^4-4r^2+11}{4(1+r^2)^3}.
\]
Define
\[
\mathcal Q_{\rm corr}(s)
=\int\rho|\nabla W|^2+\int V_{\rm corr}(r)|W|^2.
\]
The correctly paired profile equation is
\[
\boxed{\frac12E'(s)+\mathcal Q_{\rm corr}(s)+T(s)+\Pi(s)=0.}
\tag{3.1}
\]

The potential has the exact pointwise factorization
\[
\boxed{
\frac{V_{\rm corr}(r)}{\rho(r)}
=\frac7{64}
+\frac{(3r^2-13)^2}{64(1+r^2)^2}
\ge\frac7{64}.
}
\tag{3.2}
\]
It follows that
\[
\mathcal Q_{\rm corr}(s)
\ge \int\rho|\nabla W|^2+\frac7{64}E(s)
\ge\frac7{64}E(s).
\tag{3.3}
\]
The pointwise potential lower bound is attained at \(r^2=13/3\). This does not assert that the full quadratic-form constant is optimal among divergence-free decaying profiles.

The separate \(11/144\) estimate for the original quadratic form \(Q\) may remain a valid standalone spectral-gap statement. It cannot, however, be substituted into (3.1), because the PDE pairing produces \(\mathcal Q_{\rm corr}\), not \(Q\).

## 4. Period-averaged signed transfer

Since \(\rho\) is radial and \(O\) is orthogonal, the DSS return implies \(E(s+P)=E(s)\). Integrating (3.1) over one period yields
\[
\int_0^P(T(s)+\Pi(s))\,ds
=-\int_0^P\mathcal Q_{\rm corr}(s)\,ds
\le-\frac7{64}\int_0^P E(s)\,ds.
\]
For a nonzero profile, \(\int_0^P E(s)\,ds>0\), so the period-averaged weighted nonlinear transport-plus-pressure transfer is strictly negative.

Using \(\nabla\cdot W=0\), the transfer terms can also be written
\[
T(s)=-\frac12\int\rho|W|^2W\cdot\nabla\log\rho,
\qquad
\Pi(s)=-\int\rho q\,W\cdot\nabla\log\rho,
\]
with
\[
\nabla\log\rho=-\frac{2y}{1+|y|^2}.
\]
Neither transfer term is required to be negative separately.

## 5. Candidate-validation use and evidence boundary

A numerical, Galerkin, or interval candidate satisfying the stated weighted hypotheses can be rejected if its certified period average of \(T+\Pi\) is nonnegative or violates the corrected lower-magnitude condition. Passing this necessary identity does not prove that a candidate solves the PDE; residual, tail, pressure, return-map, and functional-analytic checks remain necessary.

The companion exact-rational checker verifies the scalar Laplacian and potential factorizations. It does not verify the PDE integration by parts or the profile hypotheses; those are supplied analytically above.

This correction does not construct a nonzero exact DSS profile, verify the external Appendix B certificate, establish a Floquet stable manifold, construct smooth finite-energy initial data, or prove finite-time blow-up. The next missing implications remain exact profile existence/certification, stability, and reconstruction of an actual unforced finite-energy trajectory.
