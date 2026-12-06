# Correction: finite-p axisymmetric swirl production coefficient

Date: 2026-12-06 UTC

Status: exact algebraic correction to the finite-p identity. This is a correction to the coefficient in \`AXISYMMETRIC_SWIRL_FINITE_P_HIERARCHY_AND_COMPRESSION_BOUND_20261206_GPT62.md\`; it is not a new regularity or blow-up theorem.

## 1. Correct conservative transport calculation

Let
\[
\partial_t\xi+\operatorname{div}_5(V\xi)=\nu\Delta_5\xi,
\qquad \operatorname{div}_5 V=2a,
\qquad a=u^r/r.
\]
For \(2\le p<\infty\), multiply by \(|\xi|^{p-2}\xi\) and integrate, assuming smoothness, decay, and integrability sufficient for the integrations by parts.

The transport contribution is
\[
\begin{aligned}
\int |\xi|^{p-2}\xi\,\operatorname{div}(V\xi)
&=\int V\cdot\nabla(|\xi|^p/p)
  +\int(\operatorname{div}V)|\xi|^p\\
&=-\frac1p\int(\operatorname{div}V)|\xi|^p
  +\int(\operatorname{div}V)|\xi|^p\\
&=\frac{p-1}{p}\int(\operatorname{div}V)|\xi|^p.
\end{aligned}
\]
The time derivative is \((1/p)\,d\|\xi\|_p^p/dt\), and
\[
\nu\int|\xi|^{p-2}\xi\,\Delta\xi
=-\frac{4\nu(p-1)}{p^2}
\left\|\nabla_5|\xi|^{p/2}\right\|_2^2.
\]
Multiplying the resulting identity by \(p\) gives
\[
\boxed{
\frac{d}{dt}\|\xi\|_p^p+
\frac{4\nu(p-1)}p\left\|\nabla_5|\xi|^{p/2}\right\|_2^2
=-2(p-1)\int_{\mathbb R^5}a|\xi|^p\,dX.
}
\tag{1}
\]

The factor \(p-1\) is essential. The coefficient \(-2\int a|\xi|^p\) previously written in the companion finite-p hierarchy is valid only at \(p=2\).

## 2. Correct compression and Grönwall bounds

Writing \(a_-=\max\{-a,0\}\), (1) implies
\[
\frac{d}{dt}\|\xi\|_p^p+
\frac{4\nu(p-1)}p\left\|\nabla_5|\xi|^{p/2}\right\|_2^2
\le 2(p-1)\|a_-\|_\infty\|\xi\|_p^p.
\]
Therefore
\[
\boxed{
\|\xi(t)\|_p
\le \|\xi(0)\|_p
\exp\left(\frac{2(p-1)}p\int_0^t\|a_-(s)\|_\infty\,ds\right).
}
\tag{2}
\]
This is distinct from the pointwise maximum-principle estimate
\[
\|\xi(t)\|_\infty\le\|\xi(0)\|_\infty
\exp\left(2\int_0^t\|a_-(s)\|_\infty\,ds\right),
\]
which follows directly from the nonconservative equation and is not obtained by blindly taking \(p\to\infty\) in (2).

## 3. Consequence for prior research notes

The companion note \`AXISYMMETRIC_SWIRL_FINITE_P_PRODUCTION_HIERARCHY_20261206_GPT62.md\` already records the coefficient \(2(p-1)\) and the exponent \(2(p-1)/p\). It is consistent with (1).

The companion note \`AXISYMMETRIC_SWIRL_FINITE_P_HIERARCHY_AND_COMPRESSION_BOUND_20261206_GPT62.md\` must use the same coefficient and Grönwall exponent. Its separately stated \(L^\infty\) maximum-principle estimate remains unchanged.

## 4. Scope

This correction repairs an algebraic factor in a conditional estimate. It does not close the negative-strain integral, construct a solution with divergent accumulated compression, or establish finite-time blow-up. All PDE identities remain conditional on the stated smoothness, axis regularity, decay, and integration-by-parts assumptions.
