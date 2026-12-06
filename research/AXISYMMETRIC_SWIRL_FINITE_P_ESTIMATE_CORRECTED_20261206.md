# Correct finite-p estimate for the lifted axisymmetric swirl equation

Date: 2026-12-06 UTC
Status: exact multiplier identity under smoothness, axis regularity and decay sufficient for integration by parts. This is an a priori estimate, not a blow-up result.

## Equation and geometry

Let
\[
\xi=u^theta/r,\qquad a=u^r/r,\qquad
V=(a x',u^z)\quad\text{on }\mathbb R^4\times\mathbb R.
\]
The lifted swirl equation is
\[
\partial_t\xi+\operatorname{div}_5(V\xi)=\nu\Delta_5\xi,
\qquad \operatorname{div}_5V=2a.
\]

## Multiplier calculation

For p >= 2, multiply by |xi|^(p-2) xi and integrate. Put g=|xi|^p. The conservative transport term expands as
\[
\begin{aligned}
\int |\xi|^{p-2}\xi\,\operatorname{div}(V\xi)
&=\int |\xi|^{p-2}\xi\,V\cdot\nabla\xi
 +\int(\operatorname{div}V)|\xi|^p\\
&=\frac1p\int V\cdot\nabla g
 +\int(\operatorname{div}V)g\\
&=\frac{p-1}{p}\int(\operatorname{div}V)|\xi|^p.
\end{aligned}
\]
The first term is not the full transport contribution: the product rule contributes the second divergence term.

The diffusion identity is
\[
\int |\xi|^{p-2}\xi(-\Delta\xi)
=(p-1)\int |\xi|^{p-2}|\nabla\xi|^2
=\frac{4(p-1)}{p^2}\int|\nabla|\xi|^{p/2}|^2.
\]
Multiplying the integrated equation by p and substituting div V=2a gives
\[
\boxed{
\frac{d}{dt}\|\xi\|_p^p
+\frac{4\nu(p-1)}p\|\nabla|\xi|^{p/2}\|_2^2
=-2(p-1)\int a|\xi|^p.}
\]

Consequently, whenever the norm is nonzero,
\[
\frac{d}{dt}\log\|\xi\|_p
\le \frac{2(p-1)}p\|a_-\|_\infty,
\]
and
\[
\|\xi(t)\|_p\le\|\xi(0)\|_p
\exp\!\left(\frac{2(p-1)}p\int_0^t\|a_-(s)\|_\infty ds\right).
\]

## Endpoint consistency checks

At p=2 the identity becomes
\[
\frac{d}{dt}\|\xi\|_2^2+2\nu\|\nabla\xi\|_2^2
=-2\int a|\xi|^2.
\]
As p tends to infinity, the Gronwall exponent coefficient tends to 2, consistent with the pointwise maximum-principle estimate for the nonconservative form
\[
\partial_t\xi+V\cdot\nabla\xi+2a\xi=\nu\Delta\xi.
\]
An erroneous coefficient 2/p would tend to zero and contradict this endpoint check.

## What remains uncontrolled

The estimate reduces the finite-p growth question to the accumulated negative radial strain
\[
\int_0^T\|a_-(s)\|_\infty ds.
\]
The estimate does not bound this quantity from the energy inequality alone. A blow-up argument would need a coupled estimate from the meridional equations, compatible with pressure, dissipation and continuation criteria.

## Verification status

- Exact: product-rule transport identity, diffusion chain rule and resulting coefficient.
- Conditional: integration by parts and Gronwall under the stated smoothness/decay assumptions.
- Not proved: a useful bound on accumulated negative radial strain or any singularity construction.
