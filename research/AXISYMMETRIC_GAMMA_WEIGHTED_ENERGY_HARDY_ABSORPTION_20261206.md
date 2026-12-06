# Axisymmetric circulation energy: critical Hardy absorption criterion

Date: 2026-12-06 UTC

Status: conditional energy estimate for smooth axisymmetric solutions with swirl. This is a continuation-control lemma under an additional scale-critical norm assumption; it is not a blow-up construction.

## 1. Circulation equation

Let \(\Gamma(r,z,t)=r u_\theta(r,z,t)\). For a smooth axisymmetric incompressible Navier--Stokes solution with viscosity \(\nu>0\),
\[
(\partial_t+u_r\partial_r+u_z\partial_z)\Gamma
=\nu(\partial_{rr}-r^{-1}\partial_r+\partial_{zz})\Gamma.
\tag{1}
\]
Assume initially that \(\Gamma\) is smooth and compactly supported away from \(r=0\), and that the velocity and derivatives decay sufficiently for the integrations by parts below. Extending the identity to general finite-energy solutions requires a separate cutoff/density argument controlling the axis and infinity boundary terms.

Define
\[
A(t)=\int_{\mathbb R}\!\int_0^\infty \frac{\Gamma^2}{r}\,dr\,dz,
\quad E(t)=\frac12 A(t),
\]
\[
D(t)=\int_{\mathbb R}\!\int_0^\infty
\frac{|\partial_r\Gamma|^2+|\partial_z\Gamma|^2}{r}\,dr\,dz.
\]

## 2. Exact weighted energy identity

Multiply (1) by \(\Gamma/r\) and integrate in \(dr\,dz\). The transport term is
\[
\begin{aligned}
\int (u_r\Gamma_r+u_z\Gamma_z)\frac{\Gamma}{r}
&=\int \left(\frac{u_r}{r},\frac{u_z}{r}\right)\cdot
\nabla_{r,z}\left(\frac{\Gamma^2}{2}\right)\\
&=-\frac12\int \Gamma^2
\operatorname{div}_{r,z}\left(\frac{u_r}{r},\frac{u_z}{r}\right).
\end{aligned}
\]
Axisymmetric incompressibility,
\(\partial_r u_r+\partial_z u_z=-u_r/r\), gives
\[
\operatorname{div}_{r,z}(u_r/r,u_z/r)=-2u_r/r^2.
\]
Thus the transport contribution is \(+\int u_r\Gamma^2/r^2\).

For diffusion, direct integration by parts gives
\[
\int \frac{\Gamma}{r}
(\Gamma_{rr}-r^{-1}\Gamma_r+\Gamma_{zz})
=-D(t),
\]
where the two radial mixed terms cancel. Therefore
\[
\boxed{E'(t)+\nu D(t)
=-\int u_r\frac{\Gamma^2}{r^2}\,dr\,dz.}
\tag{2}
\]
The right-hand side has no fixed sign.

## 3. Weighted Hardy estimate

For each fixed \(z\), with vanishing boundary terms,
\[
\begin{aligned}
\int_0^\infty \frac{\Gamma^2}{r^3}\,dr
&=\int_0^\infty \frac{\Gamma\,\partial_r\Gamma}{r^2}\,dr\\
&\le
\left(\int_0^\infty\frac{\Gamma^2}{r^3}\,dr\right)^{1/2}
\left(\int_0^\infty\frac{|\partial_r\Gamma|^2}{r}\,dr\right)^{1/2}.
\end{aligned}
\]
Hence, after integration in \(z\),
\[
\int\frac{\Gamma^2}{r^3}\,dr\,dz
\le \int\frac{|\partial_r\Gamma|^2}{r}\,dr\,dz
\le D(t).
\tag{3}
\]
A second Cauchy--Schwarz inequality gives
\[
\int\frac{\Gamma^2}{r^2}\,dr\,dz
\le
\left(\int\frac{\Gamma^2}{r^3}\right)^{1/2}
\left(\int\frac{\Gamma^2}{r}\right)^{1/2}
\le \sqrt{2D(t)E(t)}.
\tag{4}
\]

Set \(U(t)=\|u_r(t)\|_{L^\infty_{r,z}}\). Equations (2)--(4) imply
\[
\left|\int u_r\frac{\Gamma^2}{r^2}\right|
\le U\sqrt{2DE}
\le \frac{\nu}{2}D+\frac{U^2}{\nu}E,
\]
where the last inequality is the exact square inequality
\[
\left(\sqrt{\nu D/2}-U\sqrt{E/\nu}\right)^2\ge0.
\]
Consequently,
\[
\boxed{E'(t)+\frac{\nu}{2}D(t)
\le \frac{\|u_r(t)\|_\infty^2}{\nu}E(t).}
\tag{5}
\]
Gronwall yields
\[
\boxed{
E(t)\le E(0)
\exp\left(\frac1\nu\int_0^t\|u_r(s)\|_\infty^2\,ds\right).
}
\tag{6}
\]

## 4. Scaling and interpretation

Under Navier--Stokes scaling, \(u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t)\), the quantity \(\|u_r(t)\|_\infty\) scales like \(\lambda\), so
\[
\int_0^T\|u_r(t)\|_\infty^2dt
\]
is scale invariant. Thus (6) is a critical conditional control of the circulation energy.

It does not close the axisymmetric-with-swirl regularity problem: the finite-energy class does not provide this \(L^2_tL^\infty_x\) bound on the radial velocity. Deriving it from the meridional momentum equation would require controlling pressure and nonlocal coupling. The estimate therefore identifies a precise sufficient condition, not an unconditional theorem.

The Hardy constant in (3) is sharp at the level of logarithmically spread radial profiles. Static Hardy inequalities alone cannot improve (5); any improvement must exploit the coupled evolution.

## 5. Next research obligation

Determine whether the meridional equations control the scale-critical quantity
\[
\int_0^T\|u_r(t)\|_\infty^2dt
\]
or a weaker replacement, using only hypotheses available for the full unforced system. Test any proposed estimate against logarithmic Hardy near-extremizers, and retain pressure, axis, and far-field terms.

## 6. Claim boundary

The derivation assumes smoothness and justified integrations by parts. No finite-time singularity, counterexample, or global regularity result is established.
