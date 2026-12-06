# Critical-exponent classification for log-periodic homogeneous tails

**Date:** 2026-12-06 UTC  
**Status:** rigorous conditional lemma; generalizes the shellwise-`L^3` remainder obstruction to every finite exponent `p`. This is not a Navier–Stokes profile-existence or blow-up theorem.

## Theorem

Let `L>0`, `sigma in R`, `1 <= p < infinity`, and let `G` be measurable and `L`-periodic on `R x S^2`, with
\[
B_p:=\int_0^L\int_{S^2}e^{(3-p)s}|G(s-\sigma,\omega)|^p\,d\omega\,ds>0.
\]
For `r>=1` define
\[
a(r\omega)=r^{-1}G(\log r-\sigma,\omega),
\qquad W=a+E.
\]
Let `S_k={e^{kL}<=|x|<e^{(k+1)L)}`. Suppose
\[
\frac{\|E\|_{L^p(S_k)}}{\|a\|_{L^p(S_k)}}\longrightarrow0.
\]
Then for every fixed `0<theta<1` and all sufficiently large `k`,
\[
\int_{S_k}|W|^p\,dx\ge(1-\theta)^p B_p e^{(3-p)kL}.
\]
Consequently:
- If `1<=p<3`, the shell integrals grow at least geometrically; in particular `W` is not in exterior `L^p`.
- If `p=3`, every sufficiently large shell contributes at least `(1-theta)^3 B_3`, so `W` is not in exterior `L^3`.
- If `p>3`, this argument gives no integrability obstruction: the leading-tail shell masses decay geometrically.

Thus `p=3` is the sharp integrability threshold for a nonzero `r^-1` log-periodic tail under a relative shellwise-small remainder hypothesis.

## Proof

Write `eta=log r=kL+s` on `S_k`, with `0<=s<L`. Polar coordinates give
\[
\begin{aligned}
\|a\|_{L^p(S_k)}^p
&=\int_{e^{kL}}^{e^{(k+1)L}}r^{2-p}
\int_{S^2}|G(\log r-\sigma,\omega)|^p\,d\omega\,dr\\
&=e^{(3-p)kL}\int_0^L e^{(3-p)s}
\int_{S^2}|G(kL+s-\sigma,\omega)|^p\,d\omega\,ds\\
&=e^{(3-p)kL}B_p,
\end{aligned}
\]
where periodicity removes `kL`. By the assumed relative remainder convergence, for every `theta in (0,1)`, eventually `||E||_Lp(S_k)<=theta||a||_Lp(S_k)`. Reverse Minkowski therefore yields
\[
\|W\|_{L^p(S_k)}\ge\|a\|_{L^p(S_k)}-\|E\|_{L^p(S_k)}
\ge(1-\theta)\|a\|_{L^p(S_k)}.
\]
Raise to `p` and substitute the exact shell identity. For `p<3` the lower bound grows; for `p=3` it is a positive constant on infinitely many disjoint shells. Both force divergence of the exterior `L^p` integral. For `p>3` the geometric series of leading shell masses converges, so this lower-bound argument alone cannot exclude `L^p`.

## Interpretation and limits

The result isolates the criticality of the velocity scaling `u~r^-1` without invoking any PDE estimate. It extends the `p=3` result from an absolute shellwise-small error to a relative shellwise-small error for all finite `p`. It does **not** show that an actual DSS Navier–Stokes profile has such a remainder, nor that any candidate blow-up profile satisfies the hypotheses.

For `p=3`, the earlier stronger assumption `||E||_L3(S_k)->0` is a special case because `||a||_L3(S_k)=B_3^(1/3)` is constant. For `p<3`, the relative formulation is essential because the leading shell norm grows.

The `p>3` case is intentionally classified as inconclusive rather than asserted integrable: cancellation, additional decay, or a different remainder estimate may change the outcome.
