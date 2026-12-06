# Parameterized anchor selection for weak-DSS phase-uniform spatial tails

**Date:** 2026-12-06  
**Status:** Analytic lemma and exact-rational regression checks. Conditional on the Hilbert-triple regularity stated below; this is not a Navier--Stokes blow-up theorem.

## 1. Improvement over the fixed 1/3--1/3 selection

A simultaneous Markov selection can use arbitrary thresholds rather than fixing both bad-set budgets to one third. This gives a two-parameter family of valid tail certificates. It lets a verifier trade temporal energy variation against the anchor's spatial-tail budget according to the measured data.

Let V=H^1(R^3), H=L^2(R^3), V'=H^{-1}(R^3), and suppose
\[
F\in L^2(0,P;V)\cap H^1(0,P;V').
\]
Use the Lions--Magenes representative F in C([0,P];H). Fix a finite partition I_j of [0,P], h_j=|I_j|>0, and set
\[
A_j=\int_{I_j}\|F_s\|_{V'}^2 ds,\quad
B_j=\int_{I_j}\|F\|_V^2 ds,\quad
C_j(R)=\int_{I_j}\|1_{|y|>R}F\|_H^2 ds.
\]

For any alpha,beta>0 with alpha+beta<1, define
\[
K(\alpha)=\bigl(8(1+1/\alpha)\bigr)^{1/4}.
\]
Then
\[
\boxed{
\sup_{s\in[0,P]}\|1_{|y|>R}F(s)\|_2
\le
K(\alpha)\max_j(A_jB_j)^{1/4}
+\beta^{-1/2}\max_j(C_j(R)/h_j)^{1/2}.
}
\tag{1}
\]
The same conclusion holds with C_j(R) replaced by a single period-integrated C(R)=sum_j C_j(R), and h_j by h_min, giving the weaker but simpler bound
\[
K(\alpha)\max_j(A_jB_j)^{1/4}
+\sqrt{C(R)/(\beta h_{\min})}.
\tag{2}
\]
The earlier fixed-budget estimate is recovered at alpha=beta=1/3: K=32^(1/4)=2^(5/4), and beta^(-1/2)=sqrt(3).

## 2. Proof

Fix one interval I of length h and abbreviate its integrals by A,B,C. Markov's inequality gives
\[
|\{s:\|F(s)\|_V^2>B/(\alpha h)\}|\le\alpha h,
\quad
|\{s:\|1_{|y|>R}F(s)\|_H^2>C/(\beta h)\}|\le\beta h.
\]
Since alpha+beta<1, their complement has positive measure. Intersect it with the full-measure set on which F(s) is in V and choose s0 there. Thus
\[
\|F(s_0)\|_V^2\le B/(\alpha h),\qquad
\|1_{|y|>R}F(s_0)\|_H^2\le C/(\beta h).
\]
For G(t)=F(t)-F(s0), the Hilbert-triple energy identity and Cauchy--Schwarz imply
\[
\|G(t)\|_H^2
\le2A^{1/2}\left(\int_I\|G\|_V^2 ds\right)^{1/2}.
\]
Moreover,
\[
\int_I\|G\|_V^2 ds
\le2B+2h\|F(s_0)\|_V^2
\le2B(1+1/\alpha).
\]
Consequently
\[
\sup_{t\in I}\|G(t)\|_H^2
\le2\sqrt{2(1+1/\alpha)}\sqrt{AB},
\]
so
\[
\sup_{t\in I}\|G(t)\|_H
\le[8(1+1/\alpha)]^{1/4}(AB)^{1/4}.
\]
The spatial-tail projection is a contraction on H. Add the selected anchor's tail bound and maximize over the finite partition to obtain (1). Since C_j(R)≤C(R) and h_j≥h_min, (2) follows.

## 3. Certificate-selection consequence

For each interval, the verifier may choose alpha_j,beta_j with alpha_j+beta_j<1. The sharper intervalwise form is
\[
\max_j\left[
K(\alpha_j)(A_jB_j)^{1/4}
+\sqrt{C_j(R)/(\beta_j h_j)}
\right].
\]
This avoids forcing every interval to use the same Markov split. It does not reduce the underlying analytic obligations: the certificate must still enclose A_j, B_j, C_j(R), and h_j outwardly. A practical verifier can search a small rational grid of alpha_j,beta_j and select the smallest certified upper bound; this is finite certificate optimization, not evidence of PDE blow-up.

For any target epsilon, first refine the finite partition so the first term is small (absolute continuity of the integrals), then choose R so the integrated tail term is small (monotone convergence). Fix any rational alpha,beta with alpha+beta<1. This yields uniform-in-phase spatial tightness.

## 4. Weak-DSS interpretation and claim boundary

For the unitary dilation F(s,z)=e^(3s/4) Omega(s,e^(s/2)z), the parent weak-DSS argument supplies the Hilbert-triple regularity only under its stated weak profile equation and product hypotheses. A uniform z-tail over one phase period transfers to a uniform physical vorticity tail after accounting for the finite dilation range over that period.

This lemma does not construct a weak-DSS profile, prove the required weak equation from a hypothetical singular solution, establish the missing profile-to-solution stability, give a pointwise radial decay rate, close infinite-log-time flux integrability, or prove blow-up. The P=NP track has no demonstrated implication for any of those PDE existence or regularity steps; at most it can help search finite rational certificate parameters after the analytic reduction is sound.

## 5. Exact constants and reproducibility

At alpha=beta=1/3, K^4=8(1+3)=32. For alpha=1/2,beta=1/4, the admissibility condition is strict and K^4=24 while the tail coefficient is 2. The trade-off is genuine: increasing alpha lowers K but leaves less measure for the anchor intersection; increasing beta lowers the tail coefficient but also consumes the same measure budget. The proof only requires alpha+beta<1, not a particular optimizer.
