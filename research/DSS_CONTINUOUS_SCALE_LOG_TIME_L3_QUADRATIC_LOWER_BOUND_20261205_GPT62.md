# Continuous-scale DSS transfer: quadratic logarithmic-time critical-\(L^3\) lower bound

**Date:** 2026-12-05  
**Status:** conditional analytic theorem; it improves the discrete-window lower-bound coefficient but does not construct a DSS profile or prove the missing numerical certificate.

## 1. Setup and hypotheses

Let \(W(s,y)\) be a smooth backward discretely self-similar profile with period \(P>0\), periodic up to a fixed orthogonal map \(Q\in O(3)\):
\[
W(s+P,y)=QW(s,Q^{-1}y).
\]
Fix \(R_*\ge1\). For \(r>0\), define the expanding annulus and its profile mass by
\[
A_r=\{y:R_*<|y|<R_*e^r\},\qquad
G_r(s)=\int_{A_r}|W(s,y)|^3\,dy,\qquad
g_r(s)=\frac{G_r(s)}r.
\]
Assume the positive spherical-trace and Type-I profile estimates give constants \(b_3,C_U>0\) such that, for every \(r\ge r_0\),
\[
0\le g_r(s)\le C_U\quad\text{for all }s,
\qquad
\frac1P\int_0^P g_r(s)\,ds\ge b_3.
\tag{1.1}
\]
For the trace construction in the existing DSS positive-measure phase-divergence note, one may take
\[
b_3=\frac{c_3}{P},\qquad C_U=4\pi C_W^3.
\]
The stronger profile decay and canonical pressure normalization needed to activate positive trace are discussed in that note and in the no-log DSS pressure-gradient cancellation note.

Let \(u(t,x)\) be a finite-energy solution on \([0,T)\), and set
\[
t(\sigma)=T(1-e^{-\sigma}),\qquad
U(\sigma,y)=\sqrt{T-t(\sigma)}\,
u\!\left(t(\sigma),x_0+\sqrt{T-t(\sigma)}\,y\right).
\]
Assume the global similarity-time tracking estimate
\[
\|\nabla_y(U(\sigma)-W(\sigma))\|_{L^2(\mathbb R^3)}
\le C_{\rm st}e^{-\kappa\sigma},
\qquad \sigma\ge\sigma_0,
\tag{1.2}
\]
for a fixed \(0<\kappa<1/4\). The constant \(C_{\rm st}\) may depend on \(\kappa\).

The three-dimensional Sobolev inequality and critical scaling give
\[
\|U(\sigma)-W(\sigma)\|_{L^6}
\le C_S C_{\rm st}e^{-\kappa\sigma},
\qquad
\|U(\sigma)\|_{L^3_y}=\|u(t(\sigma))\|_{L^3_x}.
\tag{1.3}
\]

## 2. Synchronizing every continuous annulus scale

For each real \(r\ge r_0\), define
\[
I_r=\left[\frac{r}{2\kappa},\frac{r}{2\kappa}+P\right)
\]
and, for \(s\in[0,P)\), choose the unique integer
\[
m_r(s)=\left\lceil\frac{r/(2\kappa)-s}{P}\right\rceil,
\qquad
\sigma_r(s)=s+m_r(s)P.
\tag{2.1}
\]
Then
\[
\frac{r}{2\kappa}\le\sigma_r(s)<\frac{r}{2\kappa}+P.
\]
The map \(s\mapsto\sigma_r(s)\) is a piecewise translation from \([0,P)\) onto \(I_r\), preserving Lebesgue measure. Relative periodicity up to \(Q\) preserves radial annuli and Euclidean norms, so
\[
\|W(\sigma_r(s))\|_{L^3(A_r)}^3=G_r(s)=r g_r(s).
\tag{2.2}
\]

Since \(|A_r|\le(4\pi/3)R_*^3e^{3r}\), (1.2)–(1.3) imply
\[
\begin{aligned}
\|U(\sigma_r(s))-W(\sigma_r(s))\|_{L^3(A_r)}
&\le |A_r|^{1/6}C_SC_{\rm st}e^{-\kappa\sigma_r(s)}\\
&\le C_0e^{r/2-\kappa\sigma_r(s)}
\le C_0,
\end{aligned}
\tag{2.3}
\]
where
\[
C_0=C_SC_{\rm st}(4\pi/3)^{1/6}R_*^{1/2}.
\]
The key point is that the tracking error is bounded uniformly in the annulus scale \(r\).

For \(x,C\ge0\),
\[
(x-C)_+^3\ge x^3-3Cx^2.
\tag{2.4}
\]
Apply (2.4) with \(x=(r g_r(s))^{1/3}\), use the reverse triangle inequality, and then use \(g_r\le C_U\):
\[
\begin{aligned}
\|U(\sigma_r(s))\|_{L^3(A_r)}^3
&\ge r g_r(s)-3C_0r^{2/3}g_r(s)^{2/3},\\
\int_{I_r}\|U(\sigma)\|_{L^3(A_r)}^3\,d\sigma
&\ge P b_3r-3P C_0C_U^{2/3}r^{2/3}.
\end{aligned}
\tag{2.5}
\]
Because the global \(L^3\) norm dominates its restriction to \(A_r\), define
\[
F(\sigma)=\|u(t(\sigma))\|_{L^3_x}^3
=\|U(\sigma)\|_{L^3_y}^3
\]
and obtain the same lower bound with \(F\) in place of the annular norm.

## 3. Continuous-scale Fubini argument

Integrate (2.5) over every real scale \(r\in[r_0,R]\):
\[
\begin{aligned}
\int_{r_0}^{R}\int_{I_r}F(\sigma)\,d\sigma\,dr
\ge{}&\frac{Pb_3}{2}(R^2-r_0^2)\\
&-\frac{9P C_0C_U^{2/3}}5(R^{5/3}-r_0^{5/3}).
\end{aligned}
\tag{3.1}
\]

For fixed \(\sigma\), the condition \(\sigma\in I_r\) is equivalent, up to endpoints, to
\[
2\kappa(\sigma-P)<r\le2\kappa\sigma.
\]
Consequently the set of scales \(r\in[r_0,R]\) whose window contains \(\sigma\) has length at most \(2\kappa P\). Tonelli's theorem therefore gives
\[
\int_{r_0}^{R}\int_{I_r}F(\sigma)\,d\sigma\,dr
\le 2\kappa P
\int_{r_0/(2\kappa)}^{R/(2\kappa)+P}F(\sigma)\,d\sigma.
\tag{3.2}
\]
Combining (3.1) and (3.2),
\[
\boxed{
\begin{aligned}
\int_{r_0/(2\kappa)}^{R/(2\kappa)+P}F(\sigma)\,d\sigma
\ge{}&\frac{b_3}{4\kappa}(R^2-r_0^2)\\
&-\frac{9C_0C_U^{2/3}}{10\kappa}
(R^{5/3}-r_0^{5/3}).
\end{aligned}}
\tag{3.3}
\]
Set \(\Sigma=R/(2\kappa)+P\), so \(R=2\kappa(\Sigma-P)\). The error is \(O_\kappa(\Sigma^{5/3})=o(\Sigma^2)\), while the leading term is \(b_3\kappa(\Sigma-P)^2+O_\kappa(1)\). Since \(F\ge0\), this proves
\[
\liminf_{\Sigma\to\infty}
\frac1{\Sigma^2}\int_0^\Sigma
\|u(t(\sigma))\|_3^3\,d\sigma
\ge b_3\kappa.
\]
The estimate holds for every fixed \(\kappa<1/4\). Taking the supremum over such \(\kappa\) yields the main result.

## 4. Main theorem

**Theorem (continuous-scale quadratic logarithmic-time lower bound).**  
Under (1.1)–(1.2), with \(0<\kappa<1/4\) available arbitrarily close to \(1/4\),
\[
\boxed{
\liminf_{\Sigma\to\infty}
\frac1{\Sigma^2}
\int_0^\Sigma
\|u(t(\sigma))\|_{L^3(\mathbb R^3)}^3\,d\sigma
\ge\frac{b_3}{4}.
}
\tag{4.1}
\]
Equivalently, in physical time,
\[
\boxed{
\liminf_{\Sigma\to\infty}
\frac1{\Sigma^2}
\int_0^{t(\Sigma)}
\frac{\|u(t)\|_3^3}{T-t}\,dt
\ge\frac{b_3}{4}.
}
\tag{4.2}
\]
The leading constant is independent of the DSS period \(P\). The period cancels between the length of each phase window and the Fubini overlap multiplicity.

A further consequence is
\[
\boxed{
\limsup_{\sigma\to\infty}
\frac{\|u(t(\sigma))\|_3^3}{\sigma}
\ge\frac{b_3}{2}.
}
\tag{4.3}
\]
Indeed, if the limsup were smaller than \(b_3/2\), integration of the resulting eventual linear upper bound would contradict (4.1).

Finally, the Sobolev embedding \(\dot H^{1/2}(\mathbb R^3)\hookrightarrow L^3(\mathbb R^3)\), with constant \(C_{1/2\to3}\), gives
\[
\boxed{
\liminf_{\Sigma\to\infty}
\frac1{\Sigma^2}
\int_0^\Sigma
\|u(t(\sigma))\|_{\dot H^{1/2}}^3\,d\sigma
\ge\frac{b_3}{4C_{1/2\to3}^3}.
}
\tag{4.4}
\]
Thus the same conditional construction forces quadratic logarithmic-time growth of a scale-critical Sobolev quantity.

## 5. Why this improves the discrete-window argument

A discrete selection of disjoint windows incurs the spacing factor
\[
M=\lfloor2\kappa P\rfloor+1,
\]
and a threshold argument incurs an additional phase-density loss. The continuous-scale proof integrates over all real annulus radii and uses Fubini to bound the overlap multiplicity by exactly \(2\kappa P\). The factor \(P\) then cancels, and the full phase-average lower bound \(b_3\) is retained.

The improvement is conditional on the same profile-average and expanding-annulus tracking hypotheses. It does not strengthen the profile-existence theorem or verify the missing numerical certificate.

## 6. Proof boundary and outstanding obligations

This result requires all of the following:

1. A nonzero DSS profile with the stated positive spherical trace and Type-I upper bound, giving (1.1) for every sufficiently large real \(r\).
2. The uniform global \(\dot H^1\) tracking estimate (1.2), not merely convergence on fixed compact sets.
3. The ability to synchronize every expanding annulus with a full similarity-period window.
4. The canonical profile/pressure assumptions needed for the positive-trace theorem.
5. A finite-energy physical solution for which the global \(L^3\) and \(\dot H^{1/2}\) quantities are defined on compact subintervals of \([0,T)\).

The theorem does **not** construct \(W\), establish the Alpöge–Buckmaster certificate, or independently prove the profile-to-solution stability theorem. It is a sharper quantitative consequence if those inputs hold.
