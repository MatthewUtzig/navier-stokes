# Time-integrated canonical pressure control for DSS phase tracking

**Date:** 2026-12-05
**Parent:** `DSS_L3_CANONICAL_PRESSURE_ELIMINATION.md`
**Status:** conditional mixed-norm refinement; no profile construction or blow-up theorem.

## 1. Motivation

The preceding pressure-elimination estimate assumes period-uniform-in-time bounds on both
\[
\|W(s)\|_{L^\infty_x},\qquad \|\nabla W(s)\|_{L^3_x}.
\]
For phase tracking, a pointwise-in-time derivative envelope is stronger than necessary. It suffices to control the total variation of the phase on a period.

## 2. Mixed-norm pressure estimate

For the canonical decaying whole-space pressure,
\[
-\Delta q=\partial_i\partial_j(W_iW_j),
\]
the vector-valued Calderón–Zygmund estimate and product rule give for almost every time
\[
\|\nabla q(s)\|_{L^3_x}
\le 2 C_{p,3}\|W(s)\|_{L^\infty_x}
                      \|\nabla W(s)\|_{L^3_x}.
\]
Integrating and applying Hölder in time with exponents 2 and 2 yields
\[
\boxed{
\int_0^P\|\nabla q(s)\|_{L^3_x}\,ds
\le 2C_{p,3}
\|W\|_{L^2(0,P;L^\infty_x)}
\|\nabla W\|_{L^2(0,P;L^3_x)}.
}
\]
Thus the pressure contribution to the phase derivative is integrable under mixed-norm assumptions; neither factor needs to be essentially bounded in time.

## 3. Total-variation phase estimate

Assume the profile equation holds distributionally and has an absolutely continuous representative with values in (L^3(B_R)). Suppose the following quantities are finite:
\[
\begin{aligned}
D_2(R)&=\int_0^P\|\Delta W(s)\|_{L^3(B_R)}\,ds,\\
N(R)&=\int_0^P\|W(s)\cdot\nabla W(s)\|_{L^3(B_R)}\,ds,\\
G_1(R)&=\int_0^P\|\nabla W(s)\|_{L^3(B_R)}\,ds,\\
G_0(R)&=\int_0^P\|W(s)\|_{L^3(B_R)}\,ds.
\end{aligned}
\]
Then the profile equation and the canonical pressure estimate imply
\[
\boxed{
\operatorname{Var}_{[0,P]}(W;L^3(B_R))
\le \nu D_2(R)+N(R)+\frac R2G_1(R)+\frac12G_0(R)
+2C_{p,3}\|W\|_{L^2_tL^\infty_x}
             \|\nabla W\|_{L^2_tL^3_x}.
}
\]
Here the variation is bounded by the integral of the (L^3(B_R)) norm of the time derivative. The estimate uses (B_R\subset\mathbb R^3) for the pressure term.

For any two times (s,t\in[0,P]), the norm difference is bounded by the integral of the same (L^1_tL^3_x) derivative envelope over the interval between them. Absolute continuity of the Lebesgue integral therefore gives a phase modulus tending to zero with (|t-s|).

## 4. What this improves—and what it does not

- It replaces the pressure term's two separate time-uniform envelopes by the product of two time-(L^2) mixed norms.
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

**Classification:** conditional mixed-norm refinement of phase tracking, not a singularity construction.
