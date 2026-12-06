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
\quad \rho=(1+|y|^2)^{-1}.
\]

## 2. Weighted energy identity

Pair (1.1) with \(\rho W\). The diffusion plus linear similarity drift is the quadratic form from NS-07-S7:
\[
Q[W]=\int\rho|\nabla W|^2+
\int\rho\frac{|y|^2-1}{4(1+|y|^2)}|W|^2
\ge\frac{11}{144}E(s).
\tag{2.1}
\]

The nonlinear transport term is
\[
\begin{aligned}
\int\rho W\cdot(W\cdot\nabla W)
&=\frac12\int\rho W\cdot\nabla|W|^2\\
&=-\frac12\int\rho|W|^2W\cdot\nabla\log\rho,
\end{aligned}
\]
so, since \(|\nabla\log\rho|\le1\),
\[
\left|\int\rho W\cdot(W\cdot\nabla W)\right|
\le\frac12\|W(s)\|_\infty E(s).
\tag{2.2}
\]

For pressure, weighted Calderón–Zygmund theory applies because \(\rho\in A_2\):
\[
\|q\|_{L^2(\rho)}
\le C_{\mathrm{CZ},\rho}\|W\otimes W\|_{L^2(\rho)}
\le C_{\mathrm{CZ},\rho}\|W(s)\|_\infty E(s)^{1/2}.
\]
Using \(\nabla\cdot W=0\),
\[
\begin{aligned}
\left|\int\rho W\cdot\nabla q\right|
&=\left|\int\rho q\,W\cdot\nabla\log\rho\right|\\
&\le C_{\mathrm{CZ},\rho}\|W(s)\|_\infty E(s).
\end{aligned}
\tag{2.3}
\]

Combining (2.1)–(2.3),
\[
\boxed{
\frac12E'(s)+\frac{11}{144}E(s)
\le C_{\mathrm{NL},\rho}\|W(s)\|_\infty E(s),
\qquad
C_{\mathrm{NL},\rho}=\frac12+C_{\mathrm{CZ},\rho}.
}
\tag{2.4}
\]

## 3. DSS periodicity forces a non-smallness threshold

Suppose
\[
\sup_{s\in\mathbb R}\|W(s)\|_\infty
<\varepsilon_*,
\qquad
\varepsilon_*=\frac{11}{144C_{\mathrm{NL},\rho}}.
\tag{3.1}
\]
Then (2.4) implies
\[
E'(s)\le -2\delta E(s),\qquad
\delta=\frac{11}{144}-C_{\mathrm{NL},\rho}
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
\ge \frac{11}{144C_{\mathrm{NL},\rho}}>0.
}
\tag{3.4}
\]
This is a quantitative non-smallness threshold. It is not a lower bound on the trace \(L\) alone unless an additional estimate connects \(L\) to the profile supremum.

## 4. Relevance to the blow-up search

The result rules out a small-amplitude branch of the bounded DSS profile search. Any nontrivial candidate must have enough amplitude to overcome the explicit linear similarity spectral gap through its nonlinear transport/pressure contribution.

This gives a useful validation target for numerical or interval candidates: a purported nonzero profile whose certified global \(L^\infty\) bound lies below \(\varepsilon_*\) cannot satisfy all the stated hypotheses.

## 5. Evidence boundary

The result is conditional on the profile equation, the DSS return, weighted integrability, and the weighted Calderón–Zygmund bound. It does not prove the existence of any nonzero profile, verify the external Appendix B certificate, construct finite-energy initial data that blow up, or establish a P=NP connection.
