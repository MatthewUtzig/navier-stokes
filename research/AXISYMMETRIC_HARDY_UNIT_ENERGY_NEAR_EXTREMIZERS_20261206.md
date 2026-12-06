# Energy-normalized smooth swirl near-extremizers for the centrifugal radial Hardy operator

- Date: 2026-12-06 UTC
- Task: NS-09-S1 (child of NS-09)
- Parent result: PR #839, \`NS09_CENTRIFUGAL_FORCING_HMINUS1_DUHAMEL_BOUND_20261206.md\`
- Base main SHA: \`658c7ed9f0a1ae6e146d204be5336e0d36e022ad\`
- Evidence: R1 — analytic construction with exact-rational exponent regression
- Status: proved kinematic lemma; independent mathematical review and PDE-dynamical closure remain open

## 1. Result

For every \(p>1\) and every prescribed kinetic energy \(E_0>0\), there is a sequence of smooth, compactly supported, divergence-free, axisymmetric pure-swirl fields \(u_L=u_{\theta,L}e_\theta\), each supported away from the symmetry axis, for which the radial Hardy ratio associated with
\[
q_L=\frac{u_{\theta,L}^2}{r},\qquad
\Phi_L(r,z)=-\int_r^\infty q_L(s,z)\,ds
\]
converges to the sharp constant \(p/2\). Equivalently, the constant \(p\) in
\[
\|\partial_z\Phi_L(\cdot,z)\|_{L^p(r\,dr)}
\leq p\|u_{\theta,L}\partial_z u_{\theta,L}(\cdot,z)\|_{L^p(r\,dr)}
\]
cannot be reduced using only positivity of \(q\), smooth compact support away from the axis, and a fixed finite kinetic-energy bound.

This is a kinematic sharpness result. It is not a Navier–Stokes trajectory, a blow-up construction, or a uniform \(H^1\) bound.

## 2. The radial Hardy extremizing sequence

Fix \(p>1\), set \(\alpha=2/p\), and choose a nonzero \(\chi\in C_c^\infty((0,1))\), \(\chi\geq0\). For \(L\geq1\), define
\[
F_L(r)=r^{-\alpha}\chi\!\left(\frac{\log r}{L}\right),
\qquad
f_L(r)=-F_L'(r).
\]
Then \(f_L\in C_c^\infty((0,\infty))\), its support is a compact annulus contained in \((1,e^L)\), and
\[
\int_r^\infty f_L(s)\,ds=F_L(r).
\]
Writing \(s=(\log r)/L\), differentiation gives
\[
f_L(r)=r^{-\alpha-1}
\left(\alpha\chi(s)-\frac1L\chi'(s)\right).
\]
The logarithmic change of variables \(t=\log r\) yields the exact identities
\[
\int_0^\infty r|F_L(r)|^p\,dr
=L\int_0^1|\chi(s)|^p\,ds,
\]
and
\[
\int_0^\infty r^{p+1}|f_L(r)|^p\,dr
=L\int_0^1
\left|\alpha\chi(s)-\frac1L\chi'(s)\right|^p\,ds.
\]
Since \(\chi,\chi'\) are bounded and compactly supported, dominated convergence gives
\[
\frac{\|F_L\|_{L^p(r\,dr)}}
{\|r^{1+1/p}f_L\|_{L^p(dr)}}
=
\left(
\frac{\int_0^1|\chi|^p}
{\int_0^1|\alpha\chi-L^{-1}\chi'|^p}
\right)^{1/p}
\longrightarrow \frac1\alpha=\frac p2.
\]
This realizes the sharp constant in the weighted radial Hardy inequality.

## 3. Compactly supported axisymmetric swirl realization

Choose \(g\in C_c^\infty(\mathbb R)\) with
\[
\int_{\mathbb R}g(z)\,dz=0,\qquad g'\not\equiv0.
\]
Choose \(h\in C_c^\infty(\mathbb R)\), \(h\geq0\), that equals \(1\) on an open neighborhood of \(\operatorname{supp}g\). In particular, \(h'=0\) on \(\operatorname{supp}g'\).

For each \(L\), choose \(H_L\in C_c^\infty((0,\infty))\), \(H_L\geq0\), strictly positive on an open neighborhood of \(\operatorname{supp}f_L\). Let
\[
m_L=\min_{\operatorname{supp}f_L}H_L^2>0.
\]
Choose \(\delta_L>0\) so that
\[
\delta_L\|g\|_\infty\|f_L\|_\infty<\frac12m_L.
\]
Define
\[
Q_L(r,z)=H_L(r)^2h(z)^2+\delta_Lg(z)f_L(r).
\]

If \(g(z)f_L(r)\ne0\), then \(h(z)=1\), \(H_L(r)^2\geq m_L\), and hence \(Q_L(r,z)>m_L/2\). Where the perturbation vanishes, \(Q_L=(H_Lh)^2\). Moreover, the perturbation is supported strictly inside the region where \(H_Lh\) is positive. Thus the square root is smooth: it is the smooth square root of a strictly positive function on the perturbation region and agrees with \(H_Lh\) near the boundary of the compact support. Consequently \(Q_L\geq0\), \(\sqrt{Q_L}\) is smooth, and \(Q_L\) is compactly supported in \((0,\infty)\times\mathbb R\).

Set
\[
A_L=2\pi
\left(\int_0^\infty r^2H_L(r)^2\,dr\right)
\left(\int_{\mathbb R}h(z)^2\,dz\right)>0,
\qquad
\lambda_L=\frac{E_0}{A_L},
\]
and define
\[
q_L(r,z)=\lambda_LQ_L(r,z),\qquad
u_{\theta,L}(r,z)=\sqrt{r q_L(r,z)},\qquad
u_L=u_{\theta,L}e_\theta.
\]
Each field is smooth and compactly supported away from \(r=0\). Since it is a pure axisymmetric swirl with no \(\theta\)-dependence, \(\nabla\cdot u_L=0\).

The cylindrical kinetic-energy identity and the zero-mean condition on \(g\) give
\[
\begin{aligned}
\|u_L\|_{L^2(\mathbb R^3)}^2
&=2\pi\int_{\mathbb R}\int_0^\infty
u_{\theta,L}^2\,r\,dr\,dz\\
&=2\pi\lambda_L\int_{\mathbb R}\int_0^\infty
r^2Q_L(r,z)\,dr\,dz\\
&=\lambda_L A_L=E_0.
\end{aligned}
\]
Thus the construction has exactly the same prescribed finite kinetic energy for every \(L\). No uniform bound on \(\|\nabla u_L\|_2\) is asserted.

## 4. Exact recovery of the Hardy ratio

On \(\operatorname{supp}g'\), \(h=1\) and \(h'=0\). Therefore
\[
\partial_zq_L(r,z)=\lambda_L\delta_Lg'(z)f_L(r).
\]
For any \(z\) with \(g'(z)\ne0\),
\[
-\int_r^\infty\partial_zq_L(s,z)\,ds
=-\lambda_L\delta_Lg'(z)F_L(r).
\]
The common scalar \(\lambda_L\delta_Lg'(z)\) cancels from the Hardy ratio, so
\[
\frac{
\left\|-\int_{(\cdot)}^\infty\partial_zq_L(s,z)\,ds\right\|_{L^p(r\,dr)}
}{
\|r^{1+1/p}\partial_zq_L(\cdot,z)\|_{L^p(dr)}
}
=
\frac{\|F_L\|_{L^p(r\,dr)}}
{\|r^{1+1/p}f_L\|_{L^p(dr)}}
\longrightarrow \frac p2.
\]
Finally, \(q_L=u_{\theta,L}^2/r\) implies
\[
r^{1+1/p}\partial_zq_L
=2r^{1/p}u_{\theta,L}\partial_zu_{\theta,L},
\]
and therefore
\[
\|r^{1+1/p}\partial_zq_L\|_{L^p(dr)}
=2\|u_{\theta,L}\partial_zu_{\theta,L}\|_{L^p(r\,dr)}.
\]
The corresponding swirl-form constant is \(p\), and the sequence proves its sharpness.

## 5. Correction to the earlier scratch realization

The earlier scratch construction used a radial baseline independent of \(z\). That baseline made \(q_L\) noncompact in the axial variable, so it did not establish the claimed compactly supported finite-energy realization as written. The present construction inserts an axial cutoff \(h(z)^2\), keeps that cutoff constant on the perturbation region, and uses a zero-mean perturbation to normalize the kinetic energy exactly. It therefore repairs the compact-support gap and proves the fixed-energy statement.

## 6. Consequence for the Navier–Stokes programme

The projection-specific radial Hardy estimate in PR #839 is sharp even after imposing:
- \(q=u_\theta^2/r\geq0\);
- smoothness and compact support away from the axis;
- exact divergence-free axisymmetric velocity structure;
- any prescribed positive kinetic energy.

Thus no better universal Hardy coefficient can follow from those static constraints alone. A stronger centrifugal-source estimate must use additional dynamical information, a stronger norm, or a restricted solution class.

The next mathematical obligation is to determine whether the circulation equation
\[
(\partial_t+u_r\partial_r+u_z\partial_z)\Gamma
=\nu(\partial_{rr}-r^{-1}\partial_r+\partial_{zz})\Gamma,
\qquad \Gamma=ru_\theta,
\]
forces a time-integrated exclusion or quantitative penalty for these long-logarithmic-range near-extremizers. Such an estimate must include transport, diffusion, and axis-boundary terms explicitly and must not be inferred from the energy inequality alone.

## 7. Dependencies, validation, and limitations

- Parent: NS-09, the Q2 pressure/strain feedback route.
- Prior result: PR #839, which establishes the energy-class \(L^{4/3}_t\dot H^{-1}_x\) centrifugal-source estimate and its \(L^4_tL^2_x\) Stokes-response corollary.
- Validation: \`python3 -B research/check_ns09_s1_hardy_unit_energy.py\`; \`git diff --check\`; JSON parsing for the task and proof-dependency ledgers.
- The checker verifies exact exponent cancellation, the \(p/2\) limiting constant, the factor \(2\) between the \(q\)- and swirl-form denominators, and invariance of the ratio under energy normalization. It does not prove dominated convergence, smooth square-root gluing, the Hardy inequality, Mihlin boundedness, or any Navier–Stokes evolution estimate; those are addressed analytically above.
- Evidence level: R1. Independent review is still required for R2.
- This does not construct a time-dependent solution, bound the near-extremizers uniformly in \(H^1\), close the Gamma-equation time integrability, control meridional self-advection, establish a continuation criterion, or prove finite-time breakdown.
