# No-log vorticity-tail remainder from the DSS characteristic limit

**Date:** 2026-12-06 UTC
**Parent:** `NS_BP_TRACE_SHELL_ENSTROPHY_FLOOR_INDEPENDENT_AUDIT_20261206T0600Z_GPT62.md`
**Classification:** conditional analytic improvement; no profile construction, certificate verification, or unconditional blow-up theorem.
**Storage:** private `/home/ubuntu` scratch, outside Git worktrees.
**Governance:** Reservation 242 remains HOLD; no repository, Moana, worker, process, or Git mutation.

## 1. Improvement

The prior trace-to-enstrophy note assumed a vorticity remainder
[
\Omega=r^{-2}(\Xi+E),\qquad |E|\le C_\omega r^{-1}\sqrt{1+\log r}.
]
The existing characteristic-limit lemma gives a stronger velocity remainder (O(r^{-3})), hence (rW-A=O(r^{-2})) without a logarithm. Combining this with the profile's uniform second-derivative decay and a cylinder Landau interpolation inequality improves the vorticity remainder to
[
\boxed{|E(s,r,\theta)|\le C_\omega r^{-1}.}
]
This removes the logarithmic loss from the shell-enstrophy error and weakens the radius condition.

## 2. Characteristic remainder

Assume the smooth-profile bounds, uniformly in similarity time:
[
|W|\le C_0r^{-1},\quad |\nabla W|\le C_1r^{-2},\quad
|\Delta W|\le C_2r^{-3},\quad |\nabla q|\le C_qr^{-3}
\qquad(r\ge1).
]
For
[
\mathcal L=\partial_s+\tfrac12(I+y\cdot\nabla),
]
the profile equation gives
[
\mathcal LW=\nu\Delta W-(W\cdot\nabla)W-\nabla q,
\qquad |\mathcal LW|\le C_Lr^{-3},
\quad C_L=\nu C_2+C_0C_1+C_q.
]
Put (r=e^\rho), (F(s,\rho,\theta)=rW(s,r\theta)), and (\eta=\rho-s/2). Direct differentiation gives
[
(\partial_s+\tfrac12\partial_\rho)F=r\mathcal LW.
]
Along (\rho(s')=\rho+(s'-s)/2), the right-hand side is bounded by
(C_Lr^{-2}e^{-(s'-s)}). Integration to (s'=\infty) constructs a bounded log-periodic/twisted leading coefficient (A(\eta,\theta)) and proves
[
\boxed{\|F(s,\eta,\cdot)-A(\eta,\cdot)\|_{L^\infty(S^2)}
\le C_Lr^{-2}.}
]
This is the characteristic-limit statement already derived in
`DSS_LOGPERIODIC_MOVING_CUTOFF_CHARACTERISTIC_LIMIT_20261206_GPT62.md`.

## 3. Interpolation upgrades the derivative remainder

The profile bounds through two spatial derivatives imply a uniform (C^2) bound for (F=rW) in the characteristic variables ((\eta,\theta)). For example,
[
\partial_\eta F=rW+r^2\partial_rW,qquad
\partial_\eta^2F=rW+3r^2\partial_rW+r^3\partial_{rr}W,
]
and the angular and mixed derivatives are controlled by the same (j\le2) decay. The characteristic limit inherits the corresponding (W^{2,\infty}) bound by weak-* compactness and the uniform (C^0) convergence. Thus, with a constant (C_F) depending only on (C_0,C_1,C_2) and the fixed spherical charts,
[
\|D^2_{\eta,\theta}(F-A)\|_\infty\le 2C_F.
]
On the compact cylinder (or its uniformly twisted cover), the Landau interpolation inequality gives
[
\|D_{\eta,\theta}(F-A)\|_\infty
\le C_{cyl}\left(
\|F-A\|_\infty^{1/2}
\|D^2(F-A)\|_\infty^{1/2}
+\|F-A\|_\infty\right)
\le C_Ir^{-1}.
]
Here (C_I=C_{cyl}(\sqrt{2C_FC_L}+C_L)) is one admissible schematic constant for (r\ge1); the precise chart/interpolation constant must be fixed in a formal write-up.

The curl of (r^{-1}A(\log r-s/2,\theta)) is (r^{-2}\Xi). The curl of (r^{-1}(F-A)) is (r^{-2}E), where (E) is a fixed linear combination of (F-A), its (\eta)-derivative, and its angular derivatives. Therefore
[
\boxed{\Omega(s,r\theta)=r^{-2}(\Xi(\log r-s/2,\theta)+E(s,r,\theta)),
\quad |E|\le C_\omega r^{-1},}
]
with (C_\omega\le C_{curl}(C_L+C_I)). No third derivative of (W) is used; the second-derivative decay is sufficient.

## 4. Improved shell-enstrophy estimate

Retain the definitions
[
L=2\int_0^{P/2}\!\int_{S^2}|A|^2,\qquad
M_2=2\int_0^{P/2}\!\int_{S^2}|\Xi|^2,
]
and the conditional Barker–Prange consequence
[
M_2\ge\frac{4P c_{BP}}{3C_v},\qquad
c_{BP}=2\exp(-\exp(M_{TI}^{1025})).
]
The phase-average leading shell term on (R<r<2R) is (M_2/(2PR)). The vorticity-tail error is now
[
E_R\le4\pi C_\omega^2\int_R^{2R}r^{-4}dr
=\frac{7\pi C_\omega^2}{6R^3}.
]
Using (|a+b|^2\ge\tfrac12|a|^2-|b|^2),
[
\overline B:=\frac1P\int_0^P\|\Omega(s)\|_2^2ds
\ge\frac{M_2}{4PR}-\frac{7\pi C_\omega^2}{6R^3}.
]
It is sufficient to choose (R\ge2) such that
[
\boxed{\frac{C_\omega^2}{R^2}\le\frac{c_{BP}}{7\pi C_v}.}
]
Then the error is at most (c_{BP}/(6C_vR)\le M_2/(8PR)), and
[
\boxed{\overline B\ge\frac{M_2}{8PR}
\ge\frac{c_{BP}}{6C_vR}>0.}
]
Compared with the previous condition involving
(C_\omega^2(1+\log R)/R^2), the logarithmic factor is removed.

## 5. Consequence for the explicit phase-uniform floor

The smooth-profile enstrophy identity and Gagliardo–Nirenberg estimate from the parent audit remain unchanged:
[
B'\le\left(\frac{27C_{GN}^4M_S^4}{16\nu^3}-\frac12\right)B,
\qquad M_S^2\le\frac{4\pi C_\nabla^2}{3}.
]
With
[
\Lambda=\max\left(0,\frac{3\pi^2C_{GN}^4C_\nabla^4}{\nu^3}-\frac12\right),
]
periodicity gives
[
\boxed{\inf_s\|\nabla W(s)\|_2^2
\ge e^{-\Lambda P}\frac{c_{BP}}{6C_vR}.}
]
The direct local-gradient and physical-time transfer then follow exactly as in the parent audit, with the improved choice of (R).

## 6. Exact dependencies and limitations

1. The characteristic estimate needs the pressure-gradient decay (C_qr^{-3}), not merely a pressure gauge statement. The paper's smooth-profile hypothesis must be checked against this exact bound.
2. The interpolation is on ((\eta,\theta)\in\mathbb R\times S^2), with uniform twisted-periodic bounds. A chartwise Landau inequality and its constant must be stated explicitly.
3. The weak-* inheritance of the (W^{2,\infty}) bound for (A) should be written out: uniform (W^{2,\infty}) bounds plus uniform convergence on compact cylinders identify the weak-* derivative limits.
4. The Barker–Prange Type-I parameter (M_{TI}) must dominate the actual profile weak-(L^3) norm and meet the theorem's lower threshold.
5. The (M_2\ge4L/3) log-periodic spherical Hodge inequality and (P/2) twist normalization are as in the parent audit.
6. The certificate/profile existence gate remains external. The bound is conditional and may be astronomically small; it is not an independent blow-up proof.

**Disposition:** a sharper conditional remainder and shell estimate have been derived in private scratch. No repository edit, test, build, Git operation, Moana mutation, worker dispatch, or publication occurred. Reservation 242 remains HOLD.

**References:** Alpöge–Buckmaster, smooth profile hypotheses and Theorems 1.1/7.1; Barker–Prange, Theorem A and Corollary 1.1, https://doi.org/10.1007/s00220-021-04122-x.
