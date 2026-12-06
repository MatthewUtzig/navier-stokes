# Variable-shell Lorentz obstruction with vanishing relative gaps

**Date:** 2026-12-06  
**Status:** conditional theorem; exact-rational finite-prefix regression. This removes the uniform multiplicative volume-gap assumption from the all-finite-q shell obstruction. It is not a Navier–Stokes blow-up theorem.

## Theorem

Fix any finite real q>0. Let E_k be pairwise disjoint measurable subsets of R^3 with finite positive measures V_k=|E_k|, where V_k is strictly increasing and V_k tends to infinity. Suppose that for each k:

- |W(x)|>=a_k for almost every x in E_k;
- a_k V_k^(1/3)>=c>0, with c independent of k.

Then, with
\[
\|W\|_{L^{3,q}}^q=\int_0^\infty[t^{1/3}W^*(t)]^q\,\frac{dt}{t},
\]
one has
\[
\|W\|_{L^{3,q}}^q
\ge c^q\min\{1,3/q\}
\sum_{k\ge k_0+1}\left(1-\frac{V_{k-1}}{V_k}\right)
=\infty.
\]
No uniform lower bound on the relative shell gap is needed. The result includes 0<q<1 in the Lorentz quasi-norm convention.

## Proof

Set r_k=V_(k-1)/V_k in (0,1). On the disjoint intervals [V_(k-1),V_k), rearrangement gives W*(t)>=a_k. Therefore
\[
I_k\ge\frac3q c^q(1-r_k^{q/3})
\ge c^q\min\{1,3/q\}(1-r_k),
\]
where the second inequality is the tangent-line bound for 0<q<=3 and r_k^(q/3)<=r_k for q>=3.

It remains to prove that sum_k(1-r_k) diverges. The product telescopes:
\[
\prod_{k=k_0+1}^{n}r_k=\frac{V_{k_0}}{V_n}\longrightarrow0.
\]
Suppose instead that sum_k(1-r_k)<infinity. Then r_k tends to 1, so r_k>=1/2 for all sufficiently large k. For r in [1/2,1),
\[
-\log r=\int_r^1\frac{ds}{s}\le2(1-r).
\]
Hence sum_k(-log r_k) would converge, forcing the infinite product of r_k to be strictly positive. This contradicts its telescoping limit zero. Thus sum_k(1-r_k)=infinity, and summing the disjoint-interval lower bounds proves the theorem.

## Significance and limitations

This replaces the earlier uniform condition V_(k-1)/V_k<=rho<1 by only V_k tending to infinity. Shells may become arbitrarily thin in relative volume, provided their cumulative relative gaps do not become summable—which follows automatically from unbounded cumulative volume.

For Navier–Stokes, the difficult step remains proving the whole-set lower bound |W|>=a_k and scale-invariant product a_k V_k^(1/3)>=c for an actual candidate profile or physical solution. Pointwise samples are insufficient. The theorem is a conditional function-space obstruction, not profile existence, solution tracking, or finite-time blow-up.
