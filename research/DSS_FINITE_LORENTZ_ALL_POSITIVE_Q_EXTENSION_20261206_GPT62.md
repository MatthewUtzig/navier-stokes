# Finite-Lorentz endpoint obstruction for every positive q

**Date:** 2026-12-06
**Status:** rigorous extension of the conditional shell lemma; not a profile construction or a Navier–Stokes blow-up theorem.

## Statement

Let pairwise disjoint measurable sets \(E_k\subset\mathbb R^3\), \(k\ge k_0\), satisfy
\[
|E_k|=V_0 Q^k,\qquad |W(x)|\ge A Q^{-k/3}\quad(x\in E_k),
\]
where \(Q>1\), \(A,V_0>0\). Then
\[
W\notin L^{3,q}(\mathbb R^3)\qquad\text{for every }0<q<\infty.
\]
This includes the quasi-Banach Lorentz range \(0<q<1\), not only the normed range \(q\ge1\).

## Proof

Use the rearrangement convention
\[
\|W\|_{L^{3,q}}^q
=\int_0^\infty [t^{1/3}W^*(t)]^q\,\frac{dt}{t},
\qquad 0<q<\infty.
\]
For \(t\in[V_0Q^{k-1},V_0Q^k)\), we have \(t<|E_k|\), so
\[
W^*(t)\ge A Q^{-k/3}.
\]
Therefore each disjoint logarithmic interval contributes
\[
\begin{aligned}
I_k
&:=\int_{V_0Q^{k-1}}^{V_0Q^k}
[t^{1/3}W^*(t)]^q\,\frac{dt}{t}\\
&\ge A^q Q^{-kq/3}
\int_{V_0Q^{k-1}}^{V_0Q^k}t^{q/3}\,\frac{dt}{t}\\
&=A^q Q^{-kq/3}\frac{3}{q}
\left[(V_0Q^k)^{q/3}-(V_0Q^{k-1})^{q/3}\right]\\
&=\frac{3}{q}(A V_0^{1/3})^q(1-Q^{-q/3})>0.
\end{aligned}
\]
The lower bound is independent of \(k\). Summing over infinitely many disjoint intervals gives
\[
\|W\|_{L^{3,q}}^q=\infty.
\]
No convexity or norm triangle inequality is used, so the proof applies unchanged when \(0<q<1\).

## Exact-rational support

For rational \(Q>1\), the checker verifies \(1-Q^{-1/3}>0\) through the equivalent integer/rational inequality \(Q>1\), and checks positivity of the simpler base \(A V_0^{1/3}\) through its cube \(A^3V_0>0\). The proof itself supplies positivity for every real \(q>0\); the finite checker does not numerically approximate noninteger powers.

## Navier–Stokes interpretation and limitations

This strengthens only the function-space conclusion of a conditional geometric-shell hypothesis. It does not prove that a discretely self-similar profile exists, that its coefficient has the required nonzero lower bound, that it solves the full profile PDE with compatible pressure, or that a smooth finite-energy physical solution tracks it. In particular, failure of every finite-\(q\) Lorentz class is not itself a finite-time blow-up theorem.

The result does clarify the endpoint distinction: a scale-neutral \(r^{-1}\) tail can be compatible with weak \(L^3=L^{3,\infty}\) while lying outside every \(L^{3,q}\) with finite positive \(q\).
