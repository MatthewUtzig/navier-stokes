# Explicit H^-1 time-derivative bound for DSS vorticity

**Date:** 2026-12-05  
**Status:** quantitative conditional estimate supplementing DSS_ENSTROPHY_TIME_REGULARITY_HMINUS1_BRIDGE.md. It does not construct a profile or prove blow-up.

## 1. Assumptions

On a similarity-time interval I0, suppose the smooth profile and its vorticity Ω satisfy uniform pointwise envelopes
\[
|W(s,y)|\le C_W(1+|y|)^{-1},\quad
|\nabla W(s,y)|\le C_{\nabla W}(1+|y|)^{-2},
\]
\[
|\Omega(s,y)|\le C_\Omega(1+|y|)^{-2},\quad
|\nabla\Omega(s,y)|\le C_{\nabla\Omega}(1+|y|)^{-3}.
\]
These are hypotheses here. The profile interface supplies the corresponding velocity derivative bounds through order two; the conversion to the displayed vorticity envelopes uses the fixed-dimensional curl identities.

Use the inhomogeneous H¹ norm and its dual H^-1 norm.

## 2. Exact radial integrals

For integers a,b with b>a+1,
\[
\int_0^\infty \frac{r^a}{(1+r)^b}\,dr
=B(a+1,b-a-1).
\]
In particular,
\[
\int_0^\infty\frac{r^2}{(1+r)^4}\,dr=\frac13,\quad
\int_0^\infty\frac{r^2}{(1+r)^6}\,dr=\frac1{30},\quad
\int_0^\infty\frac{r^4}{(1+r)^6}\,dr=\frac15.
\]
Consequently,
\[
\|\Omega(s)\|_2\le C_\Omega\sqrt{\frac{4\pi}{3}},
\quad
\|\nabla\Omega(s)\|_2\le C_{\nabla\Omega}\sqrt{\frac{2\pi}{15}},
\]
and
\[
\|y\cdot\nabla\Omega(s)\|_2
\le C_{\nabla\Omega}\sqrt{\frac{4\pi}{5}}.
\]
The last estimate uses |y·∇Ω|≤|y||∇Ω| and is the key weighted-drift integrability bound.

## 3. Explicit H^-1 bound

The rescaled vorticity equation is
\[
\partial_s\Omega=\nu\Delta\Omega
 -(W+\tfrac12y)\cdot\nabla\Omega
 +(\Omega\cdot\nabla)W-\Omega.
\]
Termwise dual estimates give
\[
\|\Delta\Omega\|_{H^{-1}}\le\|\nabla\Omega\|_2,
\quad
\|F\|_{H^{-1}}\le\|F\|_2.
\]
Therefore, for almost every s in I0,
\[
\boxed{
\|\partial_s\Omega(s)\|_{H^{-1}}
\le C_t
}
\]
where the explicit constant is
\[
C_t=
(\nu+C_W)C_{\nabla\Omega}\sqrt{\frac{2\pi}{15}}
+\frac12 C_{\nabla\Omega}\sqrt{\frac{4\pi}{5}}
+(C_{\nabla W}+1)C_\Omega\sqrt{\frac{4\pi}{3}}.
\]
This is a uniform L∞(I0;H^-1) bound, hence also an L²(I0;H^-1) bound on every finite interval.

Also,
\[
\|\Omega(s)\|_{H^1}
\le C_h:=
\sqrt{\frac{4\pi}{3}C_\Omega^2+
      \frac{2\pi}{15}C_{\nabla\Omega}^2}.
\]

## 4. Quantitative enstrophy modulus

The Hilbert-triple chain rule applied to H¹ ↪ L² ↪ H^-1 yields
\[
B(s)=\|\Omega(s)\|_2^2\in W^{1,\infty}(I_0)
\]
and
\[
|B'(s)|\le 2C_t C_h
\quad\text{for a.e. }s\in I_0.
\]
Thus
\[
|B(s)-B(t)|\le 2C_tC_h|s-t|.
\]
This gives an explicit Lipschitz modulus for the enstrophy, in addition to absolute continuity. If relative periodicity is established separately, B is periodic and the minimum over a period is attained. The bound alone does not give a positive numerical lower bound for that minimum; positivity still comes from the non-extinction/nontriviality argument.

## 5. Scope

The estimate is conditional on the four displayed spatial envelopes and the exact rescaled vorticity equation. It does not verify the unavailable numerical profile certificate, the analytic profile existence theorem, or the full blow-up proof. The constants are explicit consequences of the envelopes, not independently certified profile constants.

**Classification:** conditional quantitative lemma; not Lean-formalized; no blow-up theorem claimed.
