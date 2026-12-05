# Canonical pressure elimination in the DSS phase-window derivative envelope

**Date:** 2026-12-05
**Parent:** `DSS_L3_PROFILE_EQUATION_DERIVATIVE_ENVELOPE.md`
**Status:** conditional analytic refinement; no profile construction, certificate verification, or blow-up theorem.

## 1. Objective

The parent local phase-window estimate assumes five period-uniform local envelopes, including
\[
A_q(R)=\operatorname*{ess\,sup}_{s\in[0,P]}\|\nabla q(s)\|_{L^3(B_R)}.
\]
For the canonical whole-space pressure, this fifth quantity can be removed if stronger but explicit global bounds on the velocity and its gradient are available.

## 2. Canonical pressure operator

For a sufficiently regular divergence-free whole-space profile with the decaying pressure gauge,
\[
-\Delta q=\partial_i\partial_j(W_iW_j).
\]
Thus, modulo the harmless sign convention for Riesz transforms,
\[
\partial_kq=\mathcal P_k(\nabla(W\otimes W)),
\]
where \(\mathcal P\) is the vector-valued Calderón–Zygmund operator formed from the double Riesz transforms and tensor contraction.

Fix its finite \(L^3(\mathbb R^3;\mathbb R^{3\times3})\to L^3(\mathbb R^3;\mathbb R^3)\) operator norm and denote it by \(C_{p,3}\). This constant is a property of the chosen canonical operator and norm conventions; no numerical value is asserted here.

The product rule gives pointwise
\[
|\nabla(W\otimes W)|\le 2|W|\,|\nabla W|.
\]
Consequently,
\[
\|\nabla q(s)\|_{L^3(\mathbb R^3)}
\le 2C_{p,3}\|W(s)\|_{L^\infty(\mathbb R^3)}
                   \|\nabla W(s)\|_{L^3(\mathbb R^3)}.
\]

Assume the two global period-uniform envelopes
\[
G_\infty=\operatorname*{ess\,sup}_{s\in[0,P]}\|W(s)\|_{L^\infty(\mathbb R^3)}<\infty,
\quad
G_1=\operatorname*{ess\,sup}_{s\in[0,P]}\|\nabla W(s)\|_{L^3(\mathbb R^3)}<\infty.
\]
Then, since \(B_R\subset\mathbb R^3\),
\[
\boxed{A_q(R)\le 2C_{p,3}G_\infty G_1.}
\]

## 3. Four-envelope phase-window estimate

Substitution into the profile PDE yields
\[
\boxed{
L_R\le \nu A_2(R)+A_\infty(R)A_1(R)
+\frac R2A_1(R)+\frac12A_0(R)
+2C_{p,3}G_\infty G_1.
}
\]
Here \(A_0,A_1,A_2,A_\infty\) are the local envelopes defined in the parent note. This is a four-local-envelope plus two-global-envelope version of the derivative estimate.

The same phase interval follows:
\[
\delta_M(R)=
\begin{cases}
P/4,&L_R=0,\\
\min\{P/4,M/(4L_R)\},&L_R>0.
\end{cases}
\]
No improvement in the radius-growth or tracking-error obligations follows automatically.

## 4. Why the assumptions matter

- The estimate is whole-space. A local velocity bound alone does not control the nonlocal pressure contribution from outside \(B_R\).
- The pressure must be the canonical Riesz reconstruction in the stated gauge. An arbitrary harmonic pressure component is not covered.
- The global \(L^\infty\) and \(\dot W^{1,3}\) envelopes are stronger than the weak-profile bounds described in the repository README; they are not consequences of the current formal weak-profile interface.
- The Calderón–Zygmund constant must be tracked with the exact tensor/vector norm conventions if this estimate is used quantitatively in a certificate.
- The profile PDE must hold strongly enough for the pressure reconstruction and the absolutely continuous \(L^3(B_R)\)-valued time representative.

## 5. Research consequence

This removes an independently postulated local pressure-gradient envelope in exchange for transparent global velocity/gradient bounds and a named singular-integral operator norm. It is useful only if the candidate profile construction can certify those global envelopes. If the construction supplies only local bounds or weak energy information, the original pressure-tail analysis remains necessary.

**Classification:** conditional pressure estimate. It is not a numerical certificate, not a profile existence result, and not a Navier–Stokes blow-up proof.
