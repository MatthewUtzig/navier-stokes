# Lorentz-endpoint half-power weight for DSS profile enstrophy

**Date:** 2026-12-05  
**Status:** Conditional weighted identity/estimate for the smooth Alpöge–Buckmaster profile class. This is a new endpoint extension of the weighted enstrophy diagnostics; it is not a profile construction, certificate verification, or blow-up theorem.

## 1. Setup and profile class

Let \(W(s,y)\) be a smooth divergence-free backward-similarity profile on
\(\mathbb R^3\times\mathbb R\), with vorticity
\(\Omega=\nabla\times W\) and strain
\(S=(\nabla W+\nabla W^{\mathsf T})/2\). Assume relative periodicity
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q\in O(3),
\]
and the derivative bounds used in the smooth profile class:
\[
|D_y^jW(s,y)|\le C_j(1+|y|)^{-1-j},\qquad j=0,1,2.
\tag{1}
\]
The bounds are uniform in \(s,y\). In particular,
\[
|\Omega(s,y)|\lesssim(1+|y|)^{-2},\qquad
|\nabla\Omega(s,y)|\lesssim(1+|y|)^{-3}.
\tag{2}
\]
Thus \(\sup_s\|\Omega(s)\|_2<\infty\), and
\(\sup_s\|\nabla\Omega(s)\|_2<\infty\). The decaying divergence-free
representative satisfies \(W(s)\in\dot H^1\).

The result below applies to this smooth profile class. It must not be
applied to the weaker profile class before the paper's smoothness upgrade
and the corresponding derivative bounds have been established.

## 2. Half-power radial weight

For \(R>0\), set
\[
\phi_R(y)=\left(1+\frac{|y|^2}{R^2}\right)^{1/4},
\qquad t=\frac{|y|^2}{R^2}.
\tag{3}
\]
Then
\[
\frac{y\cdot\nabla\phi_R}{\phi_R}
=\frac12\frac{t}{1+t},
\qquad
\frac{\phi_R-y\cdot\nabla\phi_R}{\phi_R}
=1-\frac12\frac{t}{1+t}\ge\frac12.
\tag{4}
\]
A direct radial differentiation gives
\[
\frac{\Delta\phi_R}{\phi_R}
=\frac{1}{2R^2}\frac{3+\frac32t}{(1+t)^2}
\le\frac{3}{2R^2}.
\tag{5}
\]
The last scalar function is decreasing for \(t\ge0\).

Define
\[
E_R=\overline{\int_{\mathbb R^3}\phi_R|\Omega|^2},\qquad
D_R=\overline{\int_{\mathbb R^3}\phi_R|\nabla\Omega|^2},
\tag{6}
\]
where the bar denotes average over one similarity period. From (2), the
radial tails of these integrals are respectively \(O(r^{-3/2})\) and
\(O(r^{-7/2})\), so both are finite. The weighted stretching integral is
also absolutely convergent.

## 3. The endpoint Lorentz flux estimate

The endpoint is \(\alpha=1/2\) for the power weight
\((1+|y|^2/R^2)^{\alpha/2}\). At this exponent,
\(\nabla\phi_R\) is generally not in strong \(L^6\), but it is in weak
\(L^6\).

Indeed,
\[
|\nabla\phi_R(y)|
=\frac{|y|}{2R^2}\left(1+\frac{|y|^2}{R^2}\right)^{-3/4}
\le \frac{1}{2\sqrt{R|y|}}.
\tag{7}
\]
Consequently
\[
\{|\nabla\phi_R|>\lambda\}
\subset B_{(4R\lambda^2)^{-1}},
\]
and, with
\(\|g\|_{L^{6,\infty}}=\sup_{\lambda>0}
\lambda|\{|g|>\lambda\}|^{1/6}\),
\[
\boxed{
\|\nabla\phi_R\|_{L^{6,\infty}}
\le \frac12\left(\frac{4\pi}{3}\right)^{1/6}R^{-1/2}.
}
\tag{8}
\]

Use the Lorentz Sobolev interpolation estimate
\[
\|\Omega\|_{L^{3,2}}
\le C_{\rm GN}\|\Omega\|_2^{1/2}
                    \|\nabla\Omega\|_2^{1/2},
\tag{9}
\]
the product inclusion
\(L^{3,2}\cdot L^{3,2}\subset L^{3/2,1}\), and Lorentz Hölder
\[
L^{6,\infty}\cdot L^{3/2,1}\subset L^{6/5,1},
\qquad
L^{6,\infty}\cdot L^{6/5,1}\subset L^1.
\tag{10}
\]
For divergence-free \(W\in\dot H^1(\mathbb R^3)\), Plancherel gives
\[
\|\nabla W\|_2=\|\nabla\times W\|_2=\|\Omega\|_2,
\]
and ordinary Sobolev gives
\(\|W\|_{6,\infty}\le\|W\|_6\le C_S\|\Omega\|_2\).
The Lorentz product inequality makes the intermediate step explicit:
\[
\begin{aligned}
\|W|\Omega|^2\|_{L^{6/5,1}}
&\lesssim \|W\|_{L^{6,\infty}}\|\Omega\|_{L^{3,2}}^2\\
&\lesssim \|\Omega\|_2^2\|\nabla\Omega\|_2.
\end{aligned}
\]
Pairing this with \(\nabla\phi_R\in L^{6,\infty}\) using (8)–(10) yields
\[
\left|\int W\cdot\nabla\phi_R\,|\Omega|^2\right|
\le C_{\rm end}R^{-1/2}
       \|\Omega\|_2^2\|\nabla\Omega\|_2,
\tag{11}
\]
where \(C_{\rm end}\) is independent of \(R,s,\nu\). In particular, if
\[
B_*=\sup_s\|\Omega(s)\|_2^2,\qquad
A=\overline{\|\nabla\Omega\|_2^2},
\]
then
\[
\boxed{
\overline{\left|\int W\cdot\nabla\phi_R|\Omega|^2\right|}
\le C_{\rm end}R^{-1/2}B_*\sqrt A.
}
\tag{12}
\]
No pointwise \(C_W/(1+|y|)\) estimate is used in this flux bound;
the profile class supplies the Sobolev and vorticity regularity instead.

## 4. Weighted enstrophy identity and coercivity

The similarity vorticity equation is
\[
\partial_s\Omega+(W+y/2)\cdot\nabla\Omega
=(\Omega\cdot\nabla)W-\Omega+\nu\Delta\Omega.
\tag{13}
\]
Multiply by \(\phi_R\Omega\), integrate in space, and average over one
period. Since \(\phi_R\) is radial, all scalar weighted integrals are
invariant under the orthogonal recurrence, so the averaged time derivative
vanishes. The exact identity is
\[
\begin{aligned}
\overline{\int\phi_R\,\Omega\cdot S\Omega}
={}&\nu D_R
+\frac14\overline{\int(\phi_R-y\cdot\nabla\phi_R)|\Omega|^2}\\
&-\frac{\nu}{2}\overline{\int\Delta\phi_R|\Omega|^2}
-\frac12\overline{\int W\cdot\nabla\phi_R|\Omega|^2}.
\end{aligned}
\tag{14}
\]
The decay (1) justifies the integrations by parts, for example by first
inserting a compact radial cutoff and then sending its radius to infinity.

Using (4), (5), and (12), we obtain
\[
\boxed{
\begin{aligned}
\overline{\int\phi_R\,\Omega\cdot S\Omega}
\ge{}&\nu D_R
+\left(\frac18-\frac{3\nu}{4R^2}\right)E_R\\
&-\frac{C_{\rm end}}{2R^{1/2}}B_*\sqrt A.
\end{aligned}}
\tag{15}
\]
In particular, the weighted-enstrophy coefficient is positive whenever
\[
\boxed{R^2>6\nu.}
\tag{16}
\]

## 5. What is improved

1. The growing power weight reaches the critical endpoint \(\alpha=1/2\),
   where the previous strong-\(L^6\) flux proof stopped.
2. The endpoint is handled by weak-\(L^6\) control of the weight gradient
   and the dual \(L^{6/5,1}\) Lorentz product.
3. The weight grows like \(r^{1/2}\), so it retains more far-field
   information than a logarithmic weight.
4. The velocity-flux estimate uses Sobolev control and vorticity
   interpolation, not a pointwise velocity-tail constant.
5. For the smooth profile bounds (1), the weighted enstrophy and
   dissipation are finite automatically.

The exact identity (14), with dominated convergence as \(R\to\infty\),
recovers the unweighted enstrophy identity. The coarse lower bound (15)
uses the uniform drift estimate \(1/2\) and is not sharp in that limit.

## 6. Limitations and next use

- This is a necessary weighted stretching condition, not a contradiction.
  The left-hand stretching still depends on the unknown profile.
- It does not construct a profile, verify the Appendix B certificate, or
  prove finite-time blow-up.
- It applies to the smooth profile class with (1), not automatically to
  the weaker profile obtained before the regularity upgrade.
- It does not establish the required Lorentz inequalities from scratch;
  it invokes the standard Lorentz Sobolev interpolation and Hölder
  inclusions in (9)–(10).
- A useful next step is to evaluate (15) on the approximate
  Alpöge–Buckmaster profile with validated enclosures for \(E_R,D_R\),
  \(B_*,A\), and the weighted stretching. The missing exact certificate
  remains a separate dependency.

## References for the functional-analytic step

- R. O'Neil, “Convolution operators and \(L(p,q)\) spaces,”
  *Duke Mathematical Journal* 30 (1963), 129–142.
- C. Bennett and R. Sharpley, *Interpolation of Operators*,
  Academic Press, 1988.

These references support the Lorentz product/interpolation tools; they
do not verify the Navier–Stokes profile or its certificate.
