# Solenoidal finite-energy cutoffs for an \(r^{-1}\) DSS core

**Task:** NS-07-S2 (solenoidal localized-core / outer-tail gluing)  
**Date:** 2026-12-06  
**Status:** conditional construction of divergence-free finite-energy truncations with quantitative \(\dot H^1\) approximation. This is not a nonlinear evolution-stability theorem or a finite-time blow-up result.

## 1. Assumptions and cutoff

Let \(u:\mathbb R^3\to\mathbb R^3\) be smooth and divergence-free, with
\[
|u(x)|\le C_0(1+|x|)^{-1},\qquad
|\nabla u(x)|\le C_1(1+|x|)^{-2}.
\tag{1.1}
\]
Choose a smooth radial \(\chi_R\) satisfying
\[
0\le\chi_R\le1,\quad
\chi_R=1\text{ on }B_R,\quad
\chi_R=0\text{ outside }B_{2R},\quad
|\nabla\chi_R|\le C_\chi/R.
\]
Let \(A_R=B_{2R}\setminus\overline{B_R}\) and
\[
f_R=\nabla\cdot(\chi_Ru)=\nabla\chi_R\cdot u.
\]
Then \(f_R\in C^\infty_0(A_R)\) and
\[
\int_{A_R}f_R\,dx
=\int_{\mathbb R^3}\nabla\cdot(\chi_Ru)\,dx=0.
\tag{1.2}
\]
The mean-zero compatibility condition permits application of a Bogovskii right inverse of divergence on the smooth connected annulus.

## 2. Bogovskii correction

Let \(\mathcal B_R\) be a Bogovskii operator on \(A_R\), and set
\[
b_R=\mathcal B_R f_R,\qquad
\nabla\cdot b_R=f_R,\qquad b_R\in W^{1,q}_0(A_R)^3.
\]
The annuli \(A_R\) are dilates of a fixed smooth annulus, so the scaled Bogovskii estimates have constants independent of \(R\):
\[
\|\nabla b_R\|_{L^q(A_R)}
\le C_q\|f_R\|_{L^q(A_R)},\qquad
\|b_R\|_{L^q(A_R)}
\le C_q R\|f_R\|_{L^q(A_R)}.
\tag{2.1}
\]
From (1.1),
\[
\|f_R\|_{L^q(A_R)}
\le \frac{C_\chi}{R}\|u\|_{L^q(A_R)}
\le C C_0 R^{3/q-2}.
\tag{2.2}
\]
In particular, for \(q=2\),
\[
\|\nabla b_R\|_2\le C C_0R^{-1/2},\qquad
\|b_R\|_2\le C C_0R^{1/2}.
\tag{2.3}
\]
Fix any \(q>3\). Morrey's inequality on the dilated annulus, combined with (2.1)–(2.2), gives
\[
\|b_R\|_\infty
\le C_q R^{1-3/q}\|\nabla b_R\|_q
\le C_q C_0R^{-1}.
\tag{2.4}
\]
The constants depend on \(q\), the fixed annulus geometry, and the cutoff profile, but not on \(R\).

## 3. A compactly supported solenoidal approximation

Define
\[
u_R=\chi_Ru-b_R,
\]
where \(b_R\) is extended by zero outside \(A_R\). Then
\[
\nabla\cdot u_R=f_R-f_R=0,\qquad
u_R=u\text{ on }B_R,\qquad
\operatorname{supp}u_R\subseteq\overline{B_{2R}}.
\tag{3.1}
\]
For smooth data, the Bogovskii construction can be chosen smooth, so \(u_R\) is a smooth compactly supported divergence-free field. In particular \(u_R\in L^2\cap\dot H^1\) and is admissible as finite-energy initial data.

The correction has the bounds
\[
\|b_R\|_2^2\le C C_0^2R,\qquad
\|\nabla b_R\|_2^2\le C C_0^2/R,\qquad
\|b_R\|_\infty\le C C_0/R.
\tag{3.2}
\]
Thus the solenoidal correction has small homogeneous-gradient cost but an \(L^2\) cost of order \(R\), consistent with the \(r^{-1}\) tail.

## 4. Quantitative \(\dot H^1\) approximation

Since
\[
u-u_R=(1-\chi_R)u+b_R,
\]
we have
\[
\nabla((1-\chi_R)u)
=(1-\chi_R)\nabla u-u\otimes\nabla\chi_R.
\]
The derivative envelope gives
\[
\int_{|x|\ge R}|\nabla u|^2\,dx
\le C C_1^2\int_R^\infty r^{-2}\,dr
\le C C_1^2/R.
\]
On the annulus,
\[
\int_{A_R}|u|^2|\nabla\chi_R|^2\,dx
\le C C_0^2R^{-2}\cdot R^{-2}\cdot R^3
\le C C_0^2/R.
\]
Combining these with (2.3),
\[
\boxed{
\|\nabla(u-u_R)\|_2^2
\le C(C_0^2+C_1^2)R^{-1}.
}
\tag{4.1}
\]
Therefore \(u_R\to u\) in \(\dot H^1\), at rate \(O(R^{-1/2})\), despite the fact that \(u\) itself need not have finite kinetic energy.

Also, using (1.1), (2.3), and the support of \(u_R\),
\[
\|u_R\|_2^2\le C(C_0^2)R
\tag{4.2}
\]
(up to the fixed local contribution if the envelope is stated only outside a unit ball). Each truncation has finite energy, but the energy need not be uniformly bounded as \(R\to\infty\).

## 5. Pressure and heat-tail estimates survive the solenoidal correction

Let \(F_R=u\otimes u-u_R\otimes u_R\). It vanishes on \(B_R\). On \(A_R\), (1.1) and (2.4) imply
\[
|F_R|\le C C_0^2R^{-2}\le C C_0^2|x|^{-2};
\]
outside \(B_{2R}\), \(u_R=0\) and the same bound follows directly from (1.1). Thus
\[
|F_R(x)|\le C C_0^2|x|^{-2}\mathbf 1_{\{|x|\ge R\}}.
\tag{5.1}
\]
For \(x\in B_{R/2}\), the local part of the Riesz pressure kernel again cancels and \(|x-y|\ge|y|/2\). Hence
\[
\boxed{
|p[u](x)-p[u_R](x)|\le C C_0^2R^{-2},\qquad
|\nabla p[u](x)-\nabla p[u_R](x)|\le C C_0^2R^{-3}.
}
\tag{5.2}
\]
Likewise \(u-u_R\) is supported outside \(B_R\) and, by (1.1) and (2.4), has \(L^\infty\) size at most \(C C_0/R\). Therefore
\[
\boxed{
\|e^{t\Delta}(u-u_R)\|_{L^\infty(B_{R/2})}
\le \frac{C C_0}{R}\exp\!\left(-\frac{R^2}{Ct}\right).
}
\tag{5.3}
\]
These are initial-field pressure and linear heat estimates; they do not assert that the nonlinear evolutions remain close.

## 6. Compatibility with the positive-trace \(L^p\) obstruction

For a phase in the positive-measure infinite-\(L^3\) set, \(u_R=u\) on \(B_R\), so
\[
\|u_R\|_3^3\ge\int_{B_R}|u|^3\,dx.
\]
The positive-trace estimate gives logarithmic growth of this lower bound as \(R\to\infty\). The correction itself satisfies
\[
\|b_R\|_3^3\le \|b_R\|_\infty\|b_R\|_2^2\le C C_0^3,
\]
so it cannot remove the core's logarithmic \(L^3\) divergence. Thus the solenoidal finite-energy truncations approximate the profile in \(\dot H^1\), but not in the critical \(L^3\) norm on those phases.

This is a concrete topology split: finite-energy, divergence-free approximants exist with small \(\dot H^1\) error, while critical-\(L^3\) convergence fails.

## 7. What remains for blow-up

This construction supplies admissible divergence-free finite-energy approximants, but not a blow-up solution. The missing theorem is a nonlinear localized stability result showing that the Navier–Stokes solution from \(u_R\) shadows the candidate core up to the proposed singular time, with errors controlled uniformly as \(R\to\infty\). It must handle the nonlinear Duhamel term, evolved pressure, exterior envelope, and core-boundary flux.

The Type-I envelopes (1.1) are assumptions on the comparison field. The existence of a nonzero profile, the external Appendix B certificate, its interval verification, and the physical finite-time blow-up conclusion remain open.

## 8. Evidence boundary

The argument uses the standard Bogovskii right inverse on a fixed smooth annulus, its scale-invariant \(W^{1,q}\) estimates, Morrey embedding for \(q>3\), the stated pointwise envelopes, Riesz kernel bounds, and the Gaussian heat kernel. It does not verify the invoked PDE hypotheses or prove nonlinear stability. No P=NP implication is used.
