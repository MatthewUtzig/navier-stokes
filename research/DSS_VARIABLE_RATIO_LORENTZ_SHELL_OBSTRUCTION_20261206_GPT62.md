# Variable-ratio DSS shell obstruction in finite Lorentz spaces

**Date:** 2026-12-06
**Status:** rigorous conditional function-space lemma; not a profile construction or blow-up theorem.

## Statement

Let (E_k\subset\mathbb R^3) be pairwise disjoint measurable sets with
\[
|E_k|=V_k,\qquad 0<V_0\le V_1\le\cdots,\qquad V_k\to\infty,
\]
and suppose that, for constants (A>0) and (Q_*>1),
\[
|W(x)|\ge A V_k^{-1/3}\quad\text{for a.e. }x\in E_k,
\qquad 1\le \frac{V_k}{V_{k-1}}\le Q_*\quad(k\ge1).
\]
Then (W\notin L^{3,q}(\mathbb R^3)) for every finite (q>0), under the rearrangement convention
\[
\|W\|_{L^{3,q}}^q=\int_0^\infty[t^{1/3}W^*(t)]^q\,\frac{dt}{t}.
\]
In particular, the conclusion holds for every finite Lorentz index (q\ge1).

## Proof

For (t\in[V_{k-1},V_k)), the set (E_k) has measure (V_k>t) and satisfies the stated pointwise lower bound. Hence
\[
W^*(t)\ge A V_k^{-1/3}.
\]
Put (Q_k=V_k/V_{k-1}\in[1,Q_*]) and (a=q/3>0). The contribution of this interval is bounded below by
\[
\begin{aligned}
I_k
&\ge A^q\int_{V_{k-1}}^{V_k}(t/V_k)^{q/3}\,\frac{dt}{t}\\
&=\frac{A^q}{a}(1-Q_k^{-a}).
\end{aligned}
\]
For (x=\log Q_k\in[0,\log Q_*]),
\[
1-e^{-ax}=\int_0^x ae^{-as}\,ds
\ge ax e^{-a\log Q_*}=aQ_*^{-a}\log Q_k.
\]
Therefore
\[
I_k\ge A^q Q_*^{-q/3}\log Q_k.
\]
Summing over (k=1,\ldots,N) gives
\[
\|W\|_{L^{3,q}}^q
\ge A^q Q_*^{-q/3}\sum_{k=1}^N\log(V_k/V_{k-1})
=A^q Q_*^{-q/3}\log(V_N/V_0)\to\infty.
\]
This proves the claim. No positive lower bound on the ratio (Q_k) is needed; bounded upper scale ratio and unbounded cumulative volume suffice.

## Why this strengthens the constant-ratio lemma

The earlier geometric-shell argument assumes one fixed ratio (Q>1). The present statement permits arbitrary nondecreasing shell volumes, including ratios (Q_k\downarrow1), provided (Q_k\le Q_*) and (V_k\to\infty). It therefore covers nonuniformly spaced similarity shells without requiring a uniform multiplicative gap.

## Independent finite-energy obstruction

The same hypotheses imply a stronger (L^2) exclusion that does not require the ratio bound:
\[
\int_{E_k}|W|^2\,dx\ge A^2 V_k^{-2/3}|E_k|
=A^2V_k^{1/3}.
\]
Since (V_k\ge V_0>0), summing over infinitely many pairwise disjoint (E_k) gives
\[
\int_{\mathbb R^3}|W|^2\,dx
\ge A^2\sum_{k=1}^\infty V_k^{1/3}=\infty.
\]
Thus a persistent critical-amplitude lower bound on disjoint expanding-volume regions cannot itself be a finite-energy velocity field. A finite-energy reconstruction must terminate, weaken, or otherwise alter the profile tail before the corresponding regions extend indefinitely. This is a necessary matching condition, not an obstruction to local similarity profiles.

## Navier–Stokes interpretation and limitations

If a candidate DSS or asymptotically DSS profile supplies disjoint regions whose measures grow without bound at a uniformly bounded multiplicative rate, together with a critical-amplitude lower bound (A V_k^{-1/3}), then it cannot belong to any finite (L^{3,q}) space. The profile may still be weak-(L^3); the lemma does not rule out weak-(L^3) tails.

The hypotheses must be established for an actual profile or validated certificate. This lemma does not solve the profile PDE, establish pressure compatibility, produce a smooth finite-energy initial datum, or prove that the physical Navier–Stokes evolution tracks the profile.

## Reproducibility

Run `python3 research/check_dss_variable_ratio_lorentz_obstruction.py`. The checker uses exact rational arithmetic for the (q=3) shell integral and its rational logarithmic lower bound.
