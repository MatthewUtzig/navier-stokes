# Anisotropic Hölder phase-sphere interpolation with an explicit constant

**Task:** NS-27 (child of NS-08).
**Date:** 2026-12-06.
**Evidence:** R2, conditional analytic lemma with independently checked exponent algebra.
**Scope:** a quantitative interpolation result for a phase-time/spherical trace; not a profile construction or a blow-up theorem.

## 1. Statement

Let \(P>0\), \(0<\alpha,\beta\leq1\), and let
\(Z:[0,P]\times\mathbb S^2\to\mathbb R^m\) be continuous. Suppose
\[
|Z(s,\theta)-Z(s',\theta')|
 \leq H|s-s'|^\alpha+L\,d_{\mathbb S^2}(\theta,\theta')^\beta
\tag{1}
\]
for finite \(H,L\geq0\). Define
\[
A=\|Z\|_{L^\infty([0,P]\times\mathbb S^2)},\qquad
Q^2=\int_0^P\int_{\mathbb S^2}|Z|^2\,d\sigma\,ds.
\]
For \(A>0\), put \(m_0=\min(\alpha,\beta)\) and
\[
c_0=4^{-1/m_0}.
\]
Use the convention \((A/0)^{1/\gamma}=+\infty\). Then
\[
\boxed{
Q^2\geq \frac{\pi}{8}c_0^3 A^2
\min\!\left\{P,(A/H)^{1/\alpha}\right\}
\min\!\left\{1,(A/L)^{2/\beta}\right\}.
}
\tag{2}
\]
The estimate also holds trivially when \(A=0\).

If \(H,L>0\) and both scales are below their geometric caps,
\[
(A/H)^{1/\alpha}\leq P,\qquad (A/L)^{1/\beta}\leq1,
\tag{3}
\]
set
\[
D=2+\frac1\alpha+\frac2\beta.
\]
Then (2) gives the explicit interpolation inequality
\[
\boxed{
A\leq
\left(\frac8\pi c_0^{-3}\right)^{1/D}
H^{1/(\alpha D)}L^{2/(\beta D)}Q^{2/D}.
}
\tag{4}
\]
The full two-scale estimate (2), rather than (4), is the statement to use when either scale is saturated or either Hölder seminorm vanishes.

## 2. Proof with the explicit geometric constant

Compactness gives a maximum point \((s_0,\theta_0)\) with
\(|Z(s_0,\theta_0)|=A\). Define
\[
\rho_s=c_0\min\{P,(A/H)^{1/\alpha}\},\qquad
\rho_\theta=c_0\min\{1,(A/L)^{1/\beta}\}.
\]
Since \(c_0\leq1/4\), \(\rho_s\leq P/4\). At least one of the two time directions from \(s_0\) has available length at least \(P/2\); choose that one and take a one-sided interval \(I\) of length \(\rho_s\). No endpoint matching or periodicity is needed.

Also \(\rho_\theta\leq1/4\). For every \(s\in I\) and every
\(\theta\) in the geodesic cap \(C(\theta_0,\rho_\theta)\), (1) and the definitions imply
\[
H|s-s_0|^\alpha\leq c_0^\alpha A,\qquad
L\,d(\theta,\theta_0)^\beta\leq c_0^\beta A.
\]
These inequalities remain valid when \(H=0\) or \(L=0\), with the corresponding term equal to zero. Because \(\alpha,\beta\geq m_0\) and \(0<c_0<1\),
\[
c_0^\alpha+c_0^\beta\leq\frac14+\frac14=\frac12.
\]
Consequently \(|Z(s,\theta)|\geq A/2\) throughout \(I\times C\).

The exact spherical-cap area is \(2\pi(1-\cos\rho_\theta)\). For
\(0\leq\rho\leq1\), the elementary Taylor bound
\[
1-\cos\rho\geq \frac{\rho^2}{2}-\frac{\rho^4}{24}
\geq\frac{\rho^2}{4}
\]
gives \(|C|\geq(\pi/2)\rho_\theta^2\). Therefore
\[
\begin{aligned}
Q^2
&\geq \frac{A^2}{4}|I|\,|C|\\
&\geq \frac{\pi}{8}A^2\rho_s\rho_\theta^2,
\end{aligned}
\]
which is exactly (2). Under (3), substitute the unsaturated scales and rearrange to obtain (4). \(\square\)

## 3. DSS profile consequence

Suppose a profile \(W(s,y)\) has the zero-trace spherical estimate
\[
\int_0^P\int_{\mathbb S^2}|rW(s,r\theta)|^2\,d\sigma\,ds
\leq C_Q r^{-2}
\tag{5}
\]
for all sufficiently large \(r\). Let
\(Z_r(s,\theta)=rW(s,r\theta)\), and suppose the two Hölder seminorms in (1) are bounded uniformly in \(r\), with fixed positive \(H,L\).

Because the right side of (5) tends to zero, the full estimate (2) first forces
\(\|Z_r\|_\infty\to0\). Hence (3) eventually holds. Formula (4) then yields
\[
\|Z_r\|_\infty\leq C r^{-2/D},\qquad
|W(s,r\theta)|\leq C r^{-1-\delta},\qquad
\delta=\frac2D>0.
\tag{6}
\]
In three dimensions this gives the uniform tail estimate
\[
\sup_s\int_{|y|\geq R}|W(s,y)|^3\,dy
\leq \frac{4\pi C^3}{3\delta}R^{-3\delta}<\infty.
\tag{7}
\]
The estimate is invariant under a fixed orthogonal twist in the DSS recurrence. The proof is performed on one fundamental phase interval and does not require endpoint matching.

Examples:
- \(\alpha=\beta=1\): \(D=5\), \(\delta=2/5\).
- \(\alpha=1/5,\ \beta=1\): \(D=9\), \(\delta=2/9\).
- \(\alpha=1/3,\ \beta=1/2\): \(D=9\), \(\delta=2/9\).

Thus any strictly positive uniform Hölder exponents in both phase time and angle suffice for this particular \(L^3\)-tail step. The constants deteriorate as either exponent approaches zero.

## 4. Power-law sharpness

The exponent \(D\) is optimal from the two Hölder moduli and the \(L^2\) mass alone, up to constants. Take a fixed unit vector and a product bump
\[
Z(s,\theta)=A\,\phi((s-s_0)/\ell_s)\,
\psi(d(\theta,\theta_0)/\ell_\theta)\,e,
\]
where \(\phi,\psi\) are fixed compactly supported Hölder bumps with unit-scale seminorms. Choose
\(\ell_s\asymp(A/H)^{1/\alpha}\) and
\(\ell_\theta\asymp(A/L)^{1/\beta}\), with both scales unsaturated. Then the Hölder seminorms are \(O(H)\) and \(O(L)\), while
\[
Q^2\asymp A^2\ell_s\ell_\theta^2
\asymp H^{-1/\alpha}L^{-2/\beta}A^D.
\]
Therefore the power \(2/D\) of \(Q\) in (4) cannot be improved using only these hypotheses.

## 5. Dependencies and limitations

- Parent task: NS-08, the conditional DSS zero-trace ESS exclusion / nonzero-trace route. This lemma strengthens the Lipschitz phase-sphere interpolation step by allowing separate positive Hölder exponents.
- Required inputs remain separate: the all-radii zero-trace estimate (5), uniform phase-time Hölder control, and uniform angular Hölder control for \(Z_r\).
- This note does not derive those moduli from the Navier–Stokes profile equation.
- The resulting uniform \(L^3\) profile tail only supports the conditional ESS contradiction after the suitable-weak-solution reconstruction and pressure/energy hypotheses of the parent route are established.
- It does not produce a nonzero exact DSS profile, validate the Appendix B numerical certificate, construct smooth finite-energy initial data, or prove finite-time blow-up.

## 6. Reproducible algebra check

Run:
python3 -B research/check_anisotropic_holder_trace_interpolation.py

The checker uses exact rational exponents to verify the interpolation-power identity, the Hölder-constant exponents, the profile-tail exponent, and positivity of the tail-integrability gain for representative anisotropic cases. The geometric cap estimate and the proof above are analytic; the script is not a numerical certificate for a Navier–Stokes profile.
