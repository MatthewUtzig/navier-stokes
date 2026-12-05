# Pointwise critical L4 blow-up lower bound from uniform DSS profile mass

**Date:** 2026-12-05  
**Status:** conditional corollary of the profile enstrophy floor and Theorem 1.1 convergence; not an independent verification of the numerical certificate.

## 1. Inputs

Use the whole-space similarity representation from Theorem 1.1:
\[
u(t,x)=(T-t)^{-1/2}U(s,y),\qquad
s=-\log(T-t),\qquad y=x/\sqrt{T-t},
\]
with the time scale normalized as in the paper.

Assume the quantitative profile-mass result supplies a fixed centered ball \(B_\rho\) and a constant \(\Lambda>0\) such that
\[
\|W(s)\|_{L^4(B_\rho)}^8\geq\Lambda
\quad\text{for every similarity time }s.
\]
The cited source derives \(\rho,\Lambda\) from the uniform profile enstrophy floor and the pointwise first- and second-derivative decay bounds.

Assume also the global convergence estimate in Theorem 1.1:
\[
\|\nabla(U(s)-W(s))\|_{L^2(\mathbb R^3)}
\leq A e^{-\kappa s},\qquad A\geq0,\quad\kappa>0.
\]

## 2. Global dot-H1 convergence gives local L4 convergence

The three-dimensional homogeneous Sobolev inequality gives
\[
\|U(s)-W(s)\|_{L^6(\mathbb R^3)}
\leq C_S A e^{-\kappa s}.
\]
Finite-volume Hölder on the fixed ball yields
\[
\begin{aligned}
\|U(s)-W(s)\|_{L^4(B_\rho)}
&\leq |B_\rho|^{1/12}
   \|U(s)-W(s)\|_{L^6(B_\rho)}\\
&\leq D_\rho e^{-\kappa s},
\qquad D_\rho:=|B_\rho|^{1/12}C_S A.
\end{aligned}
\]
This is a local statement. No global \(L^4\) convergence of \(U-W\) is asserted.

By the reverse triangle inequality,
\[
\boxed{
\|U(s)\|_{L^4(B_\rho)}
\geq \Lambda^{1/8}-D_\rho e^{-\kappa s}.
}
\]

## 3. Explicit eventual lower bound

Fix any \(0<\eta<1\), and define
\[
s_\eta:=
\frac1\kappa
\left[\log\!\left(
\frac{D_\rho}{\eta\Lambda^{1/8}}
\right)\right]_+,
\]
where \([z]_+=\max\{z,0\}\), with \(s_\eta=0\) if \(D_\rho=0\).

For every \(s\geq s_\eta\),
\[
D_\rho e^{-\kappa s}\leq\eta\Lambda^{1/8}.
\]
Consequently,
\[
\boxed{
\|U(s)\|_{L^4(B_\rho)}^8
\geq (1-\eta)^8\Lambda
\qquad(s\geq s_\eta).
}
\]
The estimate holds at every sufficiently late similarity time, not merely on a positive-measure phase set or a subsequence.

## 4. Physical pointwise critical-norm lower bound

The physical ball \(B_{\rho\sqrt{T-t}}\) maps to \(B_\rho\). Direct scaling gives
\[
\|u(t)\|_{L^4(B_{\rho\sqrt{T-t}})}^8
=(T-t)^{-1}\|U(s)\|_{L^4(B_\rho)}^8.
\]
The global spatial norm dominates its restriction to this ball. Thus, for every \(0<\eta<1\), and every \(t\) sufficiently close to \(T\) so that \(s\geq s_\eta\),
\[
\boxed{
(T-t)\|u(t)\|_{L^4(\mathbb R^3)}^8
\geq (1-\eta)^8\Lambda.
}
\]
Equivalently,
\[
\boxed{
\liminf_{t\uparrow T}
(T-t)\|u(t)\|_{L^4(\mathbb R^3)}^8
\geq\Lambda>0.
}
\]
In the paper's normalization \(T=1\), the explicit onset is \(t_\eta=1-e^{-s_\eta}\). For a translated terminal time, replace \(1-t\) by \(T-t\) after the same time normalization.

## 5. Serrin-critical consequence

The pair \((p,q)=(8,4)\) lies on the three-dimensional Serrin line:
\[
\frac2p+\frac3q=\frac28+\frac34=1.
\]
For \(t_\eta\leq t<T\), the pointwise estimate implies
\[
\int_{t_\eta}^{t}\|u(r)\|_{L^4}^8\,dr
\geq
(1-\eta)^8\Lambda
\log\!\left(\frac{T-t_\eta}{T-t}\right).
\]
This recovers a quantitative divergence of the physical Serrin integral and strengthens the period-averaged \(NM_\rho+O(1)\) conclusion: the lower bound now holds pointwise in time, with an explicit eventual coefficient approaching \(\Lambda\).

## 6. Dependency and scope

- The uniform \(\Lambda\) is conditional on the profile enstrophy floor and derivative-decay hypotheses in DSS_QUANTITATIVE_LOCAL_SERRIN_MASS_FROM_PROFILE_ENSTROPHY_20261205.md.
- The exponential local error is conditional on the paper's global \(\dot H^1\) convergence estimate in Theorem 1.1.
- This argument uses only Sobolev, finite-volume Hölder, the reverse triangle inequality, and the physical similarity scaling.
- It does not establish the DSS profile, reproduce the missing Appendix B certificate, or independently prove Theorem 1.1.
- The conclusion is a conditional pointwise critical-norm lower bound for the claimed solution, not a new construction of blow-up.

**Classification:** quantitative conditional corollary; pointwise lower blow-up rate for the physical velocity \(L^4_x\) norm.
