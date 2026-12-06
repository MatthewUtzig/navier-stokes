# Interpolation form of the critical axisymmetric strain gate

Date: 2026-12-06 UTC

Status: conditional interpolation estimate for smooth axisymmetric fields; not a regularity or blow-up theorem.

## 1. Lifted norms

For \(a=u^r/r\), use the five-dimensional radial lift with measure
\(dX=|S^3|r^3drdz\); suppress the harmless sphere factor. Directly,
\[
\|a\|_{L^2(\mathbb R^5)}^2
=\int r^3\left|\frac{u^r}{r}\right|^2drdz
=\int r|u^r|^2drdz
=\|u^r\|_{L^2(\mathbb R^3)}^2.
\tag{1}
\]
Also
\[
\begin{aligned}
\|\nabla_5a\|_2^2
&=\int r\left|u^r_r-\frac{u^r}{r}\right|^2drdz
 +\int r|u^r_z|^2drdz\\
&\le 2\int r\left(|u^r_r|^2+
 \left|\frac{u^r}{r}\right|^2+|u^r_z|^2\right)drdz\\
&\le 2\|\nabla u\|_{L^2(\mathbb R^3)}^2,
\end{aligned}
\tag{2}
\]
where the last inequality uses the corresponding radial-component terms in the cylindrical vector-gradient norm. The fixed angular normalization is absorbed into the convention for the lifted measure.

## 2. Critical interpolation

In five dimensions, interpolate between \(L^2\) and the homogeneous Sobolev endpoint \(L^{10/3}\):
\[
\|a\|_{5/2}
\le \|a\|_2^{1/2}\|a\|_{10/3}^{1/2}
\le C_5^{1/2}\|a\|_2^{1/2}\|\nabla_5a\|_2^{1/2}.
\]
Using (1)--(2),
\[
\boxed{
\|a\|_{L^{5/2}(\mathbb R^5)}
\le 2^{1/4}C_5^{1/2}
\|u^r\|_{L^2(\mathbb R^3)}^{1/2}
\|\nabla u\|_{L^2(\mathbb R^3)}^{1/2}.
}
\tag{3}
\]
The exponent is scale-critical under Navier--Stokes scaling.

Combining (3) with the finite-p absorption threshold from the preceding note gives the sufficient condition
\[
\boxed{
\|u^r(t)\|_2\,\|\nabla u(t)\|_2
\le \frac{\nu^2}{\sqrt{2}\,p^2 C_5^5}
}
\tag{4}
\]
for the stated Sobolev convention. Squaring the inequality in (3) and applying
\(\|a_-\|_{5/2}\le\|a\|_{5/2}\) gives (4).

## 3. Interpretation

The strain gate is not an independent mystery norm: it is bounded by a critical interpolation of radial kinetic energy and full enstrophy. But the estimate still requires pointwise-in-time enstrophy control. The basic energy inequality controls the time integral of enstrophy, not its supremum, and therefore does not establish (4) on an interval approaching a possible singular time.

The threshold also decays as \(p^{-2}\) in the product form (4). This makes the failure of a direct \(p\to\infty\) argument explicit.

## 4. Scope and next step

This estimate is useful as a diagnostic:
- if an independent argument supplies (4), the finite-p swirl hierarchy is dissipative;
- if only the energy inequality is available, the time-local gate is not closed;
- a concentration sequence must be tested against the coupled evolution, not just the interpolation inequality.

No blow-up mechanism or global regularity conclusion follows. The unresolved task is to propagate a scale-critical bound on the radial kinetic/enstrophy product from the unforced equations, or to prove that the coupled pressure/strain dynamics prevent such a bound.
