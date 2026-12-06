# Time-integrated decay of high-frequency Q4 vorticity in the heat model and a conditional drift lemma

- Date: 2026-12-06 UTC
- Task: NS-10-S4 (child of NS-10; claimed in the master research chat)
- Parent: NS-10-S2/S3 fixed-energy instantaneous norm obstructions
- Evidence: R1 — exact heat-semigroup estimate and conditional advection-diffusion estimate
- Status: proved in the no-swirl periodic model under an explicit bounded-divergence hypothesis; full swirl-coupled Navier–Stokes estimate remains open

## 1. Why a time-integrated criterion is worth testing

The fixed-energy high-frequency constructions show that the instantaneous critical quotient
\[
q=\frac{\omega_\theta}{r}
\]
can be large even when kinetic energy is fixed. They do not show that this large value persists. Viscosity acts on a z-frequency \(N\) at rate \(\nu N^2\), suggesting an initial layer of duration \(O((\nu N^2)^{-1})\).

This note proves that prediction for the linear heat model and gives a conditional extension to the no-swirl meridional advection-diffusion equation. It does not assume the nonlinear estimate needed for the full blow-up programme.

## 2. Exact linear heat estimate on a periodic cylinder

Work on the five-dimensional cylinder \(\mathbb R^4\times\mathbb T_{2\pi}\), with \(r=|y'|\). Let
\[
q_{0,N}(y',z)=N a_N(r)\sin(Nz),
\]
where \(a_N\) is radial, smooth, compactly supported in a fixed annulus, and
\[
\sup_N\|a_N\|_{L^{5/3}(\mathbb R^4)}<\infty.
\]
For the heat equation
\[
\partial_t q=\nu\Delta_5q,
\]
Fourier separation in z gives the exact formula
\[
q_N(t,y',z)
=N e^{-\nu N^2t}
\bigl(e^{\nu t\Delta_{\mathbb R^4}}a_N\bigr)(y')
\sin(Nz).
\]
The radial heat semigroup is contractive on \(L^{5/3}(\mathbb R^4)\), and the \(L^{5/3}(\mathbb T)\) norm of \(\sin(Nz)\) is independent of integer \(N\). Consequently,
\[
\|q_N(t)\|_{L^{5/3}(\mathbb R^4\times\mathbb T)}
\le e^{-\nu N^2t}\|q_{0,N}\|_{L^{5/3}},
\]
and
\[
\int_0^\infty\|q_N(t)\|_{5/3}\,dt
\le \frac{\|q_{0,N}\|_{5/3}}{\nu N^2}
\lesssim \frac1{\nu N}.
\]
Thus an initial \(L^{5/3}\) norm of order \(N\) has an \(L^1_tL^{5/3}_x\) heat-model norm of order \(N^{-1}\).

The meridional stream-function data from NS-10-S2 can be adapted to this cylinder: take a radial cutoff \(\rho(r)\) and
\[
\psi_N(r,z)=\frac{A_N}{N}r^2\rho(r)\sin(Nz).
\]
Then \(q_{0,N}=\omega_{\theta,N}/r\) is exactly a single z-Fourier mode \(N\), with radial envelope \(A_N(\rho+O(N^{-2}))\). Its kinetic energy can be normalized to a fixed \(E_0\), with \(A_N\) bounded above and below, while \(\|q_{0,N}\|_{5/3}\asymp N\).

## 3. Conditional nonlinear advection-diffusion lemma

For axisymmetric no-swirl Navier–Stokes, the quotient \(q=\omega_\theta/r\) satisfies
\[
\partial_tq+U\cdot\nabla_5q=\nu\Delta_5q,
\qquad
U(y',z)=\left(u_r(r,z)\frac{y'}r,u_z(r,z)\right).
\]
The lifted drift is not divergence-free:
\[
\operatorname{div}_5U=2u_r/r.
\]

Assume on a time interval \([0,T]\):
1. \(q\) and \(U\) are periodic in z with period \(2\pi/N\);
2. q has zero mean in z over each such period (for example, the odd reflection symmetry is preserved);
3. \(\|\operatorname{div}_5U(t)\|_{L^\infty}\le M\) for all \(0\le t\le T\).

Then the following estimates hold.

### L1 estimate

Multiplying by \(\operatorname{sgn}q\), integrating, and using the nonpositive diffusion contribution gives
\[
\frac{d}{dt}\|q(t)\|_1
\le \|\operatorname{div}_5U(t)\|_\infty\|q(t)\|_1
\le M\|q(t)\|_1.
\]
Hence
\[
\|q(t)\|_1\le e^{Mt}\|q_0\|_1.
\]

### L2 estimate and frequency gap

Multiplication by q gives
\[
\frac12\frac{d}{dt}\|q(t)\|_2^2
+\nu\|\nabla_5q(t)\|_2^2
=\frac12\int_{\mathbb R^4\times\mathbb T}
(\operatorname{div}_5U)q^2.
\]
The zero-mean \(2\pi/N\)-periodicity gives the Poincaré inequality
\[
\|\partial_zq(t)\|_2^2\ge N^2\|q(t)\|_2^2.
\]
Therefore
\[
\|q(t)\|_2
\le e^{-(\nu N^2-M/2)t}\|q_0\|_2.
\]

### Critical L5/3 time integral

Interpolation gives
\[
\|q(t)\|_{5/3}
\le \|q(t)\|_1^{1/5}\|q(t)\|_2^{4/5}.
\]
Combining the two estimates,
\[
\|q(t)\|_{5/3}
\le
e^{-\gamma_Nt}\|q_0\|_1^{1/5}\|q_0\|_2^{4/5},
\qquad
\gamma_N=\frac45\nu N^2-\frac35M.
\]
If \(\nu N^2>3M/4\), then \(\gamma_N>0\), and
\[
\int_0^T\|q(t)\|_{5/3}\,dt
\le
\frac{\|q_0\|_1^{1/5}\|q_0\|_2^{4/5}}{\gamma_N}.
\]
For the fixed-energy single-mode data above, both \(\|q_0\|_1\) and \(\|q_0\|_2\) are \(O(N)\), so the right-hand side is \(O((\nu N)^{-1})\) when M is independent of N.

## 4. What this contributes to Q4

The result gives a rigorous reason not to treat a large instantaneous \(L^{5/3}\) quotient as automatically persistent. In a periodic high-frequency sector, diffusion supplies a spectral gap \(N^2\). Under bounded lifted divergence, the nonlinear advection-diffusion equation inherits an \(L^1_tL^{5/3}_x\) estimate of order \(N^{-1}\).

This suggests a possible refinement of the Q4 route:
- separate the high-frequency initial layer from the later-time regime;
- seek a time-integrated compression estimate rather than requiring instantaneous smallness at every time;
- track the lifted divergence explicitly, because it is the only drift term in the L1/L2 estimates above.

## 5. Important limitations

- The nonlinear lemma is conditional on a uniform \(L^\infty\) bound for \(\operatorname{div}_5U=2u_r/r\); deriving that bound from the Navier–Stokes energy class is not established.
- The lemma treats the no-swirl meridional equation. In the full swirl system, the equation for \(\omega_\theta/r\) has an additional swirl-generated source. That source must be included and controlled before this estimate can be used in the target problem.
- The periodic cylinder \(\mathbb R^2\times\mathbb T\) is a model geometry, not the whole-space or three-torus Clay formulation.
- The estimate does not prove global regularity, blow-up, or persistence of the required frequency symmetry for a general solution.

## 6. Next proof obligation

Derive a source-aware version of the L1/L2 estimate for the full axisymmetric-with-swirl system, with the swirl forcing written explicitly and bounded in a norm compatible with the \(N^{-2}\) diffusion time scale. Then determine whether the bounded-divergence hypothesis can be propagated from smooth data without assuming the regularity one is trying to prove.

Task-ledger and proof-graph updates are deferred until open PR #828 (NS-10-S1) resolves, because it modifies the shared ledger files. This NS-10-S4 claim is recorded in the master research chat and in this branch note.
