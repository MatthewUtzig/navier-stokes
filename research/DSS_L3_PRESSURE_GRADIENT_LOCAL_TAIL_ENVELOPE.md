# Local-plus-tail pressure-gradient envelope for DSS phase tracking

**Date:** 2026-12-05  
**Parent:** `DSS_L3_PROFILE_EQUATION_DERIVATIVE_ENVELOPE.md`  
**Status:** conditional analytic estimate; no profile or physical solution constructed.

## 1. Purpose

The global pressure estimate in `DSS_L3_PRESSURE_GRADIENT_GLOBAL_ENVELOPE.md` assumes a whole-space `L^infinity` bound for velocity and a whole-space `L^3` bound for its gradient. This note gives a local alternative: a local gradient norm plus an explicit exterior tail for the nonlinear pressure source.

Let `W` be divergence-free and let the canonical decaying pressure satisfy

\[
-\Delta q=\partial_i\partial_j(W_iW_j).
\]
Using `div W=0`, set `J_i=W_j partial_j W_i`; then

\[
\partial_k q=\sum_i R_kR_i J_i
\]
up to the Riesz-transform sign convention. Each `R_k R_i` is an order-zero Calderon-Zygmund operator with kernel bounded by `C |x-y|^{-3}` away from the origin.

## 2. Local/far decomposition

Fix `R>0`, take a smooth cutoff `chi_R` equal to one on `B_(3R/2)`, supported in `B_(2R)`, and with `|grad chi_R| <= C/R`. For `x in B_R`, write

\[
R_kR_iJ_i=R_kR_i(\chi_RJ_i)+R_kR_i((1-\chi_R)J_i).
\]

The local term is controlled by the `L^3` boundedness of the Riesz composition:

\[
\|R_kR_i(\chi_RJ_i)\|_{L^3(B_R)}
\le C_3\|J_i\|_{L^3(B_{2R})}
\le C_3\|W\|_{L^\infty(B_{2R})}
                  \|\nabla W\|_{L^3(B_{2R})}.
\]

The far source is separated from `B_R`, so its kernel representation is absolutely convergent whenever the displayed weighted tail is finite. Since `|x-y| >= |y|/3` for `x in B_R`, `|y| >= 3R/2`,

\[
\|R_kR_i((1-\chi_R)J_i)\|_{L^\infty(B_R)}
\le C\int_{|y|\ge 3R/2}\frac{|J_i(y)|}{|y|^3}\,dy.
\]
Taking the `L^3(B_R)` norm contributes the volume factor `|B_R|^(1/3)=C R`. Summing the nine component contributions gives

\[
\boxed{
\|\nabla q\|_{L^3(B_R)}
\le C\|W\|_{L^\infty(B_{2R})}
       \|\nabla W\|_{L^3(B_{2R})}
 + C R\int_{|y|\ge 3R/2}
       \frac{|W(y)|\,|\nabla W(y)|}{|y|^3}\,dy .
}
\]
The constants depend only on dimension, the fixed cutoff profile, and the `L^3` norm of the Riesz compositions, not on `R` or the similarity time.

## 3. Explicit algebraic tail

If, uniformly in similarity time,

\[
|W(y)|\le C_0|y|^{-a},\qquad
|\nabla W(y)|\le C_1|y|^{-b},\qquad a+b>0,
\]
then

\[
R\int_{|y|\ge 3R/2}
\frac{|W(y)||\nabla W(y)|}{|y|^3}\,dy
\le \frac{4\pi C_0C_1}{a+b}
       (3/2)^{-(a+b)}R^{1-a-b}.
\]
In the critical `W=O(r^-1)`, `grad W=O(r^-2)` case this is `O(R^-2)`. This exponent is the local `L^3` pressure-gradient tail; it is not a pointwise estimate for `grad q`.

## 4. Consequence for the phase-window estimate

The independent pressure envelope in the parent estimate can therefore be replaced by

\[
A_q(R)\le C A_{\infty}(2R)A_1(2R)+C R\,\mathcal T(R),
\]
where

\[
\mathcal T(R)=\operatorname*{ess\,sup}_{s\in[0,P]}
\int_{|y|\ge 3R/2}
\frac{|W(s,y)||\nabla W(s,y)|}{|y|^3}\,dy.
\]
This is useful when the profile certificate supplies local derivative bounds and a separately verifiable exterior source-tail integral, without certifying a whole-space `L^3` gradient norm.

## 5. Limitations and proof obligations

- The pressure must be the canonical decaying whole-space pressure; an uncontrolled harmonic addition is excluded by the pressure gauge.
- The divergence-free identity `partial_i partial_j(W_iW_j)=partial_i(W_j partial_j W_i)` is essential.
- The far-field kernel representation is used only outside the support of `chi_R`; no pointwise estimate is asserted for the singular local kernel.
- The cutoff transition lies inside `B_(2R)` and is covered by the local Calderon-Zygmund estimate.
- Uniformity in similarity time requires the local norms and tail integral to be uniformly bounded over the period.
- Local bounds alone do not control the exterior term. The tail integral must be certified, not inferred from a finite computational box.
- This estimate does not establish a DSS profile, physical-solution tracking, or finite-time blow-up.

**Conclusion:** the pressure-gradient input for the DSS `L^3` phase-window estimate admits a local-plus-tail certificate interface. For critical `r^-1/r^-2` velocity/gradient decay, the exterior contribution to the local `L^3` norm decays as `R^-2`.
