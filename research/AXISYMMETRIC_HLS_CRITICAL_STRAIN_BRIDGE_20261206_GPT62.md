# Critical HLS bridge: rescaled vorticity controls the five-dimensional strain gate

Date: 2026-12-06 UTC

Status: exact conditional harmonic-analysis implication for smooth axisymmetric Navier--Stokes fields; not a blow-up theorem or an energy-class regularity result.

## 1. Existing finite-p gate

Set
\[
\xi=u^\theta/r,\qquad a=u^r/r,\qquad \eta=\omega^\theta/r.
\]
For the five-dimensional radial lift \(X=(x',z)\in\mathbb R^4\times\mathbb R\), \(r=|x'|\), use
\[
V=(a x',u^z),\qquad -\Delta_5\phi=\eta,\qquad a=-\partial_z\phi.
\]
The lifted swirl equation is
\[
\partial_t\xi+\operatorname{div}_5(V\xi)=\nu\Delta_5\xi,
\qquad \operatorname{div}_5V=2a.
\]
For smooth decaying fields, the exact finite-\(p\) identity is
\[
\frac{d}{dt}\|\xi\|_p^p+
\frac{4\nu(p-1)}p\|\nabla(|\xi|^{p/2})\|_2^2
=-2(p-1)\int a|\xi|^p\,dX.
\tag{1}
\]
Let \(C_5\) satisfy the homogeneous Sobolev inequality
\[
\|f\|_{10/3}\le C_5\|\nabla f\|_2
\quad\text{on }\mathbb R^5.
\]
Hölder and Sobolev imply the conditional absorption gate
\[
\|a_-(t)\|_{5/2}\le\frac{\nu}{pC_5^2}
\quad\Longrightarrow\quad
\frac{d}{dt}\|\xi\|_p^p+
\frac{2\nu(p-1)}p\|\nabla(|\xi|^{p/2})\|_2^2\le0.
\tag{2}
\]

## 2. Elliptic representation of radial strain

The streamfunction lift gives
\[
-\Delta_5\phi=\eta,\qquad a=-\partial_z\phi
=-\partial_z(-\Delta_5)^{-1}\eta.
\]
The operator \(\partial_z(-\Delta_5)^{-1}\) is a first-order Riesz potential: its kernel is homogeneous of degree \(-4\) in dimension five. The Hardy--Littlewood--Sobolev inequality for the order-one potential therefore gives
\[
\|a\|_{L^{5/2}(\mathbb R^5)}
\le C_{\mathrm{HLS},5}\|\eta\|_{L^{5/3}(\mathbb R^5)},
\tag{3}
\]
because
\[
\frac1{5/2}=\frac1{5/3}-\frac15.
\]
This applies first to smooth rapidly decaying data; the estimate extends by density to \(\eta\in L^{5/3}\), with \(a\) interpreted as the corresponding distributional potential. Since \(a_-\le |a|\), (3) controls the negative-strain norm required in (2).

Combining (2) and (3) yields the explicit sufficient condition
\[
\boxed{
\|\eta(t)\|_{L^{5/3}(\mathbb R^5)}
\le \frac{\nu}{p\,C_5^2 C_{\mathrm{HLS},5}}
\quad\Longrightarrow\quad
\text{the finite-}p\text{ swirl dissipation estimate (2).}
}
\tag{4}
\]
No pointwise sign assumption on \(\eta\) is needed.

## 3. Scaling check

Under Navier--Stokes scaling,
\[
\eta_\lambda(X,t)=\lambda^3\eta(\lambda X,\lambda^2t).
\]
Consequently,
\[
\|\eta_\lambda(t)\|_{L^{5/3}(\mathbb R^5)}
=\lambda^{3-5/(5/3)}\|\eta(\lambda^2t)\|_{5/3}
=\|\eta(\lambda^2t)\|_{5/3}.
\]
Thus the norm in (4) is exactly scale invariant. The HLS map also has the correct scaling: \(a_\lambda=\lambda^2a(\lambda X,\lambda^2t)\) and \(2-5/(5/2)=0\).

## 4. What this adds and what it does not

This converts the abstract critical negative-strain gate into a sufficient condition on the rescaled meridional vorticity alone. It identifies a concrete critical quantity to monitor in axisymmetric computations and to target in estimates.

It does **not** show that the energy inequality controls \(\|\eta\|_{5/3}\), that this norm is small, or that it remains bounded up to a putative singular time. The known weighted eta energy controls an \(L^2\)-based quantity and a gradient time integral; it does not supply the required critical \(L^{5/3}(\mathbb R^5)\) bound. The finite-\(p\) threshold also decays like \(p^{-1}\), so (4) does not give a uniform-in-\(p\) limit from a fixed nonzero critical norm.

The exact next PDE obligation is to use
\[
(\partial_t+V\cdot\nabla_5)\eta
=\partial_z(\xi^2)+\nu\Delta_5\eta
\]
together with the swirl equation to determine whether the critical \(L^{5/3}\) norm can be propagated, or whether concentration examples obstruct such a bound. Any claimed propagation must retain the source \(\partial_z(\xi^2)\), the axis conditions, and the full pressure/velocity coupling.

## 5. Verification classification

- **RIGOROUS_HARMONIC_ANALYSIS:** the HLS mapping (3), with the stated exponents.
- **RIGOROUS_CONDITIONAL_IMPLICATION:** (3) plus the finite-\(p\) absorption gate implies (4).
- **SCALING_VERIFIED:** both critical norms are invariant under the five-dimensional lift of Navier--Stokes scaling.
- **OPEN:** propagation or smallness of \(\|\eta\|_{5/3}\) from the unforced coupled PDE.
- **NOT CLAIMED:** finite-time blowup, global regularity, or control from kinetic energy alone.
