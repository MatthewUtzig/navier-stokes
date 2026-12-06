# Time regularity bridge for the DSS enstrophy identity

**Date:** 2026-12-05  
**Status:** conditional analytical lemma closing the time-differentiation obligation in the smooth-profile enstrophy audit. This is not a profile construction or a blow-up theorem.

## 1. Hypotheses and target

Let W(s,y) be a smooth divergence-free solution of the backward similarity profile equation on I × R^3, with viscosity ν>0, and set Ω = curl W. Assume the following bounds hold uniformly for s in each compact interval I0 compactly contained in I:
\[
|W(s,y)|\le C(1+|y|)^{-1},\quad
|\nabla W(s,y)|\le C(1+|y|)^{-2},\quad
|D^2W(s,y)|\le C(1+|y|)^{-3}.
\]
The constants may depend on I0, but not on s or y. We show that
\[
\Omega\in L^2(I_0;H^1(\mathbb R^3))\cap W^{1,2}(I_0;H^{-1}(\mathbb R^3)),
\]
so its squared L2 norm is absolutely continuous and can be differentiated using the Hilbert-triple chain rule.

The Lean IsSimilarityProfile interface in lean/Breakdown/Profile/StatementsSlice.lean supplies precisely the spatial derivative envelopes through order two, with constants uniform in all similarity times. Its SimilarityResidual normalizes the Laplacian coefficient to one; retain a general ν below for the analytic identity, and set ν=1 when matching that interface.

## 2. Spatial integrability

Since Ω is a fixed linear combination of first derivatives of W,
\[
|\Omega(s,y)|\le C_1(1+|y|)^{-2}.
\]
Likewise, ∇Ω is a linear combination of second derivatives, hence
\[
|\nabla\Omega(s,y)|\le C_2(1+|y|)^{-3}.
\]
In three dimensions, both envelopes are square-integrable at infinity:
\[
\int_1^\infty r^2r^{-4}\,dr<\infty,\qquad
\int_1^\infty r^2r^{-6}\,dr<\infty.
\]
Smoothness supplies local integrability, uniformly on compact time intervals. Therefore
\[
\Omega\in L^\infty(I_0;H^1(\mathbb R^3)).
\]
The additional weighted drift term also lies in L2:
\[
|y\cdot\nabla\Omega(s,y)|\le C_2|y|(1+|y|)^{-3}
\lesssim (1+|y|)^{-2},
\]
whose square is integrable in dimension three.

## 3. The vorticity equation gives an H^-1 time derivative

Taking curl of the profile equation gives
\[
\partial_s\Omega=\nu\Delta\Omega
 -(W+\tfrac12y)\cdot\nabla\Omega
 +(\Omega\cdot\nabla)W-\Omega.
\]
Each term is uniformly bounded in L2_y, or in H^-1_y, on I0:

- ΔΩ belongs to H^-1, with norm at most ||∇Ω||_2.
- W·∇Ω belongs to L2, since W is bounded and ∇Ω belongs to L2.
- y·∇Ω belongs to L2 by the weighted tail estimate above.
- (Ω·∇)W belongs to L2, since ∇W is bounded and Ω belongs to L2.
- Ω belongs to L2.

Consequently
\[
\partial_s\Omega\in L^\infty(I_0;H^{-1}(\mathbb R^3)),
\]
where the derivative is understood distributionally in similarity time. In particular, Ω belongs to W^{1,2}(I0;H^-1).

## 4. Chain rule and enstrophy identity

Use the Gelfand triple H^1 ↪ L^2 ↪ H^-1. The standard Hilbert-triple chain rule gives an absolutely continuous representative of
\[
B(s)=\|\Omega(s)\|_2^2
\]
with
\[
B'(s)=2\langle\partial_s\Omega(s),\Omega(s)\rangle_{H^{-1},H^1}
\]
for almost every s in I0. Thus time differentiation of enstrophy is justified; it need not be inferred from joint pointwise smoothness alone.

Pair the vorticity equation with χ_R² Ω, where χ_R is a standard radial cutoff. The spatial tails above imply the diffusion, similarity-drift, and transport boundary errors vanish as R tends to infinity. The limiting identity is
\[
\frac12B'(s)+\nu\|\nabla\Omega(s)\|_2^2+\frac14\|\Omega(s)\|_2^2
=\int_{\mathbb R^3}\Omega^TS(W)\Omega\,dy
\]
for almost every s, where S(W)=(∇W+∇W^T)/2. The identity is initially an almost-everywhere statement; the absolute continuity of B is the correct regularity conclusion.

## 5. Consequence for the nontrivial periodic-profile argument

If B(s0)=0, the identity implies
\[
B'(s)\le(2\|S(W(s))\|_\infty-\tfrac12)B(s)
\]
almost everywhere on compact intervals. Gronwall gives B(s)=0 for all later s. Relative periodicity up to an orthogonal transformation preserves the L2 norm of curl, so zero enstrophy propagates to every earlier period as well. Hence Ω is identically zero. A divergence-free curl-free field is harmonic componentwise; the L6 decay then forces W to vanish identically, contradicting the profile's nontriviality.

Therefore a nontrivial smooth relative-periodic profile satisfying the stated decay envelopes has strictly positive enstrophy at every phase. Continuity of B and period invariance then yield a positive minimum over one period.

## 6. Scope and remaining obligations

This lemma closes only the time-regularity/chain-rule gap once the smooth profile and its uniform derivative envelopes are assumed. It does not prove that such a profile exists, that the authors' numerical certificate is valid, or that the full Alpöge–Buckmaster proof chain is correct. A formal Lean theorem would still need to encode the curl equation, the Hilbert-triple chain rule, the cutoff limit, and the orthogonal-periodic enstrophy invariance with exact hypotheses.

**Classification:** conditional analytical lemma; not formalized; no blow-up theorem claimed.
