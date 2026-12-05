# Radial trace–enstrophy decomposition for DSS profiles

**Date:** 2026-12-05  
**Status:** Exact conditional identity; proof by integration by parts.

## 1. Setup

Let \(W(s,y)\) be a smooth relative-periodic backward-similarity profile with period \(P\), satisfying
\[
|W(s,y)|\lesssim(1+|y|)^{-1},
\qquad
|\nabla W(s,y)|\lesssim(1+|y|)^{-2}.
\]
Assume the period-averaged spherical trace
\[
S(r):=\int_0^P\int_{\mathbb S^2}
 |rW(s,r\theta)|^2\,d\theta\,ds
\]
is finite and bounded as \(r\to\infty\). In the blowup-profile application, the stronger trace law is
\[
S(r)=\Lambda+O(r^{-2}),\qquad \Lambda>0.
\]

Write the period-mean enstrophy as
\[
\overline{\mathcal G}
:=\frac1P\int_0^P\int_{\mathbb R^3}
 |\nabla W(s,y)|^2\,dy\,ds.
\]
Let \(\mathfrak R_{\rm ren}=4\nu\overline{\mathcal G}\), as given by the period-averaged renormalized-energy identity.

## 2. Exact radial identity

For \(r>0\), set
\[
g(s,r,\theta):=rW(s,r\theta).
\]
Then
\[
\partial_rW=\frac1r\left(\partial_rg-\frac gr\right)
\]
and, componentwise,
\[
r^2|\partial_rW|^2
=\left|\partial_rg-\frac gr\right|^2
=|\partial_rg|^2-\partial_r\left(\frac{|g|^2}{r}\right).
\]
The tail bound makes \(g\) uniformly bounded, so
\[
\frac{|g(s,R,\theta)|^2}{R}\longrightarrow0
\qquad(R\to\infty).
\]
Integrating the identity over \(r\in[R_0,\infty)\), then over \(s,\theta\), gives
\[
\begin{aligned}
&\frac1P\int_0^P\int_{\mathbb S^2}\int_{R_0}^{\infty}
 r^2|\partial_rW|^2\,dr\,d\theta\,ds\\
&\quad=
\frac{S(R_0)}{P R_0}
+\frac1P\int_0^P\int_{\mathbb S^2}\int_{R_0}^{\infty}
 |\partial_r(rW)|^2\,dr\,d\theta\,ds.
\end{aligned}
\]
In spherical coordinates,
\[
\int_{\mathbb R^3}|\nabla W|^2\,dy
=\int_0^\infty\int_{\mathbb S^2}
 \left(r^2|\partial_rW|^2+|\nabla_{\mathbb S^2}W|^2\right)
 \,d\theta\,dr,
\]
where \(\nabla_{\mathbb S^2}\) differentiates the Cartesian components of \(W(r\theta)\) tangentially on the unit sphere.

Splitting the enstrophy at \(R_0\) therefore gives the exact decomposition
\[
\boxed{
\begin{aligned}
\overline{\mathcal G}
={}&\frac{S(R_0)}{P R_0}\\
&+\frac1P\int_0^P\int_{|y|<R_0}
 |\nabla W|^2\,dy\,ds\\
&+\frac1P\int_0^P\int_{\mathbb S^2}\int_{R_0}^{\infty}
 \left(
 |\partial_r(rW)|^2+
 |\nabla_{\mathbb S^2}W|^2
 \right)\,dr\,d\theta\,ds .
\end{aligned}}
\]
Every term on the right is nonnegative.

## 3. Consequences for the renormalized energy

Using \(\mathfrak R_{\rm ren}=4\nu\overline{\mathcal G}\), for every \(R_0>0\),
\[
\boxed{\displaystyle
\mathfrak R_{\rm ren}\ge
\frac{4\nu}{P}\frac{S(R_0)}{R_0}.}
\]
Consequently,
\[
\boxed{\displaystyle
\mathfrak R_{\rm ren}\ge
\frac{4\nu}{P}\sup_{r>0}\frac{S(r)}r.}
\]
If \(W\) is smooth at the origin, \(S(r)=O(r^2)\) as \(r\downarrow0\). If the spherical trace law holds with finite \(\Lambda\), then \(S(r)/r\to0\) as \(r\to\infty\). Thus, when \(\Lambda>0\), \(S(r)/r\) has a strictly positive maximum at a finite radius.

The inequality is quantitative: an interval-certified candidate profile must satisfy this lower bound at every certified radius \(R_0\).

## 4. Interpretation and limitations

- This is a kinematic radial decomposition of the enstrophy; it does not require the Navier–Stokes profile equation once the renormalized-energy identity has been established.
- The boundary contribution \(S(R_0)/(P R_0)\) is exact, not an asymptotic estimate.
- The two remaining terms measure interior enstrophy and the radial/angular variation of \(rW\) in the exterior.
- The result supplies an independent consistency check for a proposed DSS profile and a positive lower bound for its renormalized energy.
- It does not establish existence of a profile, finite-energy matching, or blowup for the original unforced equations.

The key certificate inequality is
\[
P\,\mathfrak R_{\rm ren}\ \ge\
4\nu\,\frac{S(R_0)}{R_0}
\qquad\text{for every }R_0>0.
\]
