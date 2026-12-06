# Variable-shell Lorentz obstruction for every positive q

**Date:** 2026-12-06
**Status:** rigorous extension of the conditional variable-shell theorem; not a profile construction or blow-up theorem.

## Theorem

Let \(E_k\subset\mathbb R^3\) be pairwise disjoint measurable sets with finite measures \(V_k=|E_k|\), indexed by \(k\ge k_0\). Assume
\[
0<V_{k-1}<V_k,\qquad V_{k-1}/V_k\le\rho<1,
\]
and
\[
|W(x)|\ge a_k\quad(x\in E_k),\qquad
a_kV_k^{1/3}\ge c>0.
\]
Then
\[
W\notin L^{3,q}(\mathbb R^3)
\qquad\text{for every }0<q<\infty.
\]
More quantitatively, for every \(N\ge1\),
\[
\|W\|_{L^{3,q}}^q
\ge N\frac{3}{q}c^q(1-\rho^{q/3}).
\tag{1}
\]
This includes \(0<q<1\), where \(L^{3,q}\) is a quasi-Banach space.

## Proof

Since \(|W|\ge a_k\) on a set of measure \(V_k\), the decreasing rearrangement satisfies
\[
W^*(t)\ge a_k,\qquad 0<t<V_k.
\]
On the pairwise disjoint intervals \([V_{k-1},V_k)\),
\[
\begin{aligned}
I_k
&:=\int_{V_{k-1}}^{V_k}[t^{1/3}W^*(t)]^q\,\frac{dt}{t}\\
&\ge a_k^q\int_{V_{k-1}}^{V_k}t^{q/3-1}\,dt\\
&=\frac{3}{q}a_k^q(V_k^{q/3}-V_{k-1}^{q/3})\\
&=\frac{3}{q}(a_kV_k^{1/3})^q
\left(1-(V_{k-1}/V_k)^{q/3}\right)\\
&\ge\frac{3}{q}c^q(1-\rho^{q/3})>0.
\end{aligned}
\]
The last inequality holds for every real \(q>0\), since \(x\mapsto x^{q/3}\) is increasing on \((0,\infty)\). Summing over \(N\) disjoint intervals proves (1). Letting \(N\to\infty\) gives divergence.

The argument uses no triangle inequality, convexity, or exact geometric progression. It therefore applies throughout the positive Lorentz range.

## Exact-rational support and scope

The companion checker verifies the rational hypotheses \(c>0\), \(0<\rho<1\), and positivity of the scale-gap factor's base. It also retains exact rational lower bounds for integer \(q\) and finite shell counts. The analytic proof—not a floating-point test—establishes (1) for every real \(q>0\).

## Navier–Stokes application boundary

For a critical DSS candidate, \(a_kV_k^{1/3}\) is the scale-invariant amplitude-volume product. The result tolerates non-geometric shell radii and varying shell amplitudes, provided a uniform multiplicative volume gap and a uniform positive scale-invariant lower bound hold.

The remaining PDE obligations are unchanged: derive the hypotheses from the actual candidate profile or validated certificate; verify lower bounds on whole measurable subsets rather than sample points; establish pressure and profile-equation compatibility; and prove physical-time transfer with finite-energy localization and error control. This function-space obstruction alone does not construct a singular solution.
