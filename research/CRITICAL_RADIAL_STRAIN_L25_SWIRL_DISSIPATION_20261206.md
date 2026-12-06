# Critical radial-strain potential controls the finite-p axisymmetric swirl hierarchy

Date: 2026-12-06  
Status: conditional a priori estimate for smooth decaying axisymmetric solutions; not a blow-up theorem or an unconditional regularity result.

## 1. Setup and exact equation

For an axisymmetric incompressible velocity, set
\[
\xi(r,z,t)=u^\theta(r,z,t)/r,\qquad a(r,z,t)=u^r(r,z,t)/r.
\]
Lift to \(X=(x',z)\in\mathbb R^4\times\mathbb R\), with \(r=|x'|\), and
\[
V(X,t)=(a(r,z,t)x',u^z(r,z,t)).
\]
For smooth solutions with the usual axis regularity,
\[
\partial_t\xi+\operatorname{div}_5(V\xi)=\nu\Delta_5\xi,
\qquad \operatorname{div}_5 V=2a.
\tag{1}
\]
All integrations below require enough decay and integrability to justify the integrations by parts; one may first use compact cutoffs and pass to the limit.

## 2. Finite-p identity

For \(p\ge2\), multiply (1) by \(|\xi|^{p-2}\xi\). The conservative transport term contributes
\[
\int |\xi|^{p-2}\xi\,\operatorname{div}(V\xi)
=\frac1p\int (\operatorname{div}V)|\xi|^p
=\frac2p\int a|\xi|^p.
\]
The diffusion term is
\[
\nu(p-1)\int |\xi|^{p-2}|\nabla\xi|^2
=\frac{4\nu(p-1)}{p^2}\int |\nabla |\xi|^{p/2}|^2.
\]
After multiplying by \(p\),
\[
\frac{d}{dt}\|\xi\|_p^p+
\frac{4\nu(p-1)}p\|\nabla |\xi|^{p/2}\|_2^2
=-2\int a|\xi|^p.
\tag{2}
\]
Writing \(a_- = \max(-a,0)\), the right side is at most \(2\int a_-|\xi|^p\).

## 3. Critical Sobolev absorption

Let \(C_5\) be any valid constant in the homogeneous five-dimensional Sobolev inequality
\[
\|g\|_{L^{10/3}(\mathbb R^5)}^2
\le C_5\|\nabla g\|_{L^2(\mathbb R^5)}^2,
\qquad g\in\dot H^1(\mathbb R^5).
\tag{3}
\]
Hölder with exponents \(5/2\) and \(5/3\), followed by (3) with \(g=|\xi|^{p/2}\), gives
\[
\begin{aligned}
2\int a_-|\xi|^p
&\le 2\|a_-\|_{5/2}\,\||\xi|^p\|_{5/3}\\
&=2\|a_-\|_{5/2}\,\||\xi|^{p/2}\|_{10/3}^2\\
&\le 2C_5\|a_-\|_{5/2}
\|\nabla |\xi|^{p/2}\|_2^2.
\end{aligned}
\]
Substitution into (2) proves
\[
\boxed{
\frac{d}{dt}\|\xi\|_p^p+
\left(\frac{4\nu(p-1)}p-2C_5\|a_-(t)\|_{5/2}\right)
\|\nabla |\xi|^{p/2}\|_2^2\le0.
}
\tag{4}
\]
Since \((p-1)/p\ge1/2\) for every \(p\ge2\), the scale-critical smallness condition
\[
\boxed{
\operatorname*{ess\,sup}_{0<t<T}\|a_-(t)\|_{L^{5/2}(\mathbb R^5)}
\le \nu/C_5
}
\tag{5}
\]
makes the dissipation coefficient in (4) nonnegative simultaneously for every finite \(p\ge2\). In particular, each finite-p norm is nonincreasing:
\[
\|\xi(t)\|_p\le\|\xi(0)\|_p.
\tag{6}
\]
At equality in (5), the p=2 coefficient may vanish; the conclusion is still nonincrease, not strict dissipation.

## 4. Scaling check

Under Navier–Stokes scaling, \(u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t)\), hence
\[
a_\lambda(X,t)=\lambda^2a(\lambda X,\lambda^2t).
\]
Because the lifted spatial dimension is five,
\[
\|a_{\lambda,-}(t)\|_{5/2}
=\lambda^{2-5/(5/2)}\|a_-(\lambda^2t)\|_{5/2}
=\|a_-(\lambda^2t)\|_{5/2}.
\]
Thus (5) is invariant under the Navier–Stokes scaling. The exponent is not an arbitrary interpolation choice: it is the critical spatial potential exponent for the five-dimensional Sobolev pairing in (2).

## 5. What this does and does not establish

This is a conditional improvement over a direct \(L^\infty\)-in-space compression estimate: it identifies a critical \(L^{5/2}(\mathbb R^5)\) norm of the negative radial strain that absorbs the nonlinear potential in every finite-p energy estimate for \(\xi\).

It does **not** establish (5) from the three-dimensional energy inequality. It also does not, by itself, justify taking \(p\to\infty\) on the infinite-measure domain: uniform finite-p bounds require an additional argument (for example, suitable finite-measure localization with controlled cutoff errors, or a parabolic smoothing estimate) before they imply a global pointwise bound.

The remaining PDE gate is therefore precise: determine whether the coupled meridional equations control \(a_-\) in \(L^\infty_tL^{5/2}_X\), or whether an admissible solution can develop concentration in this critical norm. A concentration example for arbitrary functions is not a Navier–Stokes solution and cannot settle that dynamical question.

## 6. Reproducibility

The companion checker verifies the p-dependent absorption threshold algebra, its minimum over p>=2, and the scale exponent using exact rational arithmetic. The checker validates coefficient bookkeeping only; it does not numerically estimate the sharp Sobolev constant or verify the PDE hypotheses.
