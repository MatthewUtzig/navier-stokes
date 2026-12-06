# Axisymmetric swirl quotient: finite-p energy hierarchy and compression bound

Date: 2026-12-06 UTC
Status: exact conditional identity for smooth, decaying axisymmetric solutions; not a blow-up theorem.

## 1. Conservative five-dimensional equation

Set \(\xi=u^\theta/r\), \(a=u^r/r\), and
\[
V(x',z,t)=\left(a(r,z,t)x',u^z(r,z,t)\right),\qquad x'\in\mathbb R^4.
\]
The axisymmetric swirl equation is exactly
\[
\partial_t\xi+\operatorname{div}_5(V\xi)=\nu\Delta_5\xi,
\qquad \operatorname{div}_5V=2a.
\tag{1}
\]
Assume smoothness, axis regularity, decay, and integrability sufficient for all integrations by parts below.

## 2. Exact finite-p identity

For \(p\ge2\), multiply (1) by \(|\xi|^{p-2}\xi\). The transport term is
\[
\begin{aligned}
\int |\xi|^{p-2}\xi\,\operatorname{div}(V\xi)
&=\frac1p\int V\cdot\nabla |\xi|^p
  +\int (\operatorname{div}V)|\xi|^p\\
&=\left(1-\frac1p\right)
  \int (\operatorname{div}V)|\xi|^p
 =\frac{p-1}{p}\int (\operatorname{div}V)|\xi|^p.
\end{aligned}
\]
The second equality uses integration by parts and vanishing boundary flux. This factor is essential for the general finite-\(p\) hierarchy (the \(p=2\) identity alone does not distinguish the competing coefficients).
The diffusion term is
\[
\nu(p-1)\int |\xi|^{p-2}|\nabla\xi|^2
=\frac{4\nu(p-1)}{p^2}
\int\left|\nabla |\xi|^{p/2}\right|^2.
\]
After multiplying the identity by \(p\),
\[
\boxed{
\frac{d}{dt}\|\xi\|_p^p
+\frac{4\nu(p-1)}p
\left\|\nabla |\xi|^{p/2}\right\|_2^2
=-2(p-1)\int a|\xi|^p.
}
\tag{2}
\]
The \(p=2\) case recovers the previously recorded five-dimensional \(L^2\) energy identity.

In particular, writing \(a_- = \max\{-a,0\}\),
\[
\frac{d}{dt}\|\xi\|_p^p
+\frac{4\nu(p-1)}p
\left\|\nabla |\xi|^{p/2}\right\|_2^2
\le 2(p-1)\|a_-(t)\|_\infty\|\xi\|_p^p.
\tag{3}
\]
Thus
\[
\|\xi(t)\|_p
\le \|\xi(0)\|_p
\exp\left(\frac{2(p-1)}p\int_0^t\|a_-(s)\|_\infty ds\right).
\tag{4}
\]

## 3. Separate pointwise maximum-principle estimate

Equation (1) can also be written
\[
\partial_t\xi+V\cdot\nabla\xi
=\nu\Delta\xi-2a\xi.
\]
For smooth bounded coefficients and sufficient decay, the parabolic maximum principle gives
\[
\boxed{
\|\xi(t)\|_\infty
\le \|\xi(0)\|_\infty
\exp\left(2\int_0^t\|a_-(s)\|_\infty ds\right).
}
\tag{5}
\]
This is the direct pointwise compression bound. It must be stated separately: taking \(p\to\infty\) in (4) does not recover (5), because the finite-p Lebesgue norms also respond to the compressible five-dimensional transport and concentration of support.

## 4. Blow-up research implication

Equations (2)--(5) isolate the same bottleneck in two complementary ways:

- The finite-p energy hierarchy pays for negative radial strain through \(-2\int a|\xi|^p\), while retaining explicit viscous dissipation.
- The pointwise estimate says that growth of \(u^\theta/r\) requires accumulated negative radial strain along the relevant time interval.

Neither estimate proves that such compression persists, that the meridional dynamics can generate it, or that it is compatible with the full three-dimensional energy and continuation criteria. In particular, an \(L^2(\mathbb R^5)\) estimate alone does not bound the critical pointwise swirl quotient.

The next unresolved gate is to estimate the negative-strain integral using quantities controlled by the coupled meridional equations, or to construct a solution for which that integral diverges while all admissibility conditions remain satisfied.

**Conclusion:** the exact finite-p hierarchy and the separate maximum-principle bound clarify the compression requirement in the axisymmetric swirl route. They are conditional estimates, not evidence of an actual singularity.
