# Fixed-energy separation of the Q4 vorticity quotient and actual compression norm

- Date: 2026-12-06 UTC
- Task: NS-10-S3 (child of NS-10; claimed in the master research chat)
- Companion: PR #828 / NS-10-S1, whose conditional Q4 estimate controls the five-dimensional compression coefficient by the HLS bound involving \(q=\omega_\theta/r\).
- Evidence: R1 — two explicit smooth divergence-free scaling families
- Status: kinematic norm-separation result; time-dependent control remains open

## 1. The two quantities

For an axisymmetric meridional velocity \(u=(u_r,u_z)\), define its five-dimensional lift
\[
U(y',z)=\left(u_r(r,z)\frac{y'}r,\;u_z(r,z)\right),
\qquad r=|y'|,\quad y'\in\mathbb R^4.
\]
The three-dimensional incompressibility condition
\[
\partial_r u_r+\frac{u_r}{r}+\partial_z u_z=0
\]
implies
\[
\operatorname{div}_5 U
=\partial_r u_r+\frac{3u_r}{r}+\partial_z u_z
=2\frac{u_r}{r}.
\]
The dangerous one-sided compression is
\[
D_-:=(-\operatorname{div}_5U)_+.
\]
Set
\[
q=\frac{\omega_\theta}{r}.
\]
The Biot–Savart representation used in the Q4 branch gives, up to the harmless sign convention,
\[
\operatorname{div}_5U=-2\partial_z(-\Delta_5)^{-1}q.
\]
The Hardy–Littlewood–Sobolev estimate therefore yields
\[
\|D_-\|_{L^{5/2}(\mathbb R^5)}
\le \|\operatorname{div}_5U\|_{L^{5/2}(\mathbb R^5)}
\le C\|q\|_{L^{5/3}(\mathbb R^5)}.
\]
This is a one-way sufficient bound. The two families below show that it is not reversible and that neither the one-sided compression norm nor the vorticity quotient is controlled by kinetic energy alone.

## 2. Large vorticity quotient with small direct compression norm

Choose \(\rho\in C_c^\infty((1,2))\), \(\rho\ge0\), with \(\rho=1\) on an interval \(I_r\). Choose \(\eta\in C_c^\infty(\mathbb R)\), \(\eta\ge0\), equal to \(1\) on \([-1,1]\). For \(L\ge1\), set \(\eta_L(z)=\eta(z/L)\). For integer \(N\ge1\), define
\[
\psi_{N,L}(r,z)=\frac{A}{N}r^2\rho(r)\eta_L(z)\sin(Nz),
\]
\[
u_r=-\frac1r\partial_z\psi_{N,L},\qquad
u_z=\frac1r\partial_r\psi_{N,L}.
\]
The field is smooth, compactly supported in \(1<r<2\) and a finite z-interval, and divergence-free. Explicitly,
\[
u_r=-Ar\rho\eta_L\cos(Nz)
-\frac{A}{NL}r\rho\eta'_L\sin(Nz),
\]
\[
u_z=\frac{A}{N}(2\rho+r\rho')\eta_L\sin(Nz).
\]
Consequently,
\[
\operatorname{div}_5U
=-2A\rho\eta_L\cos(Nz)
-\frac{2A}{NL}\rho\eta'_L\sin(Nz).
\]
A direct differentiation gives
\[
q=\frac{\omega_\theta}{r}
=AN\rho\eta_L\sin(Nz)
-\frac{2A}{L}\rho\eta'_L\cos(Nz)
-\frac{A}{NL^2}\rho\eta''_L\sin(Nz)
-\frac{A}{N}\frac{3\rho'+r\rho''}{r}\eta_L\sin(Nz).
\]

For \(N,L\) sufficiently large, the three-dimensional kinetic energy satisfies
\[
\|u\|_{L^2(\mathbb R^3)}^2\asymp A^2L.
\]
Choose \(A=A_{N,L}\) to make this energy exactly \(E_0>0\); then
\[
A_{N,L}\asymp E_0^{1/2}L^{-1/2}.
\]
On \(I_r\times[-L,L]\), both cutoffs are constant and all their derivatives vanish. There,
\[
q=A_{N,L}N\sin(Nz),\qquad
\operatorname{div}_5U=-2A_{N,L}\cos(Nz).
\]
Using the five-dimensional measure \(|S^3|r^3drdz\) and periodic averaging on the long plateau gives
\[
\|q\|_{L^{5/3}(\mathbb R^5)}
\asymp A_{N,L}N L^{3/5}
\asymp E_0^{1/2}N L^{1/10},
\]
\[
\|D_-\|_{L^{5/2}(\mathbb R^5)}
\asymp \|\operatorname{div}_5U\|_{L^{5/2}(\mathbb R^5)}
\asymp A_{N,L}L^{2/5}
\asymp E_0^{1/2}L^{-1/10}.
\]
Taking \(L=N^2\) yields
\[
\|q\|_{5/3}\asymp E_0^{1/2}N^{6/5}\longrightarrow\infty,
\qquad
\|\operatorname{div}_5U\|_{5/2}
\asymp E_0^{1/2}N^{-1/5}\longrightarrow0.
\]
Thus the HLS surrogate can be arbitrarily large while the actual compression coefficient in the Q4 energy estimate is arbitrarily small at the initial time.

This long-slab construction is for the whole-space problem. Its axial support grows with \(L\), so it is not a construction on a fixed periodic z-domain.

## 3. Large direct compression norm at the same fixed energy

The direct compression norm is also not controlled by kinetic energy. Choose \(\rho\in C_c^\infty((1,2))\), nonnegative and nonzero, and \(\eta\in C_c^\infty(\mathbb R)\) with \(\eta'>c_0>0\) on some interval. For \(0<\epsilon\ll1\), set
\[
\delta=\epsilon^{3/4},\qquad
\psi_\epsilon(r,z)=A_\epsilon r^2\rho(r/\epsilon)\eta(z/\delta),
\]
\[
u_r=-\frac1r\partial_z\psi_\epsilon,\qquad
u_z=\frac1r\partial_r\psi_\epsilon.
\]
Writing \(s=r/\epsilon\), \(t=z/\delta\),
\[
u_r=-A_\epsilon\frac r\delta\rho(s)\eta'(t),
\qquad
u_z=A_\epsilon(2\rho(s)+s\rho'(s))\eta(t),
\]
and
\[
a:=\frac{u_r}{r}
=-A_\epsilon\delta^{-1}\rho(s)\eta'(t).
\]
The field is smooth, compactly supported, divergence-free, and for each \(\epsilon\) its support is an annulus separated from the axis.

The exact energy has the scaling
\[
\|u\|_2^2
=2\pi A_\epsilon^2
\left(C_z\epsilon^2\delta+C_r\frac{\epsilon^4}{\delta}\right),
\]
where \(C_z,C_r>0\) depend only on the fixed profiles. Since
\[
\frac{\epsilon^4/\delta}{\epsilon^2\delta}
=\frac{\epsilon^2}{\delta^2}
=\epsilon^{1/2}\longrightarrow0,
\]
choosing \(A_\epsilon\) to normalize the energy to \(E_0\) gives
\[
A_\epsilon\asymp E_0^{1/2}\epsilon^{-1}\delta^{-1/2}.
\]
On a fixed rescaled region where \(\rho\) and \(\eta'\) are bounded below, \(a_-=\max(-a,0)\) has size comparable to \(A_\epsilon/\delta\). The five-dimensional measure of that region scales like \(\epsilon^4\delta\), hence
\[
\|D_-\|_{L^{5/2}(\mathbb R^5)}
=2\|a_-\|_{5/2}
\gtrsim A_\epsilon\epsilon^{8/5}\delta^{-3/5}
\asymp E_0^{1/2}\epsilon^{3/5}\delta^{-11/10}
=E_0^{1/2}\epsilon^{-9/40}\longrightarrow\infty.
\]
Thus the direct compression coefficient can also be arbitrarily large at fixed kinetic energy, even for smooth compactly supported data.

## 4. Interpretation for the Q4 proof route

The two constructions establish:

1. The \(L^{5/3}\) vorticity quotient \(q=\omega_\theta/r\) is not controlled by kinetic energy.
2. The direct \(L^{5/2}\) compression norm \(\|\operatorname{div}_5U\|_{5/2}\) is not controlled by kinetic energy either.
3. The HLS estimate from \(q\) to \(\operatorname{div}_5U\) is not reversible: the first family has large \(q\) but small direct compression.
4. The direct compression norm is the sharper instantaneous coefficient to track in the Q4 \(W\)-energy estimate; the \(q\)-norm is a convenient sufficient surrogate, not an equivalent quantity.

This suggests keeping the exact \(\operatorname{div}_5U=2u_r/r\) coefficient in the energy inequality for as long as possible, rather than replacing it immediately by the HLS bound. The remaining challenge is to control this coefficient along an actual Navier–Stokes trajectory, including its sign, time integrability, and interaction with the moving core.

## 5. Limitations and next obligation

These are initial-data constructions. They do not show that either norm grows or decays along a Navier–Stokes solution, and they do not establish blow-up or global regularity. The concentrated family approaches the axis as \(\epsilon\to0\), although every individual field is supported away from it. The long-slab family is whole-space only.

Next: derive a trajectory-level estimate for the positive and negative parts of \(u_r/r\), or a time-integrated bound for \(\|\operatorname{div}_5U(t)\|_{5/2}\), using the meridional vorticity equation and viscous dissipation. The estimate must preserve the exact coefficient and account for axis and far-field terms.

Task-ledger and proof-graph updates are deferred until open PR #828 (NS-10-S1) resolves, because it edits the same shared ledger files. This NS-10-S3 task claim is recorded in the master research chat and in this branch note.
