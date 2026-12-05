# Time-integrated canonical pressure control for DSS phase tracking

**Date:** 2026-12-05
**Parent:** `DSS_L3_CANONICAL_PRESSURE_ELIMINATION.md`
**Status:** conditional mixed-norm refinement; no profile construction or blow-up theorem.

## 1. Motivation

The preceding pressure-elimination estimate assumes period-uniform-in-similarity-time bounds on both
\[
\|W(s)\|_{L^\infty_y},\qquad \|\nabla_y W(s)\|_{L^3_y}.
\]
For phase tracking, a pointwise-in-similarity-time derivative envelope is stronger than necessary. It suffices to control the total variation of the phase on a period.

## 2. Mixed-norm pressure estimate

For the canonical decaying whole-space pressure,
\[
-\Delta_y q=\partial_{y_i}\partial_{y_j}(W_iW_j),
\]
the vector-valued Calderón–Zygmund estimate and product rule give for almost every similarity time \(s\)
\[
\|\nabla_y q(s)\|_{L^3_y}
\le 2 C_{p,3}\|W(s)\|_{L^\infty_y}
                      \|\nabla_y W(s)\|_{L^3_y}.
\]
Integrating and applying Hölder in similarity time with exponents 2 and 2 yields
\[
\boxed{
\int_0^P\|\nabla_y q(s)\|_{L^3_y}\,ds
\le 2C_{p,3}
\|W\|_{L^2(0,P;L^\infty_y)}
\|\nabla_y W\|_{L^2(0,P;L^3_y)}.
}
\]
Thus the pressure contribution to the phase derivative is integrable under mixed-norm assumptions; neither factor needs to be essentially bounded in time.

## 3. Total-variation phase estimate

Assume the profile equation holds distributionally and has an absolutely continuous representative with values in (L^3(B_R)). Suppose the following quantities are finite:
\[
\begin{aligned}
D_2(R)&=\int_0^P\|\Delta_y W(s)\|_{L^3(B_R)}\,ds,\\
N(R)&=\int_0^P\|W(s)\cdot\nabla_y W(s)\|_{L^3(B_R)}\,ds,\\
G_1(R)&=\int_0^P\|\nabla_y W(s)\|_{L^3(B_R)}\,ds,\\
G_0(R)&=\int_0^P\|W(s)\|_{L^3(B_R)}\,ds.
\end{aligned}
\]
Then the profile equation and the canonical pressure estimate imply
\[
\boxed{
\operatorname{Var}_{[0,P]}(W;L^3(B_R))
\le \nu D_2(R)+N(R)+\frac R2G_1(R)+\frac12G_0(R)
+2C_{p,3}\|W\|_{L^2_sL^\infty_y}
             \|\nabla_y W\|_{L^2_sL^3_y}.
}
\]
Here the variation is bounded by the integral of the \(L^3(B_R)\) norm of the similarity-time derivative \(\partial_s W\). The estimate uses \(B_R\subset\mathbb R^3_y\) for the pressure term.

For any two similarity times \(s_1,s_2\in[0,P]\), the norm difference is bounded by the integral of the same \(L^1_sL^3_y\) derivative envelope over the interval between them. Absolute continuity of the Lebesgue integral therefore gives a phase modulus tending to zero with \(|s_1-s_2|\).

## 4. What this improves—and what it does not

- It replaces the pressure term's two separate similarity-time-uniform envelopes by the product of two similarity-time (L^2_s) mixed norms.
- It naturally yields a total-variation bound and a profile-dependent modulus of continuity.
- It does **not** yield a uniform positive phase-window size across a family of profiles unless a uniform-integrability or quantitative modulus hypothesis is added.
- It does not derive the required mixed norms from weak-profile energy bounds.
- It still requires the canonical whole-space pressure gauge, sufficient PDE regularity, and the named (L^3) singular-integral operator norm.
- It does not imply DSS profile existence, physical-time stability, or blow-up.

## 5. Verification obligations

A use in a profile theorem must separately justify:
1. The pressure identity and the (L^3) Calderón–Zygmund bound under the profile's actual regularity.
2. The product estimate and mixed-norm integrability.
3. The (L^3(B_R))-valued absolutely continuous representative.
4. Every other time-integrability assumption in the displayed total-variation estimate.
5. Uniform integrability if a profile-family-uniform phase window is needed.

## 6. Hölder family in similarity variables

The same argument works for any conjugate similarity-time exponents \(1\le a,b\le\infty\), \(1/a+1/b=1\):
\[
\int_0^P\|\nabla_y q(s)\|_3\,ds
\le 2C_{p,3}
\|W\|_{L^a(0,P;L^\infty_y)}
\|\nabla_y W\|_{L^b(0,P;L^3_y)}.
\]
These are profile norms over one similarity period. Conjugacy is required by time Hölder; it is not the reason full-period profile norms are invariant under physical dilation. The \(a=b=2\) case is a symmetric interior point, while \(a=\infty,b=1\) and \(a=1,b=\infty\) are endpoint alternatives when the corresponding Bochner spaces are meaningful.

For comparison, the **physical velocity** \(u\), not the profile \(W\), obeys the usual scaling laws under \(u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t)\):
\[
\|u_\lambda\|_{L^a_tL^\infty_x}
=\lambda^{1-2/a}\|u\|_{L^a_tL^\infty_x},
\qquad
\|\nabla u_\lambda\|_{L^b_tL^3_x}
=\lambda^{1-2/b}\|\nabla u\|_{L^b_tL^3_x}.
\]
Their product is scale-invariant when \(1/a+1/b=1\). These physical-field formulas must not be applied directly to \(W\) and \(\nabla_yW\). Under physical dilation the profile is translated in similarity time; for a periodic or relative-periodic profile, its full-period norms are unchanged for every exponent. The exact profile shift and physical-time identities are derived in [the profile/physical scaling audit](DSS_PRESSURE_PROFILE_PHYSICAL_SCALING_AUDIT_20261205.md).

A finite single-period profile bound is not a finite physical-time norm on the entire interval approaching a putative singular time. The change of variables introduces exponential weights in general physical mixed norms, and the unweighted \(a=b=2\) integrals repeat over infinitely many similarity periods. A positive period mass therefore gives divergence, not a regularity contradiction.

**Classification:** conditional mixed-norm refinement of phase tracking, not a singularity construction.
