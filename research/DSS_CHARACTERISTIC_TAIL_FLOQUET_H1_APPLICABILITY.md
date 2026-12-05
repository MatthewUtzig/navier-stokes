# DSS characteristic tail: automatic Floquet-\(H^1\) applicability

**Date:** 2026-12-05
**Status:** conditional regularity bridge to an existing exact spectral theorem; not a profile construction or blow-up proof.

## 1. Result

Assume a smooth unforced backward-DSS profile \(W\) has period \(P\) up to a proper rotation \(Q\in SO(3)\), and satisfies
\[
|W(s,y)|\le C_0|y|^{-1},\qquad
|\nabla W(s,y)|\le C_1|y|^{-2},\qquad
|\nabla^2W(s,y)|\le C_2|y|^{-3}
\]
uniformly for large \(|y|\). Assume the pressure-gradient tail needed for the characteristic limit in ESS_DSS_UNIFORM_PHASE_LOG_L3_ENDPOINT.md.

Let
\[
F(s,\rho,\theta)=e^\rho W(s,e^\rho\theta),\qquad
G(\xi,\theta)=\lim_{\sigma\to\infty}
F(\sigma,\xi+\sigma/2,\theta).
\]
The characteristic expansion already established in that note gives
\[
|F(s,\rho,\theta)-G(\rho-s/2,\theta)|
\le C_Re^{-2\rho}.
\tag{1}
\]

Then the profile bounds imply
\[
G\in W^{1,\infty}_{\rm loc}(\mathbb R_\xi\times\mathbb S^2),
\]
with finite \(H^1\) norm on one Floquet period \(\Lambda=P/2\). The limit also inherits the twisted Floquet condition and the divergence-free constraint required by
DSS_FLOQUET_HODGE_GAP_FOR_LOG_PERIODIC_TAILS.md.

Consequently the existing Floquet–Hodge theorem applies directly to the actual characteristic tail of the smooth DSS profile. If \(L_{\rm tr}>0\) is the spherical energy-trace limit, then
\[
\boxed{
\int_0^{P/2}\int_{\mathbb S^2}
|\mathcal C_1G|^2\,d\theta\,d\xi
\ge \frac{2L_{\rm tr}}{3}
+\|\partial_\xi G\|_{L^2((0,P/2)\times\mathbb S^2)}^2.
}
\tag{2}
\]
It also gives the quantitative distance-to-Stokeslet estimate
\[
\mathcal D(G)\ge c_Q\|G-\Pi_QG\|_2^2,
\qquad
c_Q=\min\{2/3,\kappa_Q^2\}>0.
\tag{3}
\]

This closes the regularity and divergence-free applicability gap stated in Section 7 of the Floquet–Hodge note. It does not supply an upper bound on \(\mathcal D(G)\), so it does not yet force the tail to be a Stokeslet or rule out the candidate profile.

## 2. Uniform cylinder derivative bounds

For \(r=e^\rho\), direct differentiation gives
\[
\partial_\rho F
=F+r^2(\partial_rW),
\qquad
\nabla_{\mathbb S^2}F
=r^2P_\theta\nabla W,
\]
where \(P_\theta=I-\theta\otimes\theta\) is tangential projection. Therefore
\[
|F|\le C_0,\qquad
|\partial_\rho F|\le C_0+C_1,\qquad
|\nabla_{\mathbb S^2}F|\le C_1.
\tag{4}
\]

For a fixed large \(\sigma\), define
\[
G_\sigma(\xi,\theta)=F(\sigma,\xi+\sigma/2,\theta).
\]
The bounds (4) are uniform in \(\sigma\) on every compact cylinder in \((\xi,\theta)\). By (1), \(G_\sigma\to G\) uniformly on compact cylinders. Weak-* compactness in \(W^{1,\infty}\), together with uniqueness of the uniform limit, implies
\[
G\in W^{1,\infty}_{\rm loc},\qquad
|G|\le C_0,\quad
|\partial_\xi G|\le C_0+C_1,\quad
|\nabla_{\mathbb S^2}G|\le C_1
\]
almost everywhere.

In particular, with \(\Lambda=P/2\),
\[
\begin{aligned}
\|G\|_{L^2((0,\Lambda)\times\mathbb S^2)}^2
&\le 4\pi\Lambda C_0^2,\\
\|\partial_\xi G\|_2^2
&\le 4\pi\Lambda(C_0+C_1)^2,\\
\|\nabla_{\mathbb S^2}G\|_2^2
&\le 4\pi\Lambda C_1^2.
\end{aligned}
\tag{5}
\]
Thus the finite-cylinder \(H^1\) hypothesis of the Floquet–Hodge theorem is automatic from the smooth profile's first-derivative decay.

## 3. Twisted Floquet relation

The DSS relation is
\[
W(s+P,y)=QW(s,Q^{-1}y).
\]
Passing to the characteristic limit gives
\[
G(\xi,\theta)=QG(\xi+P/2,Q^{-1}\theta),
\]
or equivalently
\[
\boxed{
G(\xi+\Lambda,\theta)=Q^{-1}G(\xi,Q\theta),
\qquad \Lambda=P/2.
}
\tag{6}
\]
This is exactly the Floquet twist in the existing spectral theorem, with angular action
\[
(\mathcal U_QG)(\theta)=Q^{-1}G(Q\theta).
\]
The proper-rotation condition \(Q\in SO(3)\) is the representation convention used by that theorem. If a profile uses an orientation-reversing spatial isometry, a separate representation check is required.

## 4. Divergence-free tangent field

Define the spatially rescaled fields
\[
V_\sigma(y)=e^{\sigma/2}W(\sigma,e^{\sigma/2}y).
\]
Each \(V_\sigma\) is divergence-free, since spatial Navier–Stokes dilation preserves incompressibility. For \(y=r\theta\),
\[
V_\sigma(y)=r^{-1}G_\sigma(\log r,\theta).
\]
Uniform convergence of \(G_\sigma\) on compact \(\xi\)-intervals implies
\[
V_\sigma\longrightarrow
V(y):=r^{-1}G(\log r,\theta)
\]
locally uniformly on every annulus \(0<r_-\le |y|\le r_+<\infty\). Distributional divergence passes to the limit, so
\[
\nabla\cdot V=0.
\]

Writing \(G=a\theta+B\), with \(B\) tangent to \(\mathbb S^2\), the spherical-coordinate divergence formula becomes
\[
\nabla\cdot V
=r^{-2}\big(\partial_\xi a+a+\operatorname{div}_{\mathbb S^2}B\big).
\]
Hence the log-cylinder incompressibility constraint required by the Floquet–Hodge mode decomposition holds almost everywhere.

## 5. Normalize the Floquet mass using the energy trace

Let
\[
g_2(\xi)=\int_{\mathbb S^2}|G(\xi,\theta)|^2\,d\theta,
\qquad
L_{\rm tr}=\lim_{R\to\infty}
\int_0^P\int_{\partial B_R}|W|^2\,dS\,ds>0.
\]
Using (1),
\[
\begin{aligned}
S(e^\rho)
&=\int_0^P\int_{\mathbb S^2}
|F(s,\rho,\theta)|^2\,d\theta\,ds\\
&=2\int_{\rho-P/2}^{\rho}g_2(\xi)\,d\xi+O(e^{-2\rho}).
\end{aligned}
\]
The twisted relation makes \(g_2\) periodic with period \(P/2\). Therefore
\[
L_{\rm tr}=2\int_0^{P/2}g_2(\xi)\,d\xi,
\]
and the Floquet mass in the spectral theorem is exactly
\[
\boxed{
L_F:=\|G\|_{L^2((0,P/2)\times\mathbb S^2)}^2
=\frac{L_{\rm tr}}2.
}
\tag{7}
\]
This fixes the factor-of-two normalization between the full similarity period \(P\) in the energy trace and the Floquet period \(P/2\) of the angular mass.

## 6. Apply the Floquet–Hodge gap

Let
\[
M_F=\int_0^{P/2}\int_{\mathbb S^2}
|\mathcal C_1G|^2\,d\theta\,d\xi,
\qquad
\mathcal D(G)=M_F-\frac43L_F.
\]
The existing exact Floquet–Hodge theorem gives
\[
\mathcal D(G)\ge
\|\partial_\xi G\|_2^2
\]
and
\[
\mathcal D(G)\ge
c_Q\|G-\Pi_QG\|_2^2,
\qquad
c_Q=\min\{2/3,\kappa_Q^2\}.
\]
For \(\Lambda=P/2\),
\[
\kappa_Q=
\begin{cases}
4\pi/P,&Q=I,\\
2\vartheta_Q/P,&Q\ne I,
\end{cases}
\]
where \(\vartheta_Q\in(0,\pi]\) is the principal rotation angle.

Using (7) yields (2):
\[
M_F\ge\frac{2L_{\rm tr}}3+\|\partial_\xi G\|_2^2.
\]
Thus the leading DSS tail has a strictly positive curl coefficient. Any logarithmic oscillation and any component orthogonal to the rotation-invariant degree-one Stokeslet family incur a quantitatively positive Hodge defect.

## 7. What this does and does not establish

Established conditionally from the profile bounds:

1. The characteristic tangent is in \(W^{1,\infty}_{\rm loc}\), hence in the finite-period \(H^1\) class.
2. The tangent has the exact twisted Floquet symmetry.
3. The tangent is divergence-free in the log-cylinder sense.
4. Its Floquet mass is \(L_{\rm tr}/2\).
5. The exact spectral gap applies and gives (2)–(3).

Not established:

- An upper bound for \(\mathcal D(G)\) from the full Navier–Stokes profile equation.
- Exclusion of the rotation-invariant Stokeslet nullspace.
- A global pressure-matching identity that controls the resonant log-periodic pressure component.
- Nonexistence or existence of the candidate DSS profile.
- The missing numerical certificate or an unconditional blow-up theorem.

The next mathematical target is to extract the order-\(R^{-1}\) coefficient in the finite-radius profile energy identity, including the pressure and nonlinear boundary fluxes, and determine whether it yields an upper bound or a coercive identity for \(\mathcal D(G)\). The resonant pressure contribution cannot be discarded without a global pressure normalization and matching argument.

## References

- ESS_DSS_UNIFORM_PHASE_LOG_L3_ENDPOINT.md — characteristic limit and energy-trace normalization.
- DSS_FLOQUET_HODGE_GAP_FOR_LOG_PERIODIC_TAILS.md — exact Floquet spectral inequality.
- CRITICAL_TAIL_ENERGY_FLUX_IDENTITY.md and QUANTITATIVE_SPHERICAL_TRACE_TAIL_LAW.md — positive finite-part trace limit.

**Classification:** conditional applicability theorem connecting a smooth Navier–Stokes DSS profile to an exact Floquet–Hodge spectral constraint. Not a blow-up proof.
## 8. Certificate-facing interpretation

The profile certificate need not directly certify the infinite-cylinder tangent \(G\) as a separate unknown. It is enough to certify the strong-profile envelope and the characteristic residual bound used in (1); the \(W^{1,\infty}\) bounds then follow from (4), and the limiting Floquet field inherits them by compactness.

For any eventual computer-assisted profile certificate, the useful reported quantities are:
- \(P\), the full DSS period;
- \(L_{\rm tr}\), the positive spherical energy-trace limit;
- upper bounds \(C_0,C_1\) for the velocity and first derivative tails;
- the proper rotation \(Q\) and its principal angle;
- a certified upper bound on the characteristic remainder constant \(C_R\).

These determine the Floquet mass \(L_F=L_{\rm tr}/2\), an explicit \(H^1\) envelope for \(G\), and the spectral gap constant \(c_Q\). A future proof of an upper bound on \(\mathcal D(G)\) could then be compared directly with the lower bounds (2)–(3).
