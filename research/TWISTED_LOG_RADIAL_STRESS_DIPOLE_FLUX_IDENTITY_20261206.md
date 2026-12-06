# Twisted log-radial stress: flux identity removes the degree-one pressure resonance

**Date:** 2026-12-06
**Status:** Analytic compatibility lemma for bounded log-radial tensor coefficients, including rotating/quasiperiodic twists. Conditional on a derivative-level leading-stress expansion; not a blow-up theorem.

## 1. Main result

Let
\[
T_{ij}(r,\theta)=r^{-2}A_{ij}(\rho,\theta),\qquad \rho=\log r,
\]
where A and its first two derivatives in \(\rho,\theta\) are bounded and continuous. Define
\[
G_i=\partial_jT_{ij}=r^{-3}g_i(\rho,\theta),\qquad
f=\partial_iG_i=r^{-4}F(\rho,\theta).
\]
For the degree-one pressure source coefficients
\[
C_k(\rho)=\int_{S^2}\theta_kF(\rho,\theta)\,d\theta,
\]
there is a bounded function D_k such that
\[
\boxed{C_k(\rho)=D_k'(\rho).}
\tag{1}
\]
Consequently the resonant degree-one pressure equation
\[
-p_k''+3p_k'=C_k
\tag{2}
\]
has the bounded particular solution
\[
\boxed{
p_k(\rho)=\int_0^\infty e^{-3t}D_k(\rho+t)\,dt,
\qquad
\|p_k\|_{L^\infty_\rho}\le\frac13\|D_k\|_{L^\infty_\rho}.
}
\tag{3}
\]
Thus no \(r^{-2}\log r\) degree-one pressure term is forced, even when A is not periodic in log radius. In particular, bounded rotational or quasiperiodic twists are covered if their log-radial derivatives remain bounded.

## 2. Annular flux identity

Define the radial stress flux
\[
\Phi_i(\rho)=\int_{S^2}A_{ij}(\rho,\theta)\theta_j\,d\theta
\]
and the degree-one boundary coefficient
\[
B_k(\rho)=\int_{S^2}\theta_k\,g_i(\rho,\theta)\theta_i\,d\theta.
\]
Both are bounded under the stated hypotheses. Put \(D_k=B_k-\Phi_k\).

For any \(a<b\), the divergence theorem on the annulus \(e^a<|y|<e^b\) gives
\[
\int_{e^a<|y|<e^b}G_i\,dy=\Phi_i(b)-\Phi_i(a).
\]
Polar coordinates give the same left side as
\(\int_a^b\int_{S^2}g_i(\rho,\theta)\,d\theta d\rho\). Hence
\[
\int_{S^2}g_i(\rho,\theta)\,d\theta=\Phi_i'(\rho)
\]
in distributions.

A second integration by parts yields
\[
\int_{e^a<|y|<e^b}y_k f\,dy
=\int_{\partial\mathcal A}y_kG\cdot n\,dS
-\int_{\mathcal A}G_k\,dy.
\]
The boundary term on the sphere of log-radius \(\rho\) is B_k(\rho), and the bulk term is \(\Phi_k(b)-\Phi_k(a)\). Direct polar integration of the left side is \(\int_a^b C_k(\rho)d\rho\). Therefore
\[
\int_a^b C_k(\rho)d\rho
=[B_k-\Phi_k]_a^b,
\]
which proves (1).

This identity is the twisted analogue of homogeneous-stress dipole cancellation. For constant A, D is constant and C vanishes identically. For varying A, C need not vanish pointwise, but it is always the derivative of a bounded flux quantity.

## 3. Removal of the pressure resonance

Write the degree-one part of the pressure as
\[
q_1(r,\theta)=r^{-2}p_k(\rho)\theta_k.
\]
Since \(\Delta_{S^2}\theta_k=-2\theta_k\),
\[
-\Delta q_1
=r^{-4}(-p_k''+3p_k')\theta_k.
\]
The degree-one part of \(-\Delta q=f\) is exactly (2), with \(C_k=D_k'\).

For p defined by (3), differentiation under the integral (or distributional integration by parts) gives
\[
p_k'=3p_k-D_k,
\qquad
p_k''-3p_k'=-D_k'.
\]
Thus (2) holds. Boundedness follows immediately from
\[
|p_k(\rho)|\le\|D_k\|_\infty\int_0^\infty e^{-3t}dt
=\tfrac13\|D_k\|_\infty.
\]
The homogeneous solutions of (2) are a constant and \(e^{3\rho}\). They correspond to the free harmonic pressures \(r^{-2}\theta_k\) and \(r\theta_k\), respectively; neither is a forced logarithmic dipole. A term proportional to \(\rho\) would require a nonzero constant component of C, but the derivative identity and bounded D rule that out.

## 4. Rotating and quasiperiodic twists

For example, take
\[
A(\rho,\theta)
=R_z(\omega\rho)A_0(R_z(-\omega\rho)\theta)R_z(\omega\rho)^T,
\]
with fixed real \(\omega\) and smooth bounded A0. Then A and its first two log-radial/angular derivatives are bounded. The coefficient need not be periodic with a separately prescribed DSS period P; if \(\omega P/(2\pi)\) is irrational, it is quasiperiodic relative to that period. Nevertheless D remains bounded, so (1)--(3) remove the degree-one pressure resonance without choosing a co-rotating Fourier lattice or dividing by a small Floquet frequency.

More generally, any bounded C2 log-radial coefficient A is covered, not just a single rotation. The estimate is independent of the twist frequency once \(\|D\|_\infty\) is specified; the bound on D itself may of course depend on derivative size and hence on \(|\omega|\).

## 5. Relation to homogeneous and periodic cases

- If A is independent of rho, then D is constant and C=0: this recovers homogeneous-stress dipole cancellation.
- If A is periodic in rho, C has zero mean over a period. Formula (3) gives a bounded periodic pressure coefficient, recovering the untwisted log-periodic result.
- If A is rotating with an incommensurate DSS phase, it may be quasiperiodic rather than periodic on the DSS cylinder. Formula (3) still applies.

This closes the degree-one compatibility issue for bounded log-radial twists at the level of the exact leading stress. It does not close the full pressure-tail problem.

## 6. What remains for a Navier--Stokes profile

To apply this lemma to a candidate DSS profile, one must still prove a derivative-level asymptotic
\[
W\otimes W=r^{-2}A(\log r,\theta)+o(r^{-2})
\]
strong enough that the double-divergence remainder has a pressure contribution controlled below the critical \(r^{-4}\) scale. A pointwise estimate \(W=O(r^{-1})\) alone is insufficient: it does not justify the two derivatives or control the remainder pressure. One must also check that the leading tensor coefficient and its required derivatives are bounded.

The result removes one apparent resonance obstruction for rotating spirals. It does not prove that such a tail exists, that its remainder is small, that the full pressure is bounded, that a weak-DSS profile exists, or that a finite-energy smooth-data solution blows up.

## 7. Exact multiplier regression

For a log-frequency mode \(D(\rho)=e^{i\lambda\rho}\), the bounded solution has multiplier
\[
\widehat p(\lambda)=\frac{1}{3-i\lambda}\widehat D(\lambda).
\]
The identity \((-\lambda^2-3i\lambda)/(3-i\lambda)=-i\lambda\) verifies the pressure equation with source \(D'\). The multiplier magnitude is
\((9+\lambda^2)^{-1/2}\le1/3\), including the zero-frequency limit. The accompanying exact-rational checker verifies this identity for rational frequencies; the annular flux argument above is the analytic proof.
