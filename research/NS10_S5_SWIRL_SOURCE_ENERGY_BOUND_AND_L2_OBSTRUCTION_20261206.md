# NS-10-S5: Energy-class control and critical obstruction for the swirl source in the Q4 quotient equation

**Date:** 2026-12-06 UTC
**Task:** NS-10-S5, child of NS-10 (Q4 localized vortex-compression feedback)
**Base:** \`ce6d65d3feec5c0d0ec5de5cc9c0720570386f81\`
**Evidence:** R1 — conditional analytic estimates with exact scaling checks
**Scope:** Smooth, decaying, axisymmetric unforced 3D Navier–Stokes with swirl, lifted to \(\mathbb R^5=\mathbb R^4_{y'}\times\mathbb R_z\).
**Boundary:** This does not prove a full Q4 trajectory estimate, global regularity, or blow-up.

## 1. Exact lifted quotient equation

Write
\[
u=u^r e_r+u^\theta e_\theta+u^z e_z,\qquad
F=\frac{u^\theta}{r},\qquad q=\frac{\omega^\theta}{r}.
\]
For \(y' \in \mathbb R^4\), \(r=|y'|\), define
\[
U(y',z)=\left(\frac{u^r(r,z)}r y',u^z(r,z)\right).
\]
Smooth axis regularity makes \(F,q\) regular radial lifts at \(r=0\). The standard axisymmetric vorticity equation gives
\[
\boxed{\partial_tq+U\cdot\nabla_5q
=\nu\Delta_5q+\partial_z(F^2).}\tag{1}
\]
Indeed, the swirl source in the \(\omega^\theta\) equation is
\(r^{-1}\partial_z((u^\theta)^2)\); dividing by \(r\) gives
\(r^{-2}\partial_z((u^\theta)^2)=\partial_z((u^\theta/r)^2)\).
The lifted divergence is
\[
\operatorname{div}_5U=2u^r/r.
\]
Under the canonical decaying stream-function normalization used in NS-10-S1,
\[
\operatorname{div}_5U=-2\partial_z(-\Delta_5)^{-1}q,\qquad
\|\operatorname{div}_5U\|_{5/2}\le 2C_H Q(t),\quad
Q(t)=\|q(t)\|_{5/3}.\tag{2}
\]

## 2. Energy-class control of the swirl factor

The 5D radial measure is \(|S^3|r^3\,dr\,dz=2\pi^2r^3\,dr\,dz\), while the physical axisymmetric 3D measure is \(2\pi r\,dr\,dz\). Consequently,
\[
\|F\|_{L^2(\mathbb R^5)}^2=\pi\|u^\theta\|_{L^2(\mathbb R^3)}^2,
\]
and
\[
\|\nabla_5F\|_2^2
=\pi\left(\|\partial_z u^\theta\|_{L^2_3}^2+
\|\partial_ru^\theta-u^\theta/r\|_{L^2_3}^2\right)
\le 2\pi\|\nabla u\|_{L^2_3}^2.\tag{3}
\]
Thus, for a smooth unforced solution with
\(E_0=\frac12\|u_0\|_2^2\), the energy inequality implies
\[
\|F\|_{L^\infty_tL^2_5}^2\le 2\pi E_0,\qquad
\|\nabla_5F\|_{L^2_tL^2_5}^2\le 2\pi E_0/\nu.\tag{4}
\]

## 3. Two source bounds that do follow from energy

### 3.1 An \(L^1_{t,x}\) bound and a Kato estimate

The source \(S=\partial_z(F^2)\) satisfies
\[
\|S(t)\|_{L^1_5}
\le 2\|F(t)\|_2\|\partial_zF(t)\|_2.
\]
Therefore
\[
\boxed{\int_0^T\|S(t)\|_1\,dt
\le 4\pi E_0\sqrt{T/\nu}.}\tag{5}
\]
For smooth decaying solutions, Kato's inequality applied to (1) gives
\[
\frac{d}{dt}\|q\|_1
\le \int_{\mathbb R^5}|\operatorname{div}_5U|\,|q|\,dy
+\|S\|_1.
\]
Using (2),
\[
\boxed{\frac{d}{dt}\|q(t)\|_1
\le 2C_H Q(t)^2+2\|F(t)\|_2\|\partial_zF(t)\|_2.}\tag{6}
\]
In particular, if \(Q\in L^2(0,T)\), then \(q\) remains bounded in
\(L^\infty(0,T;L^1_5)\), with the swirl contribution controlled by (5).
This is conditional on the canonical potential identity and does not itself
bound \(Q\).

### 3.2 The source is controlled in \(L^2_t\dot W^{-1,5/4}_x\)

Five-dimensional Sobolev and interpolation give
\[
\|F\|_{10/3}\le S_5\|\nabla_5F\|_2,\qquad
\|F\|_{5/2}^2\le \|F\|_2\|F\|_{10/3}.
\]
Since \(\|F^2\|_{5/4}=\|F\|_{5/2}^2\),
\[
\boxed{\|F^2\|_{L^2(0,T;L^{5/4}_5)}
\le S_5\|F\|_{L^\infty_tL^2_5}
\|\nabla_5F\|_{L^2_tL^2_5}
\le \frac{2\pi S_5 E_0}{\sqrt\nu}.}\tag{7}
\]
Thus \(S=\partial_z(F^2)\) belongs to
\(L^2_t\dot W^{-1,5/4}_5\) with an energy-class bound.

As a linear consequence, let \(q_{\rm src}\) solve
\[
(\partial_t-\nu\Delta_5)q_{\rm src}=\partial_z(F^2),
\qquad q_{\rm src}(0)=0.
\]
The standard \(L^2_tL^{5/4}_x\) maximal-regularity estimate for the heat
operator, followed by
\(\dot W^{1,5/4}(\mathbb R^5)\hookrightarrow L^{5/3}(\mathbb R^5)\), yields
\[
\boxed{\|q_{\rm src}\|_{L^2_tL^{5/3}_5}
\le C_{\rm MR}\nu^{-1}
\|F^2\|_{L^2_tL^{5/4}_5}
\le 2\pi C_{\rm MR}S_5 E_0\nu^{-3/2}.}\tag{8}
\]
Here \(C_{\rm MR}\) includes the dimension-five Sobolev and maximal-regularity
constants. Equation (8) controls only the heat response to the swirl source;
it is not an estimate for the full drift-coupled \(q\).

### 3.3 Endpoint scaling: energy-class source control does not give pointwise Q

The time-integrated estimates above cannot be upgraded to a uniform-in-time
bound for the linear heat response using only the same energy norms. Choose a
nonzero smooth (F), compactly supported in ((0,1)\times\mathbb R^5) and
radial in (y'\), and define, for (lambda\ge1),
\[
F_\lambda(t,y)=\lambda^{5/2}F(\lambda^2(t-t_0),\lambda y).
\]
Its support has duration (\lambda^{-2}\), and the energy-class norms are
invariant:
\[
\|F_\lambda\|_{L^\infty_tL^2_5}=\|F\|_{L^\infty_tL^2_5},\qquad
\|\nabla F_\lambda\|_{L^2_tL^2_5}=\|\nabla F\|_{L^2_tL^2_5},
\]
\[
\|F_\lambda^2\|_{L^2_tL^{5/4}_5}=\|F^2\|_{L^2_tL^{5/4}_5}.
\]
If (q_{\rm src}) solves the zero-initial-data heat equation forced by
\(\partial_z(F^2)\), then
\[
q_{{\rm src},\lambda}(t,y)=\lambda^4q_{\rm src}(\lambda^2(t-t_0),\lambda y)
\]
is the exact response to (F_\lambda). At the end of the pulse,
\[
\|q_{{\rm src},\lambda}(t_0+\lambda^{-2})\|_{5/3}
=\lambda\|q_{\rm src}(1)\|_{5/3}.
\]
In contrast, its (L^2_tL^{5/3}_5\) norm is invariant, and
\(\|\partial_z(F_\lambda^2)\|_{L^1_{t,x}}\) scales like \(\lambda^{-1}\).
Thus the energy-class source norms and the maximal-regularity estimate are
consistent with arbitrarily large instantaneous (Q_{\rm src}(t)). This is
an endpoint obstruction for the *linear source-response map*, not a
counterexample to the coupled Navier--Stokes system.

The same scaling shows why the drift cannot be ignored in a high-(Q)
regime. The response (q_{{\rm src},\lambda}) has amplitude \(\lambda^4\);
its stream function \((-\Delta_5)^{-1}q_{{\rm src},\lambda}\) and lifted
meridional drift (U_\lambda) have amplitude \(\lambda^2\). Hence
\(U_\lambda\cdot\nabla q_{{\rm src},\lambda}\) has amplitude
\(\lambda^7\), while both the time derivative and swirl source have
amplitude \(\lambda^6\). For a base profile with nonzero drift term, the
drift/source ratio therefore grows like \(\lambda\), exactly the growth
factor of \(Q_{{\rm src},\lambda}\). High-(Q) amplification leaves the
perturbative linear-source regime at the same scale at which the Q4
compression threshold becomes relevant.

## 4. Why the direct \(L^2\) quotient-energy estimate does not close

Multiplying (1) by \(q\) and integrating gives the exact identity
\[
\frac12\frac{d}{dt}\|q\|_2^2+\nu\|\nabla_5q\|_2^2
=\frac12\int(\operatorname{div}_5U)q^2
-\int(\partial_zq)F^2.\tag{9}
\]
The direct Cauchy–Schwarz/Young treatment of the last term would require
\[
\left|\int(\partial_zq)F^2\right|
\le \|\nabla_5q\|_2\|F\|_4^2
\le \frac\nu2\|\nabla_5q\|_2^2+\frac1{2\nu}\|F\|_4^4.\tag{10}
\]
But the energy class (4) gives \(F\in L^\infty_tL^2_5\cap
L^2_t\dot H^1_5\), hence the spatial Sobolev endpoint \(L^{10/3}_5\),
not \(L^4_5\). The missing \(L^4\) estimate is not a bookkeeping issue.

To see the functional obstruction, choose nonnegative nonzero
\(\phi\in C_c^\infty(\mathbb R^4)\), \(\chi\in C_c^\infty(\mathbb R)\), and
\[
F(y',z)=\phi(y')\chi(z),\qquad
q(y',z)=z\phi(y')\chi(z).
\]
Then integration by parts gives the strictly positive pairing
\[
\int_{\mathbb R^5}(\partial_zq)F^2
=\frac23\left(\int_{\mathbb R^4}\phi^3\right)
\left(\int_{\mathbb R}\chi^3\right)>0.\tag{11}
\]
For \(\lambda\ge1\), set
\[
F_\lambda(y)=\lambda^{3/2}F(\lambda y),\qquad
q_\lambda(y)=\lambda^{3/2}q(\lambda y).
\]
In dimension five,
\[
\|F_\lambda\|_2=\lambda^{-1}\|F\|_2,\quad
\|\nabla F_\lambda\|_2=\|\nabla F\|_2,
\]
and the same holds for \(q_\lambda\), whereas
\[
\boxed{\int(\partial_zq_\lambda)F_\lambda^2
=\lambda^{1/2}\int(\partial_zq)F^2.}\tag{12}
\]
Therefore no uniform bound of this trilinear source pairing by the natural
\(H^1_5\) norms of \(q\) and \(F\) can hold. This is a functional
counterexample to the direct energy closure, not a Navier–Stokes blow-up
construction. The \(q\) test can be realized as a meridional vorticity
quotient through the decaying stream-function inverse; \(u^\theta=rF\)
realizes the swirl factor.

## 5. Weighted-measure tradeoff: energy compatibility versus divergence-free transport

For a power weight (d\mu_\alpha=r^{\alpha+3}\,dr\,dz), the meridional
transport field (V=(u^r,u^z)) has weighted divergence
\[
\operatorname{div}_{\mu_\alpha}V
= r^{-(\alpha+3)}\partial_r(r^{\alpha+3}u^r)+\partial_z u^z
=(\alpha+2)\frac{u^r}{r},
\]
where the last identity uses three-dimensional incompressibility. Thus
transport is divergence-free in the physical cylindrical measure
\(d\mu_{-2}=r\,dr\,dz\), but in the energy-compatible five-dimensional
measure \(d\mu_0=r^3\,dr\,dz\) its compression is exactly
\(2u^r/r=\operatorname{div}_5U\).

The source has the weighted bound
\[
\|\partial_z(F^2)\|_{L^1(d\mu_\alpha)}
\le 2\left(\int |u^\theta|^2r^{\alpha+1}\,dr\,dz\right)^{1/2}
\left(\int |\partial_zu^\theta|^2r^{\alpha+1}\,dr\,dz\right)^{1/2}.
\]
The physical kinetic-energy and dissipation terms carry weight (r\,dr\,dz),
so \(\alpha=0\) is the natural power weight for which this source estimate
closes directly from the standard energy inequality. The unique power weight
that removes transport compression is \(\alpha=-2\), for which the source
requires the stronger quantity
\(\int |\partial_zu^\theta|^2r^{-1}\,dr\,dz\).

That stronger source norm is not controlled by the standard energy class.
For fixed nonzero smooth compactly supported profiles \(\psi,\chi\), with
\(\psi\) smooth radial at the axis and \(\chi'\not\equiv0\), take
\[
u^\theta_\epsilon(r,z)=\epsilon^{-3/2}r\,
\psi(r/\epsilon)\chi(z/\epsilon).
\]
Then the physical kinetic energy of this pure-swirl field is
\(O(\epsilon^2)\), while
\[
\|\partial_ru^\theta_\epsilon\|_2^2+
\|u^\theta_\epsilon/r\|_2^2+
\|\partial_zu^\theta_\epsilon\|_2^2=O(1).
\]
But, with (F_\epsilon=u^\theta_\epsilon/r),
\[
\|\partial_z(F_\epsilon^2)\|_{L^1(d\mu_{-2})}
=\int |\partial_z(F_\epsilon^2)|r\,dr\,dz
\asymp \epsilon^{-1}.
\]
Thus the physical measure removes the compression term but loses an
energy-class bound on the swirl source. Conversely, the five-dimensional
measure controls the source but retains the compression term that Q4 must
absorb. This is a structural weight tradeoff, not a coordinate artifact.

## 6. Consequence for the Q4 programme

NS-10-S1 (PR #828) gives the conditional absorption coefficient
\[
12\nu-24C_HS_5^2(1+\varepsilon)Q(t).
\]
The new estimates provide:
- an energy-controlled \(L^1_{t,x}\) swirl source;
- a conditional Kato \(L^1\) inequality involving \(Q^2\);
- an energy-controlled \(L^2_t\dot W^{-1,5/4}\) source norm and a
  corresponding \(L^2_tL^{5/3}\) *linear heat response*;
- an explicit obstruction to closing the full \(L^2\) quotient identity
  using only the natural \(H^1_5\) norms.

They do **not** provide pointwise-in-time smallness of \(Q(t)\), do not
control the full drift-coupled quotient in the maximal-regularity space,
and do not bound the Q4 moving-core boundary debt. In particular,
\(Q\in L^2_t\) and a merely \(L^1_t\) bound for the Q4 dissipation do not
control their product: time spikes can make that product arbitrarily large.

The next useful target is a trajectory estimate that either supplies
additional swirl regularity (for example an integrable \(L^4_5\) quantity),
or gives time equiintegrability of \(Q(t)D_\eta(t)\) directly. A separate
argument must still control \(\operatorname{div}_5U\) and the moving-core
flux on the same solution.

## 7. Dependencies and validation

- NS-10-S1 / PR #828: canonical lift, HLS bound for
  \(\operatorname{div}_5U\), and conditional Q4 absorption. Its PR is open
  at the time of this branch; its exact head must be reviewed before merge.
- NS-10-S4 / PR #855: no-swirl high-frequency time-integrated estimate.
  This note addresses the swirl-source gap explicitly identified there.
- No claim is made that the source estimate proves the required
  trajectory-level \(Q(t)\) bound.

Checker:
\`python3 -B research/check_ns10_s5_swirl_source_energy_bound.py\`

The checker verifies exponent identities, the energy-class interpolation
exponents, the \(H^1_5\)-preserving concentration scaling, and the
time-spike obstruction. It does not verify the PDE derivation or the
maximal-regularity theorem.
