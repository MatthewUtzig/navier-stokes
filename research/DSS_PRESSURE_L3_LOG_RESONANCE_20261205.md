# First higher pressure resonance for an axisymmetric critical DSS tail

**Date:** 2026-12-05
**Status:** conditional formal asymptotic calculation with exact-rational coefficient regression; not a profile-existence, stability, or blow-up theorem.
**Purpose:** identify the first nonlinear angular resonance beyond the leading \(r^{-1}\) tail and compute the forced logarithmic pressure and velocity coefficients.

## 1. Hypotheses and scope

Use the unforced backward-similarity profile equation
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W+\mathcal LW+\nabla q=0,
\qquad \nabla\cdot W=0,
\qquad
\mathcal L=\tfrac12(y\cdot\nabla+1),
\]
with \(\nu>0\).

This calculation is conditional on a differentiated, axisymmetric, no-swirl far-field expansion with a stationary leading velocity tail and stationary non-dipole part of the first correction,
\[
W=a+C+o(r^{-3}),\qquad
a=r^{-1}A(\theta),\qquad
C=r^{-3}(C_r(s,\theta)e_r+C_\theta(s,\theta)e_\theta),
\]
where the omitted terms are sufficiently differentiable for coefficient matching. There is no \(r^{-2}\) velocity term; the axisymmetric \(l=1\) gradient component of \(C\) may depend periodically on similarity time. The leading pressure coefficient may include the axisymmetric \(l=1\) harmonic \(q_{0,h}=\beta(s)r^{-2}c\); it is not assumed to vanish. Section 3 computes the resulting \(l=1\) gradient contribution to \(C\) and shows that its cross-interaction changes only the \(l=0,2\) pressure source, not the resonant \(l=3\) component. Thus the \(l=3\) coefficient below is independent of this pressure-dipole ambiguity for the stated axisymmetric tail.

The calculation describes one explicit axisymmetric leading tail and a differentiated coefficient expansion; it does not assert that the actual Alpöge–Buckmaster profile has this tail.

Write \(c=\cos\theta\), \(s_\theta=\sin\theta\), and take
\[
\boxed{
a(r,\theta)=\frac{\alpha}{r}
\left(c\,e_r-\frac12s_\theta\,e_\theta\right),
\qquad \alpha\ne0.
}
\tag{1}
\]
The leading divergence constraint holds:
\[
A_r+\operatorname{div}_{S^2}A_T
=\alpha c-\alpha c=0.
\]

## 2. Leading pressure and the \(r^{-3}\) velocity correction

For the canonical pressure coefficient
\[
q_0(r,\theta)=\frac{\alpha^2}{r^2}
\left(\frac12c^2-\frac14\right),
\tag{2}
\]
the leading pressure Poisson equation is
\[
-\Delta q_0
=\frac{\alpha^2}{r^4}\left(2c^2-\frac12\right)
=\nabla\cdot\big((a\cdot\nabla)a\big).
\tag{3}
\]
The leading homogeneous drift vanishes, \(\mathcal La=0\). Direct spherical-component differentiation gives
\[
(a\cdot\nabla)a
=\frac{\alpha^2}{r^3}
\left[
\left(\frac14-\frac54c^2\right)e_r
+\frac14cs_\theta e_\theta
\right],
\tag{4}
\]
and
\[
\Delta a
=-\frac{\alpha}{r^3}
\left(2c\,e_r+s_\theta e_\theta\right).
\tag{5}
\]
The stationary \(r^{-3}\) coefficient equation is therefore solved by
\[
C=-\nu\Delta a+(a\cdot\nabla)a+\nabla q_0.
\]
Its components are
\[
\boxed{
C_r=\frac34\alpha^2+2\nu\alpha c-\frac94\alpha^2c^2,
\qquad
C_\theta=s_\theta
\left(\nu\alpha-\frac34\alpha^2c\right).
}
\tag{6}
\]
Writing \(C_\theta=s_\theta G(c)\), its divergence condition is
\[
-C_r-\partial_c\big((1-c^2)G(c)\big)=0.
\tag{7}
\]
Equations (3), (6), and (7) are checked by exact rational polynomial arithmetic in the companion script.

## 3. The first cross-interaction pressure source

The next quadratic interaction is
\[
N_1=(a\cdot\nabla)C+(C\cdot\nabla)a
=\frac1{r^5}\left(B_r(c)e_r+s_\theta H(c)e_\theta\right),
\]
where
\[
B_r=-4\alpha c\,C_r
+\frac{\alpha}{2}(1-c^2)C_r',
\qquad
H=-3\alpha c\,G
+\frac{\alpha}{2}(1-c^2)G'.
\tag{8}
\]
For a degree-\(-5\) axisymmetric vector field of this form,
\[
\nabla\cdot N_1
=\frac1{r^6}
\left[-3B_r-\partial_c\big((1-c^2)H\big)\right].
\]
Substituting (6) into (8) gives
\[
\boxed{
\nabla\cdot N_1
=\frac1{r^6}
\left(
\frac{39}{4}\alpha^3c
+18\nu\alpha^2c^2
-\frac{93}{4}\alpha^3c^3
\right).
}
\tag{9}
\]
The pressure equation for a divergence-free field is
\[
-\Delta q=\nabla\cdot((W\cdot\nabla)W).
\]
Thus (9) is the \(r^{-6}\) source for the next pressure coefficient.

### Independence from the \(l=1\) pressure harmonic

The degree-\(-2\) scalar pressure operator has an \(l=1\) kernel. In the axisymmetric class, allow
\[
q_{0,h}=\beta(s)r^{-2}c.
\]
Its gradient has the \(r^{-3}\), divergence-free \(l=1\) form
\[
\nabla q_{0,h}=r^{-3}\left(-2\beta(s)c\,e_r-\beta(s)s_\theta e_\theta\right).
\]
The corresponding \(l=1\) gradient contribution to the first velocity correction can be written
\[
C_h=r^{-3}\left(-2\gamma(s)c\,e_r-\gamma(s)s_\theta e_\theta\right);
\]
for stationary \(\beta\), \(\gamma=\beta\), while for time-dependent coefficients the profile coefficient equation determines \(\gamma(s)\). The value of \(\gamma\) is immaterial for the resonant projection.

Substitution of \(C_h\) into (8) gives
\[
\delta B_r=\alpha\gamma(-1+9c^2),
\qquad
\delta H=3\alpha\gamma c,
\]
and hence
\[
\delta G_1
=-3\delta B_r-\partial_c\big((1-c^2)\delta H\big)
=-18\alpha\gamma c^2.
\]
This correction contains only \(l=0\) and \(l=2\) components. Therefore the \(l=3\) coefficient in (10) is unchanged by the axisymmetric \(l=1\) pressure harmonic. The resonance does not depend on setting the pressure dipole to zero.

Let
\[
P_3(c)=\frac12(5c^3-3c),\qquad
c^3=\frac25P_3(c)+\frac35c.
\]
The degree-three spherical-harmonic component of (9) is
\[
-\frac{93}{10}\alpha^3\,r^{-6}P_3(c).
\tag{10}
\]
It is nonzero for every \(\alpha\ne0\). The viscosity-dependent term in (9) is proportional to \(c^2\), hence has only \(l=0\) and \(l=2\) components. The resonant \(l=3\) coefficient is therefore independent of \(\nu\).

## 4. Resonance forces a logarithmic pressure term

For a spherical harmonic \(Y_l\),
\[
\Delta(r^kY_l)
=\big(k(k+1)-l(l+1)\big)r^{k-2}Y_l.
\]
At \(k=-4\) and \(l=3\),
\[
k(k+1)-l(l+1)=12-12=0.
\]
Consequently \(r^{-4}P_3\) is harmonic, and a pure-power pressure correction \(r^{-4}Q_1(\theta)\) cannot produce the nonzero \(r^{-6}P_3\) source in (10).

For the logarithmic ansatz,
\[
\Delta(r^{-4}\log r\,P_3)
=-7r^{-6}P_3.
\]
Therefore the required resonant pressure term is
\[
\boxed{
q_1^{\log}
=L_3r^{-4}\log r\,P_3(c),
\qquad
L_3=-\frac{93}{70}\alpha^3.
}
\tag{11}
\]
The coefficient follows from \(7L_3=-93\alpha^3/10\). A nonlogarithmic homogeneous \(r^{-4}P_3\) pressure addition cannot remove this logarithmic coefficient.

## 5. The corresponding logarithmic velocity coefficient

The logarithmic part of the pressure gradient is
\[
\nabla q_1^{\log}
=L_3r^{-5}\log r
\left(-4P_3e_r+\nabla_{S^2}P_3\right)
+\text{nonlogarithmic terms}.
\]
For a stationary vector coefficient \(E\),
\[
\mathcal L(r^{-5}\log r\,E)
=\frac12r^{-5}(1-4\log r)E.
\]
The \(r^{-5}\log r\) momentum coefficient is cancelled by
\[
\boxed{
w_1^{\log}=r^{-5}\log r\,E,
\qquad
E=\frac{L_3}{2}
\left(-4P_3e_r+\nabla_{S^2}P_3\right).
}
\tag{12}
\]
Equivalently,
\[
\boxed{
E=\alpha^3\left(
\frac{93}{35}P_3e_r
-\frac{93}{140}\nabla_{S^2}P_3
\right).
}
\tag{13}
\]
This logarithmic velocity coefficient is itself divergence-free. Indeed, for a degree-\(-5\) coefficient the condition is
\[
-3E_r+\operatorname{div}_{S^2}E_T=0,
\]
and (12) satisfies it because \(\Delta_{S^2}P_3=-12P_3\). It also satisfies the log-order momentum cancellation
\[
-2E+L_3(-4P_3e_r+\nabla_{S^2}P_3)=0.
\]
The nonlogarithmic \(r^{-5}\) coefficient is not determined here; it must be matched together with the remaining pressure terms at that order.

## 6. Consequences

1. For the specific nonzero axisymmetric radial leading mode (1), the first cross-interaction generates a nonzero \(l=3\) pressure source exactly at the radial exponent where the \(r^{-4}P_3\) Laplacian eigenvalue vanishes.
2. A pure-power expansion cannot close at this order. The logarithmic pressure term (11) and its divergence-free logarithmic velocity companion (12) are forced under the stated coefficient-matching assumptions.
3. The resonant coefficient is cubic in \(\alpha\) and independent of positive viscosity and of the axisymmetric \(l=1\) pressure-dipole coefficient. Both the \(\nu\)-dependent source term and the \(l=1\) dipole cross-interaction have zero \(l=3\) projection.
4. The correction \(r^{-5}\log r\) is much smaller than the leading \(r^{-1}\) tail and is compatible with a remainder bound \(O(r^{-1-\delta})\) for any fixed \(\delta<4\), for sufficiently large \(r\). It does not alter the leading critical \(O(r^{-1})\) envelope.
5. This is an asymptotic consistency result for one angular mode. It neither constructs a DSS profile nor proves or refutes the unforced blow-up claim. Other leading angular fields, non-axisymmetric pressure harmonics, or additional subleading modes require separate analysis.

## 7. Reproduction

From the repository root, run:

    python3 -B -W error research/check_pressure_l3_log_resonance.py

The standard-library checker uses exact fractions.Fraction polynomial arithmetic. It checks the leading pressure source, the first correction and its divergence, the cross-interaction pressure source, the \(l=3\) resonance, the logarithmic pressure coefficient, the divergence-free/log-order momentum cancellation for the velocity correction, and the vanishing \(l=3\) projection of an arbitrary axisymmetric \(l=1\) pressure-dipole contribution. It is an algebraic regression, not a machine proof of the PDE asymptotic expansion or the profile hypotheses.


## Candidate-specific applicability: D19 symmetry

This calculation remains valid for its stated unrestricted axisymmetric (l=1) ansatz. It is not candidate-specific for the Alpöge–Buckmaster profile: the candidate's exact profile is constrained by (D_{19}) half-turn symmetry and the half-period screw law. Those symmetries force the scalar (L=1) pressure dipole and (L=3) pressure harmonic to vanish, and they exclude the axisymmetric poloidal/toroidal (l=1) velocity tail used above. The first possible zero-log-frequency odd pressure resonance in the candidate symmetry class is instead (k=19,ell=39,|m|=38). See `DSS_D19_SPATIOTEMPORAL_PRESSURE_RESONANCE_GAP_20261205.md` for the exact selection rule and checker.
