# Corrected finite-p transport coefficient for the 5D swirl quotient

Date: 2026-12-06 UTC

Status: exact formal energy identity for smooth solutions under the stated integration-by-parts hypotheses. This corrects the coefficient in the earlier finite-p note; it is not a blow-up theorem.

## 1. Equation and hypotheses

Let
\[
\xi=u^\theta/r,\quad a=u^r/r,\quad
V(X',z)=(a(r,z)X',u^z(r,z)),\quad X'\in\mathbb R^4.
\]
For a smooth axisymmetric Navier--Stokes solution with sufficient axis regularity, decay, and integrability,
\[
\partial_t\xi+\operatorname{div}_5(V\xi)=\nu\Delta_5\xi,
\qquad \operatorname{div}_5V=2a.
\tag{1}
\]
All integrals below are over \(\mathbb R^5\). Assume the boundary fluxes vanish and the quantities are finite.

## 2. Transport calculation

For \(p\ge2\), multiply (1) by \(|\xi|^{p-2}\xi\). The transport integral is
\[
\begin{aligned}
I_p
&=\int |\xi|^{p-2}\xi\,\operatorname{div}(V\xi)\\
&=\int |\xi|^{p-2}\xi\,V\cdot\nabla\xi
 +\int (\operatorname{div}V)|\xi|^p\\
&=\frac1p\int V\cdot\nabla|\xi|^p
 +\int(\operatorname{div}V)|\xi|^p\\
&=\frac{p-1}{p}\int(\operatorname{div}V)|\xi|^p\\
&=\frac{2(p-1)}p\int a|\xi|^p.
\end{aligned}
\tag{2}
\]
The factor is \((p-1)/p\), not \(1/p\). The distinction follows because the factor \(\xi\) inside the conservative flux contributes the second divergence term.

The time term is
\[
\int |\xi|^{p-2}\xi\,\partial_t\xi
=\frac1p\frac{d}{dt}\|\xi\|_p^p.
\]
The diffusion term, after integration by parts, is
\[
\nu(p-1)\int|\xi|^{p-2}|\nabla\xi|^2
=\frac{4\nu(p-1)}{p^2}
 \left\|\nabla|\xi|^{p/2}\right\|_2^2.
\]

Multiplying the resulting identity by \(p\) gives the corrected formula
\[
\boxed{
\frac{d}{dt}\|\xi\|_p^p
+\frac{4\nu(p-1)}p
 \left\|\nabla|\xi|^{p/2}\right\|_2^2
=-2(p-1)\int a|\xi|^p.
}
\tag{3}
\]

## 3. Corrected compression bound

Writing \(a_-=\max\{-a,0\}\), (3) implies
\[
\frac{d}{dt}\|\xi\|_p^p
+\frac{4\nu(p-1)}p
 \left\|\nabla|\xi|^{p/2}\right\|_2^2
\le 2(p-1)\|a_-(t)\|_\infty\|\xi\|_p^p.
\tag{4}
\]
Consequently,
\[
\boxed{
\|\xi(t)\|_p
\le \|\xi(0)\|_p
\exp\left(\frac{2(p-1)}p
\int_0^t\|a_-(s)\|_\infty\,ds\right).
}
\tag{5}
\]
The exponent coefficient is \(2(p-1)/p\), not \(2/p\).

For \(p=2\), (3) becomes
\[
\frac{d}{dt}\|\xi\|_2^2+2\nu\|\nabla\xi\|_2^2
=-2\int a|\xi|^2,
\]
which agrees with the direct advective-form calculation. As \(p\to\infty\), the coefficient in (5) tends to \(2\), consistent with the separate maximum-principle estimate when the \(L^p\)-to-\(L^\infty\) limiting hypotheses hold.

## 4. Consequence for the blow-up research route

This correction changes the finite-\(p\) hierarchy quantitatively. It does not remove the central obstruction: the negative radial strain \(\|a_-\|_\infty\) still needs to be controlled along the same solution trajectory by estimates compatible with the meridional equations, pressure, and viscous dissipation.

No conclusion about finite-time blow-up follows from (3)--(5). The identities are conditional on smoothness and the stated integration-by-parts assumptions.

## 5. Verification

The accompanying exact-rational regression checks the coefficient identity
\[
\frac{p-1}{p}\,d = \frac{p-1}{p}d
\]
for representative integer exponents and checks that the resulting Grönwall exponent is \(2(p-1)/p\). It is an algebraic regression, not a substitute for the PDE derivation or its boundary hypotheses.
