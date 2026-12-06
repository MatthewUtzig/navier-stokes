# Non-geometric critical-tail obstruction in finite Lorentz spaces

**Date:** 2026-12-06  
**Classification:** rigorous conditional rearrangement lemma; not a DSS profile construction or Navier–Stokes blow-up theorem.

## Theorem

Fix (Q>1), (c>0), and a sequence of pairwise disjoint measurable sets (E_k\subset\mathbb R^3), (k\ge1). Write (V_k=|E_k|) and assume

\[
V_k/V_{k-1}\ge Q>1,\qquad A_k^3V_k\ge c>0,
\qquad |W(x)|\ge A_k\quad(x\in E_k).
\]

Here (V_0>0), each (A_k>0), and (W) is measurable. Then for every finite Lorentz exponent (q\in[1,\infty)),

\[
\|W\|_{L^{3,q}}^q
=\int_0^\infty [t^{1/3}W^*(t)]^q\,\frac{dt}{t}
=\infty.
\]

The same conclusion holds for every real (q>0) if the displayed expression is used as a Lorentz quasi-norm.

## Proof

Since (|W|\ge A_k) on a set of measure (V_k), the decreasing rearrangement satisfies (W^*(t)\ge A_k) for every (0<t<V_k). In particular, on the pairwise disjoint intervals ([V_{k-1},V_k)),

\[
\begin{aligned}
J_k
&:=\int_{V_{k-1}}^{V_k}[t^{1/3}W^*(t)]^q\,\frac{dt}{t}\\
&\ge A_k^q\int_{V_{k-1}}^{V_k}t^{q/3-1}\,dt\\
&=\frac3q(A_k^3V_k)^{q/3}
\left[1-(V_{k-1}/V_k)^{q/3}\right]\\
&\ge\frac3q c^{q/3}(1-Q^{-q/3})>0.
\end{aligned}
\]

Summing over infinitely many disjoint intervals proves divergence.

## Why this strengthens the geometric-shell statement

The previous exact-geometric argument assumed (V_k=V_0Q^k) and a fixed amplitude law (A_k=AQ^{-k/3}). The theorem above needs neither exact geometric spacing nor an exact power law. It only requires a uniform lower bound on the volume growth ratio and on the scale-neutral product (A_k^3V_k).

Thus the obstruction survives bounded irregularity in shell placement and amplitude, provided the two uniform inequalities remain valid.

## Exact-rational regression

The companion script checks the cubed per-shell lower bound

\[
J_k^3\ge\frac{27}{q^3}c^q(1-Q^{-q/3})^3
\]

using only `fractions.Fraction` arithmetic for rational (c,Q) and integer q divisible by three. This restriction is only for the exact-rational regression; the analytic theorem holds for every real q>0. It checks actual-shell lower bounds for several rational volume ratios; the infinite divergence is supplied by the proof, not by finite computation.

## Navier–Stokes limitations and next gate

This lemma does **not** establish that any Navier–Stokes profile has such shells. For application to the Alpöge–Buckmaster DSS candidate, independently prove from the actual profile/certificate that:
1. There are disjoint physical or similarity-space shell sets with the required volume growth.
2. The profile has a uniform nonzero lower amplitude on each shell.
3. The product (A_k^3V_k) has a positive uniform lower bound.
4. The relevant norm is the norm required by the target theorem, with the correct domain and time/phase quantifiers.

It also does not rule out weak (L^3), prove failure of a continuation criterion by itself, establish finite energy of a localized reconstruction, or prove finite-time blow-up. The key future challenge is to derive these shell hypotheses from the actual profile equation and certificate rather than assume them.
