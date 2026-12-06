# NS-10-S10 — Critical scaling and induced meridional drift for concentrated swirl data

- Date: 2026-12-06
- Parent: NS-10 — Q4 localized vortex-compression feedback
- Branch: \`research/NS-10-S10-critical-scaling-drift-onset-20261206\`
- Base commit: \`7813cc6a6f59b237058f2d4eca770ae9791e4200\`
- Evidence level: R1 — exact scaling identities and an exact initial-acceleration identity
- Status: analytic scaling result; not a full Navier–Stokes trajectory estimate or blow-up theorem

## 1. Question and result

The NS-10-S6 heat-only construction uses a concentrated five-dimensional swirl scalar with amplitude \(\varepsilon^{-3/2}\). Its accumulated zero-drift heat response is \(O(\varepsilon\nu^{-2})\), but that amplitude is subcritical for the physical three-dimensional velocity. This note computes the complete one-parameter scaling family and identifies the Navier–Stokes critical amplitude.

Let \(X=(X',z)\in\mathbb R^4\times\mathbb R\), \(r=|X'|\), and let \(\Phi\in C_c^\infty(\mathbb R^5)\) be real-valued and radial in \(X'\). Define
\[
\xi_{\varepsilon,\alpha}(r,z)
=\varepsilon^{-\alpha}\Phi(r/\varepsilon,z/\varepsilon),
\qquad
u^\theta_{0,\varepsilon,\alpha}(r,z)
=r\,\xi_{\varepsilon,\alpha}(r,z),
\]
with \(u^r_0=u^z_0=0\). The corresponding three-dimensional velocity is smooth, compactly supported, axisymmetric, and divergence-free. Write
\[
U(y)=|y'|\Phi(|y'|,y_3)e_\theta,
\qquad y\in\mathbb R^3.
\]
Then
\[
u_{0,\varepsilon,\alpha}(x)
=\varepsilon^{1-\alpha}U(x/\varepsilon).
\]

**Main conclusion.** The Navier–Stokes critical value is \(\alpha=2\), because
\[
\|u_{0,\varepsilon,\alpha}\|_{L^3(\mathbb R^3)}
=\varepsilon^{2-\alpha}\|U\|_3,
\qquad
\|u_{0,\varepsilon,\alpha}\|_{\dot H^{1/2}(\mathbb R^3)}
=\varepsilon^{2-\alpha}\|U\|_{\dot H^{1/2}}.
\]
Thus the S6 choice \(\alpha=3/2\) has critical norm \(O(\varepsilon^{1/2})\) and, for fixed \(\nu>0\), lies in the classical small-\(L^3\)-data global-regularity regime for sufficiently small \(\varepsilon\). The critical choice \(\alpha=2\) has scale-invariant critical norm, energy \(O(\varepsilon)\), and no concentration-induced small parameter in the initial meridional-drift impulse.

This identifies the correct scaling for a possible large-data Q4 investigation. It does not construct a singular solution.

## 2. Exact scaling table

For \(1\le p<\infty\) and \(s\ge0\), the physical velocity scaling gives
\[
\|u_{0,\varepsilon,\alpha}\|_{L^p(\mathbb R^3)}
=\varepsilon^{1-\alpha+3/p}\|U\|_p,
\]
and, whenever the displayed homogeneous Sobolev norm is finite,
\[
\|u_{0,\varepsilon,\alpha}\|_{\dot H^s(\mathbb R^3)}
=\varepsilon^{1-\alpha+3/2-s}\|U\|_{\dot H^s}.
\]
In particular,
\[
\|u_{0,\varepsilon,\alpha}\|_3
=\varepsilon^{2-\alpha}\|U\|_3,
\qquad
\|u_{0,\varepsilon,\alpha}\|_{\dot H^{1/2}}
=\varepsilon^{2-\alpha}\|U\|_{\dot H^{1/2}},
\]
and
\[
E_{\varepsilon,\alpha}
:=\frac12\|u_{0,\varepsilon,\alpha}\|_2^2
=\frac12\varepsilon^{5-2\alpha}\|U\|_2^2
=\frac{1}{2\pi}\varepsilon^{5-2\alpha}
\|\Phi\|_{L^2(\mathbb R^5)}^2.
\]
The last equality uses the standard five-dimensional lift normalization from NS-10-S6.

The lifted scalar and source satisfy the exact identities
\[
\|\nabla_5\xi_{\varepsilon,\alpha}\|_2
=\varepsilon^{3/2-\alpha}\|\nabla_5\Phi\|_2,
\]
\[
\|\partial_z(\xi_{\varepsilon,\alpha}^2)\|_{L^2(\mathbb R^5)}
=\varepsilon^{3/2-2\alpha}
\|\partial_{y_5}(\Phi^2)\|_2.
\]

For reference, the exponents are:

| Quantity | Power of \(\varepsilon\) |
|---|---:|
| \(\|u_0\|_3\), \(\|u_0\|_{\dot H^{1/2}}\) | \(2-\alpha\) |
| Kinetic energy \(E_{\varepsilon,\alpha}\) | \(5-2\alpha\) |
| \(\|\nabla_5\xi_{\varepsilon,\alpha}\|_2\) | \(3/2-\alpha\) |
| \(\|\partial_z(\xi_{\varepsilon,\alpha}^2)\|_{L^2_5}\) | \(3/2-2\alpha\) |

## 3. Exact initial meridional acceleration

Assume the fixed profile has genuine axial dependence, for example
\[
\partial_z(r\Phi(r,z)^2)\not\equiv0.
\]
For a pure-swirl initial velocity, the cylindrical convective acceleration is
\[
(u_0\cdot\nabla)u_0
=-\frac{(u^\theta_0)^2}{r}e_r.
\]
Define the centrifugal field
\[
F_{\varepsilon,\alpha}
:=\frac{(u^\theta_{0,\varepsilon,\alpha})^2}{r}e_r
=r\,\xi_{\varepsilon,\alpha}^2 e_r.
\]
At time zero the viscous term has only an azimuthal component. Taking the meridional part of the Navier–Stokes equation and using the pressure Poisson equation therefore gives the exact identity
\[
\boxed{\quad
\partial_t u_{\rm mer}(0)
=F_{\varepsilon,\alpha}-\nabla p_0
=\mathbb P_{\mathbb R^3}F_{\varepsilon,\alpha},
\qquad
\Delta p_0=\nabla\cdot F_{\varepsilon,\alpha}.
\quad}
\]
Here \(\mathbb P_{\mathbb R^3}\) is the Leray projection.

Let
\[
F_\Phi(y)=|y'|\Phi(|y'|,y_3)^2e_r.
\]
Then
\[
F_{\varepsilon,\alpha}(x)
=\varepsilon^{1-2\alpha}F_\Phi(x/\varepsilon).
\]
The Leray projection is a homogeneous order-zero Fourier multiplier and commutes with spatial dilations. Consequently,
\[
\boxed{\quad
\|\partial_t u_{\rm mer}(0)\|_{L^2(\mathbb R^3)}
=\varepsilon^{5/2-2\alpha}
\|\mathbb P_{\mathbb R^3}F_\Phi\|_2.
\quad}
\]
The profile factor is strictly positive under the axial-dependence assumption: \(\nabla\times F_\Phi=(\partial_z(|y'|\Phi^2))e_\theta\) is then nonzero, so \(F_\Phi\) is not a gradient and its Leray projection cannot vanish.

This proves that the heat-only drift \(V=0\) is not an invariant subspace for these data: a nonzero meridional velocity is generated immediately.

## 4. Diffusive-time impulse diagnostic

The natural diffusion time at concentration scale \(\varepsilon\) is
\[
t_{\rm diff}=\frac{\varepsilon^2}{\nu}.
\]
Compare the first-order Taylor impulse from the exact initial acceleration with the initial swirl \(L^2\) norm. Since
\[
\|u^\theta_{0,\varepsilon,\alpha}\|_2
=\varepsilon^{5/2-\alpha}\|U\|_2,
\]
we obtain the exact dimensionless ratio
\[
\boxed{\quad
\frac{t_{\rm diff}
\|\partial_t u_{\rm mer}(0)\|_2}
{\|u^\theta_{0,\varepsilon,\alpha}\|_2}
=
\frac{\varepsilon^{2-\alpha}}{\nu}
\frac{\|\mathbb P F_\Phi\|_2}{\|U\|_2}.
\quad}
\]
This is an initial-acceleration diagnostic only. It is not an estimate of the actual meridional velocity at \(t=t_{\rm diff}\): no uniform Taylor-remainder estimate on that interval is proved here.

Its significance is the scaling. For \(\alpha<2\), the first-order impulse ratio tends to zero with \(\varepsilon\). At the critical value \(\alpha=2\), it is independent of \(\varepsilon\). Shrinking a critical profile therefore does not by itself make the meridional drift perturbatively small relative to the swirl on the diffusive scale.

## 5. Heat-only response scaling

Let \(F(s)=e^{s\Delta_5}\Phi\) and
\[
H(\tau)=\int_0^\tau e^{(\tau-s)\Delta_5}
\partial_z(F(s)^2)\,ds.
\]
For the zero-drift heat model
\[
\partial_t\xi=\nu\Delta_5\xi,
\qquad
\partial_t\eta=\nu\Delta_5\eta+\partial_z(\xi^2),
\qquad \eta(0)=0,
\]
the exact rescaling is
\[
\eta^{\rm heat}_{\varepsilon,\alpha}(x,t)
=\nu^{-1}\varepsilon^{1-2\alpha}
H\left(\frac{\nu t}{\varepsilon^2},\frac{x}{\varepsilon}\right).
\]
Because \(\|f(\cdot/\varepsilon)\|_{L^{5,1}(\mathbb R^5)}
=\varepsilon\|f\|_{L^{5,1}}\), the S6 global-time heat-response theorem yields
\[
\boxed{\quad
\int_0^\infty
\|\eta^{\rm heat}_{\varepsilon,\alpha}(t)\|_{L^{5,1}(\mathbb R^5)}\,dt
=
\nu^{-2}\varepsilon^{4-2\alpha}
\int_0^\infty\|H(\tau)\|_{L^{5,1}}\,d\tau.
\quad}
\]
This is a scaling identity for the decoupled heat model, not for the full drift-coupled Navier–Stokes trajectory.

## 6. The two decisive regimes

### S6 amplitude: \(\alpha=3/2\)

The exact exponents are
\[
\|u_0\|_3=O(\varepsilon^{1/2}),\quad
E=O(\varepsilon^2),\quad
\|\nabla_5\xi_0\|_2=O(1),
\]
\[
\|\partial_z(\xi_0^2)\|_{L^2_5}
=O(\varepsilon^{-3/2}),\quad
\|\partial_tu_{\rm mer}(0)\|_2
=O(\varepsilon^{-1/2}),
\]
\[
\int_0^\infty\|\eta^{\rm heat}(t)\|_{5,1}\,dt
=O(\varepsilon\nu^{-2}),
\]
and the first-order diffusive-time impulse ratio is \(O(\varepsilon^{1/2}/\nu)\).

For fixed \(\Phi\) and \(\nu>0\), the physical \(L^3\) norm eventually falls below the classical small-data threshold. Hence sufficiently small members of this family generate global regular solutions. The diverging lifted source \(L^2\) norm is not evidence of blow-up; this particular concentration family is subcritical in the physical velocity.

### Navier–Stokes critical amplitude: \(\alpha=2\)

Now
\[
\|u_0\|_3=\|U\|_3,\quad
\|u_0\|_{\dot H^{1/2}}=\|U\|_{\dot H^{1/2}},
\quad E=O(\varepsilon),
\]
\[
\|\nabla_5\xi_0\|_2=O(\varepsilon^{-1/2}),\quad
\|\partial_z(\xi_0^2)\|_{L^2_5}
=O(\varepsilon^{-5/2}),
\]
\[
\|\partial_tu_{\rm mer}(0)\|_2
=O(\varepsilon^{-3/2}),\quad
\int_0^\infty\|\eta^{\rm heat}(t)\|_{5,1}\,dt
=O(\nu^{-2}).
\]
The first-order diffusive-time impulse ratio is \(O(\nu^{-1})\), independent of concentration.

Thus the critical family can have vanishing kinetic energy while retaining a fixed critical norm. The small-data theorem no longer improves as \(\varepsilon\to0\), and the zero-drift heat response no longer vanishes with \(\varepsilon\). This is the appropriate scaling regime for a large-data blow-up investigation, but it is not sufficient to produce blow-up: the profile may still be small in \(L^3\), and the full meridional dynamics remains to be controlled.

## 7. Consequence for Q4 and next proof obligation

The S6 \(O(\varepsilon)\) heat-response result corresponds to a subcritical physical velocity family. It cannot be extrapolated to a Navier–Stokes-critical concentration family. At critical scaling, both the heat-model response and the initial meridional-drift impulse are concentration-invariant.

Together with NS-10-S9, this narrows the next target. A useful Q4 closure must control the full derivative-transfer term
\[
(\partial_zV)\cdot\nabla_5(\xi^2)
\]
on the same critical unforced trajectory, with time-integrated viscous damping or a PDE-specific cancellation. A divergence-only bound is already ruled out by the S9 smooth-data obstruction.

**Proved here:** exact physical and lifted scaling identities; the exact initial meridional acceleration identity; nonvanishing of that acceleration for an axially varying profile; the initial-acceleration/diffusive-time scaling diagnostic; and the general-\(\alpha\) heat-only response scaling.

**Not proved:** a uniform estimate for the actual drift at diffusive time; a critical-scale commutator bound; a global regularity or blow-up theorem; or a finite-time singularity from any member of this family.

## 8. Reproducibility

Run:
\`\`\`bash
python3 -B -W error research/check_ns10_s10_critical_scaling_drift_onset.py
python3 -O -B -W error research/check_ns10_s10_critical_scaling_drift_onset.py
python3 -OO -B -W error research/check_ns10_s10_critical_scaling_drift_onset.py
\`\`\`

The checker verifies exact rational scaling exponents and the two distinguished regimes. It does not numerically solve Navier–Stokes, evaluate the Leray projection for a specific profile, or certify the analytic identities.
