# Quantitative spherical-trace tail law — corrected viscosity sign

**Date:** 2026-12-05
**Status:** conditional theorem under smooth periodic-profile hypotheses; not a profile-existence or blow-up theorem.
**Correction:** this version uses E-4 nu G=R S+Remainder. The finite-part identity alone does not establish L>0.

## 1. Setup and hypotheses

Assume the profile equation, periodicity, and uniform bounds
\[
|W(s,y)|\le C_W(1+|y|)^{-1},\quad
|\nabla W(s,y)|\le C_\nabla(1+|y|)^{-2},\quad
|\nabla q(s,y)|\le C_q(1+|y|)^{-3}.
\]
Let
\[
E(R)=\int_0^P\int_{B_R}|W|^2,\quad
G(R)=\int_0^P\int_{B_R}|\nabla W|^2,\quad
S(R)=E'(R).
\]
The corrected exact finite-radius identity is
\[
E(R)-4\nu G(R)=R S(R)+\mathcal R(R).
\]
Pressure normalization gives |q-c(s)|<=C_qstar(1+|y|)^(-2), with C_qstar=(pi+1/2)C_q. For R>=1, take
\[
|\mathcal R(R)|\le C_{\mathcal R}/R,\quad
C_{\mathcal R}=8\pi P C_W^3+16\pi P C_W C_{q,*}
+16\pi\nu P C_W C_\nabla.
\]
Also
\[
0\le G_\infty-G(R)\le C_G/R,\qquad C_G=4\pi P C_\nabla^2.
\]

## 2. Correct finite-part expansion

Put F(R)=E(R)/R. Then
\[
F'(R)=\frac{R E'(R)-E(R)}{R^2}
=\frac{-4\nu G(R)-\mathcal R(R)}{R^2}.
\]
Since F(R) tends to L>=0,
\[
F(R)=L+\frac{4\nu G_\infty}{R}
-4\nu\int_R^\infty\frac{G_\infty-G(\rho)}{\rho^2}\,d\rho
+\int_R^\infty\frac{\mathcal R(\rho)}{\rho^2}\,d\rho.
\]
The last two integrals are bounded by C_G/(2R^2) and C_Remainder/(2R^2), respectively. Therefore
\[
\boxed{|E(R)-LR-4\nu G_\infty|
\le\frac{2\nu C_G+C_{\mathcal R}/2}{R}.}
\]

## 3. Every-sphere trace estimate

Rearranging the corrected identity,
\[
S(R)-L=
\frac{E(R)-LR-4\nu G_\infty
+4\nu(G_\infty-G(R))-\mathcal R(R)}{R}.
\]
Hence
\[
\boxed{|S(R)-L|
\le\frac{6\nu C_G+\tfrac32 C_{\mathcal R}}{R^2},
\qquad R\ge1.}
\]

## 4. What can be concluded

The finite-part identity alone proves only L>=0. The zero-trace global-energy ODE theorem and its nonzero relative-DSS point-singularity argument (Section 8 of `DSS_ZERO_TRACE_GLOBAL_ENERGY_ODE.md`) supply L>0 for every nonzero profile in the same strong class. Consequently, for a nonzero profile satisfying these hypotheses,
\[
S(R)\ge L/2
\quad\text{for}\quad
R\ge\max\left(1,\sqrt{\frac{2(6\nu C_G+\tfrac32C_{\mathcal R})}{L}}\right).
\]
If L=0, the zero-trace theorem forces W=0 under the same strong hypotheses. Thus the nonzero-profile case has L>0 and the displayed positive trace bound applies.

If a uniform angular asymptotic W(s,r theta)=r^{-1}A(s,theta)+o(r^{-1}) is independently established with a dominated remainder, then L is the period-averaged angular L2 mass of A. This is a conditional identification of L; strict positivity for nonzero profiles follows from the zero-trace theorem under its stated hypotheses.

## 5. Evidence boundary

The exact-rational checker validates the finite-part and trace algebra only. It does not verify the PDE, the profile hypotheses, or the analytic tail estimates. The zero-trace theorem now excludes L=0 for nonzero profiles in the same strong class, but does not provide a quantitative numerical lower bound for L.
