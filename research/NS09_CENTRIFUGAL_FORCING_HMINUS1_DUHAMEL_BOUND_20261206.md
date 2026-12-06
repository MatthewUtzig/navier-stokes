# NS-09-S1: energy-class H^-1 bound for the axisymmetric centrifugal source

**Date:** 2026-12-06 UTC
**Task:** NS-09 — close Q2 pressure/strain feedback on an actual PDE trajectory
**Subtask:** energy-class control of the Leray-projected centrifugal forcing
**Evidence:** R1 analytic estimate; exact-rational exponent and endpoint regression
**Scope:** smooth finite-energy axisymmetric solutions on a finite interval; no blow-up conclusion.

## 1. Setting and exact tensor identity

Let \(u=v+U\) be a smooth axisymmetric incompressible velocity on \(\mathbb R^3\), where
\[
v=u_r e_r+u_z e_z,\qquad U=u_\theta e_\theta,\qquad
q=\frac{u_\theta^2}{r}.
\]
Both \(v\) and \(U\) are divergence-free. Since \(U\) is independent of the azimuthal angle in its cylindrical components,
\[
(U\cdot\nabla)U=-\frac{u_\theta^2}{r}e_r=-q e_r.
\]
Consequently,
\[
\boxed{q e_r=-\nabla\cdot(U\otimes U).} \tag{1}
\]
Here \((\nabla\cdot T)_j=\partial_iT_{ij}\). This identity is in Cartesian vector/tensor notation; it includes the cylindrical basis derivative and must not be replaced by the scalar derivative of \(u_\theta\).

The mixed convective terms are azimuthal:
\[
(v\cdot\nabla)U=(u_r\partial_r u_\theta+u_z\partial_z u_\theta)e_\theta,
\qquad
(U\cdot\nabla)v=\frac{u_\theta u_r}{r}e_\theta.
\]
They do not enter the meridional equation. After applying the three-dimensional Leray projection \(\mathbb P\), that equation is
\[
\partial_t v-\nu\Delta v
=-\mathbb P\nabla\cdot(v\otimes v)+\mathbb P(qe_r)
=-\mathbb P\nabla\cdot(v\otimes v+U\otimes U). \tag{2}
\]
The pressure is removed by \(\mathbb P\), not discarded before projection.

## 2. A pointwise homogeneous-H^-1 estimate

For any divergence-free \(W\in H^1(\mathbb R^3;\mathbb R^3)\), define
\[
F_W=-\mathbb P\nabla\cdot(W\otimes W).
\]
For every divergence-free test field \(\varphi\in\dot H^1\),
\[
|\langle F_W,\varphi\rangle|
=\left|\int_{\mathbb R^3}(W\otimes W):\nabla\varphi\,dx\right|
\le \|W\otimes W\|_2\|\nabla\varphi\|_2.
\]
The Leray projector is an orthogonal Fourier multiplier and has norm at most one on \(\dot H^{-1}\). Since \(|W\otimes W|=|W|^2\),
\[
\boxed{\|F_W\|_{\dot H^{-1}}\le \|W\|_4^2.} \tag{3}
\]

Let \(C_{S,3}\) be any valid homogeneous Sobolev constant in
\(\|W\|_6\le C_{S,3}\|\nabla W\|_2\). Interpolation gives
\[
\|W\|_4\le\|W\|_2^{1/4}\|W\|_6^{3/4},
\]
and therefore
\[
\boxed{\|F_W\|_{\dot H^{-1}}
\le C_{S,3}^{3/2}\|W\|_2^{1/2}\|\nabla W\|_2^{3/2}.} \tag{4}
\]
This estimate requires no pointwise bound on \(u_\theta/r\), no \(L^2\) bound on \(q\), and no sign assumption on the pressure.

## 3. Same-trajectory time estimate from the energy inequality

Write
\[
E_0=\tfrac12\|u(0)\|_2^2.
\]
On any smooth interval \([0,T]\), the unforced Navier–Stokes energy inequality and the orthogonal axisymmetric component decomposition imply, for \(W=U\) and separately for \(W=v\),
\[
\|W\|_{L^\infty_tL^2_x}\le(2E_0)^{1/2},\qquad
\|\nabla W\|_{L^2_tL^2_x}\le(E_0/\nu)^{1/2}. \tag{5}
\]
For the gradient statement, the exact cylindrical decompositions are
\[
|\nabla v|^2=|\partial_r u_r|^2+|\partial_z u_r|^2
 +|\partial_r u_z|^2+|\partial_z u_z|^2+|u_r/r|^2,
\]
\[
|\nabla U|^2=|\partial_r u_\theta|^2+|\partial_z u_\theta|^2+|u_\theta/r|^2.
\]
Thus the cylindrical basis contributions split as \(u_r^2/r^2+u_\theta^2/r^2\), and
\(\|\nabla v\|_2^2+\|\nabla U\|_2^2=\|\nabla u\|_2^2\).

Raise (4) to the power \(4/3\), integrate, and use (5):
\[
\begin{aligned}
\|F_W\|_{L^{4/3}(0,T;\dot H^{-1})}
&\le C_{S,3}^{3/2}
 \|W\|_{L^\infty L^2}^{1/2}
 \|\nabla W\|_{L^2L^2}^{3/2}\\
&\le C_{S,3}^{3/2}2^{1/4}E_0\nu^{-3/4}.
\end{aligned} \tag{6}
\]
The constant is independent of \(T\).

## 4. Stokes smoothing and the causal time convolution

For \(\tau>0\), Fourier multiplication gives
\[
\|e^{\nu\tau\Delta}F\|_2
\le \sup_{\rho\ge0}\{\rho e^{-\nu\tau\rho^2}\}
       \|F\|_{\dot H^{-1}}
=(2e\nu\tau)^{-1/2}\|F\|_{\dot H^{-1}}. \tag{7}
\]
The maximum occurs at \(\rho=(2\nu\tau)^{-1/2}\).

Define the centrifugal Stokes response
\[
w_U(t)=\int_0^t e^{\nu(t-s)\Delta}\mathbb P(qe_r)(s)\,ds.
\]
By (1), its forcing is \(F_U=-\mathbb P\nabla\cdot(U\otimes U)\). The one-dimensional Hardy–Littlewood–Sobolev inequality for the order-\(1/2\) fractional integral states
\[
\left\|\int_0^t(t-s)^{-1/2}g(s)\,ds\right\|_{L^4(0,T)}
\le C_{HLS}\|g\|_{L^{4/3}(0,T)}, \tag{8}
\]
where \(C_{HLS}\) is universal (extend \(g\) by zero and apply the whole-line inequality). Combining (6)–(8) yields
\[
\boxed{
\|w_U\|_{L^4(0,T;L^2)}
\le C_{HLS}C_{S,3}^{3/2}2^{-1/4}e^{-1/2}
       E_0\nu^{-5/4}.
} \tag{9}
\]
Exactly the same estimate holds for
\[
w_v(t)=-\int_0^t e^{\nu(t-s)\Delta}
                 \mathbb P\nabla\cdot(v\otimes v)(s)\,ds.
\]
Thus the nonlinear part of the meridional mild representation satisfies
\[
\boxed{
\|v-e^{\nu t\Delta}v(0)\|_{L^4_tL^2_x}
\le 2C_{HLS}C_{S,3}^{3/2}2^{-1/4}e^{-1/2}
       E_0\nu^{-5/4}.
} \tag{10}
\]
No cross term is omitted: the mixed meridional/swirl advection is azimuthal for an axisymmetric field and does not enter the meridional equation.

## 5. Why this does not give a pointwise-in-time closure

The exponent pair in (8) is the HLS pair \(L^{4/3}_t\to L^4_t\), not \(L^{4/3}_t\to L^\infty_t\). The latter upgrade is false for the time kernel alone.

Fix \(T=1\). For \(N\in\mathbb N\), set
\[
g_N(s)=N^3\mathbf1_{[T-N^{-4},T]}(s).
\]
Then \(\|g_N\|_{4/3}=1\), but
\[
\int_0^T(T-s)^{-1/2}g_N(s)\,ds=2N\longrightarrow\infty. \tag{11}
\]
This is a scalar time-concentration example, not a Navier–Stokes trajectory. It proves only that (8) cannot be upgraded to a uniform terminal-time bound using the forcing norm alone.

## 6. Dependencies, validation, and claim boundary

- Dependencies: incompressibility; axisymmetry; the exact energy inequality; the three-dimensional homogeneous Sobolev inequality; the one-dimensional HLS inequality; the Fourier heat-semigroup multiplier estimate.
- The proof applies on every smooth finite-energy interval of the actual unforced IVP. It uses no prescribed pressure or externally forced velocity.
- The bound controls the Stokes responses in \(L^4_tL^2_x\). It does **not** control their pointwise-in-time size, the sign of \(p_r/r\), a Lagrangian pressure trace, a strain eigenvalue, a BKM integral, or a Riccati source on a common time interval.
- The result is not a Serrin regularity criterion: the velocity norm \(L^4_tL^2_x\) is supercritical under Navier–Stokes scaling.
- This is a partial NS-09 source estimate, not closure of Q2 pressure/strain feedback and not a blow-up theorem. The next missing implication is a same-trajectory estimate that controls the signed pressure/strain pairing in the actual Q2 observer on a time interval, not merely the unweighted Stokes response.

**Reproduction:** run
~~~sh
python3 -B research/check_ns09_centrifugal_forcing_duhamel_bound.py
git diff --check
~~~
The checker validates exponent identities, scaling exponents, and the exact time-concentration calculation. The Sobolev and HLS inequalities remain stated analytic inputs; the checker is not a proof of those theorems or a PDE simulation.
