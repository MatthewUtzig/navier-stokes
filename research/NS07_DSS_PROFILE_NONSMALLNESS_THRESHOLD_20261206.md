# Quantitative non-smallness of nonzero backward DSS profiles

**Task:** NS-07-S8 (DSS profile amplitude threshold)  
**Date:** 2026-12-06  
**Status:** conditional Liouville/non-smallness theorem. It rules out sufficiently small bounded DSS profiles but does not construct a nonzero profile or prove finite-energy blow-up.

## 1. Assumptions

Let \(W(s,y)\) be a smooth divergence-free solution of
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0,
\tag{1.1}
\]
with canonical pressure
\[
q=R_iR_j(W_iW_j).
\]
Assume the backward DSS return
\[
W(s+P,y)=QW(s,Q^{-1}y)
\tag{1.2}
\]
for a fixed orthogonal map \(Q\), and enough decay/regularity to justify the weighted integrations by parts below. In particular assume
\[
\sup_{s\in\mathbb R}\|W(s)\|_\infty<\infty,\qquad
E(s)=\int_{\mathbb R^3}\rho|W(s,y)|^2\,dy<\infty,
\quad \rho=(1+|y|^2)^{-1},\qquad \int\rho|\nabla W(s)|^2<\infty.
\]

## 2. Corrected weighted energy identity

The drift contribution is
\[
\int \rho W\cdot\left(\frac12W+\frac12y\cdot\nabla W\right)
=\int\rho\,\frac{|y|^2-1}{4(1+|y|^2)}|W|^2.
\]
The diffusion pairing also contains a weight-derivative term:
\[
\int\rho W\cdot(-\Delta W)
=\int\rho|\nabla W|^2-\frac12\int\Delta\rho\,|W|^2,
\qquad
\Delta\rho=\frac{2(|y|^2-3)}{(1+|y|^2)^3}.
\]
Therefore the complete linear form is
\[
\widetilde Q[W]=\int\rho|\nabla W|^2+
\int\rho\,b(r)|W|^2,\qquad
b(r)=\frac{r^4-4r^2+11}{4(1+r^2)^2}.
\]
The corrected ground-state transform with
\(\phi=\sqrt{\rho}W\) and \(\phi_0=(1+r^2)^{-7/16}\) gives
\[
\widetilde Q[W]\ge\frac{6479}{57600}E(s).
\]
In particular, the drift-only \(11/144\) form from NS-07-S7 is not the full
PDE energy pairing; see NS07_WEIGHTED_ENERGY_PAIRING_CORRECTION_20261206.md.

The nonlinear transport and pressure terms obey
\[
\left|\int\rho W\cdot(W\cdot\nabla W)\right|
\le\frac12\|W(s)\|_\infty E(s),
\]
Because \(\rho\in A_2\), weighted Calderón–Zygmund theory gives
\[
\|q\|_{L^2(\rho)}\le C_{\mathrm{CZ},\rho}\|W\otimes W\|_{L^2(\rho)}\le C_{\mathrm{CZ},\rho}\|W(s)\|_\infty E(s)^{1/2}.
\]
Using \(\nabla\cdot W=0\) and \( |\nabla\log\rho|\le1\),
\[
\left|\int\rho W\cdot\nabla q\right|
\le C_{\mathrm{CZ},\rho}\|W(s)\|_\infty E(s).
\]
Combining these terms with the corrected full-pairing gap gives
\[
\boxed{
\frac12E'(s)+\frac{6479}{57600}E(s)
\le C_{\mathrm{NL},\rho}\|W(s)\|_\infty E(s),
\qquad C_{\mathrm{NL},\rho}=\frac12+C_{\mathrm{CZ},\rho}.
}
\]

## 3. DSS periodicity forces a non-smallness threshold

Suppose
\[
\sup_{s\in\mathbb R}\|W(s)\|_\infty
<\varepsilon_*,
\qquad
\varepsilon_*=\frac{6479}{57600C_{\mathrm{NL},\rho}}.
\tag{3.1}
\]
Then the corrected differential inequality implies
\[
E'(s)\le -2\delta E(s),\qquad
\delta=\frac{6479}{57600}-C_{\mathrm{NL},\rho}
\sup_s\|W(s)\|_\infty>0.
\]
Hence
\[
E(s+P)\le e^{-2\delta P}E(s).
\tag{3.2}
\]
But the DSS return (1.2), orthogonality of \(Q\), and radiality of \(\rho\) give
\[
E(s+P)=E(s).
\tag{3.3}
\]
Equations (3.2)–(3.3) force \(E(s)=0\) for every \(s\), hence \(W\equiv0\).

Therefore every nonzero bounded backward DSS profile satisfying the hypotheses must obey
\[
\boxed{
\sup_{s\in\mathbb R}\|W(s)\|_\infty
\ge \frac{6479}{57600C_{\mathrm{NL},\rho}}>0.
}
\tag{3.4}
\]
This is a quantitative non-smallness threshold. It is not a lower bound on the trace \(L\) alone unless an additional estimate connects \(L\) to the profile supremum.

## 4. Relevance to the blow-up search

The result rules out a small-amplitude branch of the bounded DSS profile search. Any nontrivial candidate must have enough amplitude to overcome the explicit linear similarity spectral gap through its nonlinear transport/pressure contribution.

This gives a useful validation target for numerical or interval candidates: a purported nonzero profile whose certified global \(L^\infty\) bound lies below \(\varepsilon_*\) cannot satisfy all the stated hypotheses.

## 5. Evidence boundary

The result is conditional on the profile equation, the DSS return, weighted integrability, and the weighted Calderón–Zygmund bound. It does not prove the existence of any nonzero profile, verify the external Appendix B certificate, construct finite-energy initial data that blow up, or establish a P=NP connection.
