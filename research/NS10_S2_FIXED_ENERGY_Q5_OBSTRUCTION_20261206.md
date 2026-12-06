# Fixed-energy high-frequency obstruction to the Q4 five-dimensional compression coefficient

- Date: 2026-12-06 UTC
- Task: NS-10-S2 (child of NS-10; claimed in the master research chat)
- Companion branch/PR: NS-10-S1, open PR #828, which derives a conditional Q4 absorption criterion involving \(q=\omega_\theta/r\) in \(L^{5/3}(\mathbb R^5)\).
- Base main SHA: \`c65d84011dd622cf3bb62183b7d57cb4256394db\` (after merge of PR #851)
- Evidence: R1 — explicit smooth divergence-free construction and asymptotic proof
- Status: proved instantaneous-data obstruction; dynamical time-integrability remains open

## 1. Result

For every \(E_0>0\), there is a sequence of smooth, compactly supported, axisymmetric, divergence-free meridional velocity fields \(u_N\), supported in a fixed annulus away from the axis, such that
\[
\|u_N\|_{L^2(\mathbb R^3)}^2=E_0
\]
for every \(N\), while
\[
\left\|\frac{\omega_{\theta,N}}{r}\right\|_{L^{5/3}(\mathbb R^5)}
\longrightarrow\infty
\qquad\text{at least linearly in }N.
\]
Here \(\omega_{\theta,N}\) is the azimuthal vorticity of the meridional field.

Consequently, the Q4 absorption condition in PR #828 involving the five-dimensional \(L^{5/3}\) norm of \(\omega_\theta/r\) cannot be guaranteed by the kinetic-energy bound alone, even for smooth compactly supported axisymmetric data. This is an instantaneous-data obstruction, not a counterexample to the Navier–Stokes equations or to the conditional estimate in PR #828.

## 2. Stream-function construction

Choose \(\varphi\in C_c^\infty((1,2)\times(0,1))\) that equals \(1\) on a nonempty rectangle
\[
K=I_r\times I_z\Subset(1,2)\times(0,1).
\]
For each integer \(N\geq1\) and amplitude \(A>0\), define the axisymmetric stream function
\[
\psi_N(r,z)=\frac{A}{N}r^2\varphi(r,z)\sin(Nz),
\]
and the meridional velocity
\[
u_r^N=-\frac1r\partial_z\psi_N,\qquad
u_z^N=\frac1r\partial_r\psi_N.
\]
The cylindrical divergence identity gives
\[
\frac1r\partial_r(ru_r^N)+\partial_z u_z^N
=-\frac1r\partial_r\partial_z\psi_N
+\frac1r\partial_z\partial_r\psi_N=0.
\]
The field is smooth, compactly supported, and supported away from \(r=0\).

Direct differentiation yields
\[
u_r^N=-Ar\varphi\cos(Nz)
-\frac{A}{N}r\varphi_z\sin(Nz),
\]
\[
u_z^N=\frac{A}{N}(2\varphi+r\varphi_r)\sin(Nz).
\]
Thus the radial velocity has a nonzero \(O(A)\) oscillatory component, while the axial velocity is \(O(A/N)\).

## 3. Fixed kinetic energy

For \(A=1\), cylindrical integration gives
\[
\begin{aligned}
\mathcal E_N
&=2\pi\int_0^\infty\int_{\mathbb R}
\bigl((u_r^N)^2+(u_z^N)^2\bigr)r\,dz\,dr\\
&=2\pi\int r^3\varphi(r,z)^2\cos^2(Nz)\,dr\,dz
+O(N^{-1}).
\end{aligned}
\]
The error is uniform in \(N\) because \(\varphi\) and its derivatives are fixed and compactly supported. By the Riemann–Lebesgue lemma,
\[
\mathcal E_N\longrightarrow
\pi\int r^3\varphi(r,z)^2\,dr\,dz>0.
\]
Set
\[
A_N=\sqrt{\frac{E_0}{\mathcal E_N}}.
\]
Then \(A_N\) is bounded above and below by positive constants for all sufficiently large \(N\), and the field with amplitude \(A_N\) has exactly kinetic energy \(E_0\).

## 4. Vorticity quotient grows like \(N\)

For an axisymmetric meridional field,
\[
\omega_\theta^N=\partial_z u_r^N-\partial_r u_z^N.
\]
A second direct differentiation gives
\[
\frac{\omega_\theta^N}{r}
=A_NN\varphi\sin(Nz)
-2A_N\varphi_z\cos(Nz)
-\frac{A_N}{N}
\left(
\varphi_{zz}+\frac{3\varphi_r+r\varphi_{rr}}{r}
\right)\sin(Nz).
\]
On the rectangle \(K\), \(\varphi=1\) and all its derivatives vanish. Hence the identity there is exact:
\[
\frac{\omega_\theta^N}{r}=A_NN\sin(Nz).
\]
The five-dimensional axisymmetric measure is
\[
dy=|S^3|\,r^3\,dr\,dz,\qquad |S^3|=2\pi^2.
\]
Therefore
\[
\left\|\frac{\omega_\theta^N}{r}\right\|_{L^{5/3}(\mathbb R^5)}^{5/3}
\geq
2\pi^2 A_N^{5/3}N^{5/3}
\left(\int_{I_r}r^3\,dr\right)
\left(\int_{I_z}|\sin(Nz)|^{5/3}\,dz\right).
\]
For a fixed interval \(I_z\) of positive length, periodicity gives
\[
\inf_{N\geq N_0}\int_{I_z}|\sin(Nz)|^{5/3}\,dz>0.
\]
Since \(A_N\) is bounded below, there is \(c>0\), independent of \(N\), such that
\[
\left\|\frac{\omega_{\theta,N}}{r}\right\|_{L^{5/3}(\mathbb R^5)}
\geq cN
\]
for all sufficiently large \(N\).

## 5. Consequence for Q4

The Q4 estimate in open PR #828 is a conditional absorption estimate: its favorable coefficient requires a sufficiently small instantaneous \(L^{5/3}(\mathbb R^5)\) norm of \(\omega_\theta/r\). The construction above proves that this smallness cannot be deduced from
\[
u\in L^2(\mathbb R^3)
\]
alone, even when the initial velocity is smooth, compactly supported, and divergence-free.

The sequence has increasingly large derivatives; no uniform \(H^1\) or enstrophy bound is asserted. This is consistent with the energy class, which controls kinetic energy but not instantaneous vorticity norms.

A fixed smooth pure-swirl component can be superposed if a nonzero swirl test field is desired. It does not change \(\omega_\theta\); a small amplitude adjustment of the meridional part preserves the exact total kinetic energy and the linear growth of the quotient.

## 6. What this does not establish

- It does not show that a Navier–Stokes trajectory develops this high-frequency quotient from a fixed initial datum.
- It does not contradict the conditional absorption criterion in PR #828.
- It does not provide a uniform \(H^1\), enstrophy, or time-integrated bound.
- It does not establish finite-time blow-up or global regularity.

The correct next target is a trajectory-level estimate for the five-dimensional advection-diffusion equation of \(\omega_\theta/r\), including the meridional drift, its nonzero five-dimensional divergence, and viscous smoothing. The instantaneous high-frequency family shows why the energy inequality alone cannot supply the required smallness.

## 7. Validation

- \`python3 -B research/check_ns10_s2_energy_only_q5.py\` — exact frequency power-counting regression.
- The analytic proof uses explicit stream-function differentiation, exact kinetic-energy normalization, Riemann–Lebesgue for the energy limit, and a periodic lower bound on the oscillatory \(L^{5/3}\) integral.
- Evidence level: R1. Independent mathematical review remains required for R2.
- Task-ledger and proof-graph updates are deferred until open PR #828 (NS-10-S1) resolves, to avoid editing the same ledger files concurrently. The NS-10-S2 claim is recorded here and in this master-chat handoff.
