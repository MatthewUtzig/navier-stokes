# Correction audit: finite-p axisymmetric swirl hierarchy

Date: 2026-12-06 UTC

Status: exact integration-by-parts correction for smooth, decaying axisymmetric solutions. This is not a blow-up result.

## Correct conservative equation

Let \(\xi=u^theta/r\), \(a=u^r/r\), and
\[
V(x',z)=(a(r,z)x',u^z(r,z)),\qquad x'\in\mathbb R^4.
\]
Under incompressibility and the stated axis/decay assumptions,
\[
\operatorname{div}_5 V=2a,
\qquad
\partial_t\xi+\operatorname{div}_5(V\xi)=\nu\Delta_5\xi.
\]

## Exact finite-p calculation

For \(p\ge2\), multiply by \(|\xi|^{p-2}\xi\) and integrate. The transport term is
\[
\begin{aligned}
\int |\xi|^{p-2}\xi\,\operatorname{div}(V\xi)
&=\int V\cdot\nabla(|\xi|^p/p)+\int (\operatorname{div}V)|\xi|^p\\
&=\frac{p-1}{p}\int (\operatorname{div}V)|\xi|^p\\
&=\frac{2(p-1)}p\int a|\xi|^p.
\end{aligned}
\]
The time term is \((1/p)d\|\xi\|_p^p/dt\), and the diffusion term is
\[
\nu(p-1)\int |\xi|^{p-2}|\nabla\xi|^2
=\frac{4\nu(p-1)}{p^2}\|\nabla|\xi|^{p/2}\|_2^2.
\]
Multiplying the resulting identity by \(p\) yields
\[
\boxed{
\frac{d}{dt}\|\xi\|_p^p
+2(p-1)\int a|\xi|^p
+\frac{4\nu(p-1)}p\|\nabla|\xi|^{p/2}\|_2^2=0.
}
\]

In particular,
\[
\frac{d}{dt}\|\xi\|_p^p
+\frac{4\nu(p-1)}p\|\nabla|\xi|^{p/2}\|_2^2
\le 2(p-1)\|a_-\|_\infty\|\xi\|_p^p,
\]
and hence
\[
\boxed{
\|\xi(t)\|_p\le\|\xi(0)\|_p
\exp\left(\frac{2(p-1)}p\int_0^t\|a_-(s)\|_\infty ds\right).
}
\]

## Correction to prior note

The prior file `AXISYMMETRIC_SWIRL_FINITE_P_HIERARCHY_AND_COMPRESSION_BOUND_20261206_GPT62.md` stated a source coefficient \(2\) independent of \(p\), and a norm exponent \(2/p\). Both finite-p coefficients must be replaced by \(2(p-1)\) and \(2(p-1)/p\), respectively.

The separately derived pointwise maximum-principle estimate remains
\[
\|\xi(t)\|_\infty\le\|\xi(0)\|_\infty
\exp\left(2\int_0^t\|a_-(s)\|_\infty ds\right).
\]
It follows directly from the nonconservative equation
\(\partial_t\xi+V\cdot\nabla\xi=\nu\Delta_5\xi-2a\xi\).
It should not be inferred by taking \(p\to\infty\) in the finite-p Lebesgue estimate.

## Sanity checks

- At \(p=2\), the coefficient is \(2\), agreeing with the standard five-dimensional \(L^2\) identity.
- For constant positive \(a\) and zero diffusion, the conservative transport equation gives \(d\|\xi\|_p^p/dt=-2(p-1)a\|\xi\|_p^p\), confirming the coefficient.
- The limit \(p\to\infty\) of the exponent coefficient is \(2\), consistent with the pointwise maximum-principle rate, although finite-p norm bounds and pointwise bounds remain logically distinct.

## Consequence

Any finite-p hierarchy, Gronwall estimate, or downstream interpolation using the previous coefficient must be rechecked. The correction strengthens the compression contribution for every finite \(p>1\), but does not close the meridional-strain integral, establish a candidate solution, or imply blow-up.

Classification: exact conditional identity; prior finite-p coefficient corrected; global continuation/blow-up question remains open.
