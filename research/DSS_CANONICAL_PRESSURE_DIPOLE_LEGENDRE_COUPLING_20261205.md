# Canonical pressure dipole as an adjacent-mode quadratic form

**Date:** 2026-12-05
**Status:** exact angular/multipole identity under a differentiated far-field hypothesis; exact-rational regression.
**Scope:** axisymmetric poloidal homogeneous degree -1 tails and their canonical whole-space pressure. This is not a profile-existence or blow-up theorem.

## 1. Result

At each similarity time, let a smooth whole-space divergence-free profile have the differentiated tail
\[
W(r,\theta)=r^{-1}A(\theta)+R(r,\theta),\qquad
|\nabla^jR|\le C r^{-2-j},\quad j=0,1,2,
\]
with the bounds uniform in similarity time. The pressure-moment identity below is pointwise in similarity time; the stationary-coefficient hypothesis is imposed only when substituting into the companion resonance recurrence. Use the canonical pressure
\[
q=\mathcal R_i\mathcal R_j(W_iW_j),\qquad -\Delta q=\partial_i\partial_j(W_iW_j).
\]
The global pressure-dipole identity established in
RESONANT_R3_PRESSURE_DIPOLE_MOMENT.md gives
\[
\beta=\frac{M_z}{4\pi}
=-\frac1{4\pi}\int_{S^2}
\left(\theta_3|A|^2+2A_r(A_T)_3\right)\,d\omega,
\]
where the degree-one pressure trace is \(q_1=r^{-2}\beta P_1(\cos\theta)+o(r^{-2})\).

For an axisymmetric poloidal expansion
\[
A_r(c)=\sum_{\ell=1}^{L}a_\ell P_\ell(c),\qquad
A_T=-\sin\theta\sum_{\ell=1}^{L}
\frac{a_\ell P_\ell'(c)}{\ell(\ell+1)}e_\theta,
\quad c=\cos\theta,
\]
the canonical dipole is the exact adjacent-mode quadratic form
\[
\boxed{
\beta=-\sum_{\ell=1}^{L-1}
\frac{2(\ell^2+2\ell+2)}
{(\ell+1)(2\ell+1)(2\ell+3)}
\,a_\ell a_{\ell+1}.
}
\tag{1}
\]
Thus only neighboring poloidal degrees contribute to the global pressure dipole. In particular,
\[
\boxed{\beta=-\frac13a_1a_2}
\tag{2}
\]
for the \(P_1+P_2\) tail.

Substitution into the previously audited two-mode \(P_3\) resonance coefficient removes the free pressure parameter:
\[
g_3=-\frac{279a_1^3+307a_1a_2^2-1296\nu a_1a_2
+180\beta a_2}{30}
\]
becomes
\[
\boxed{
g_3^{\rm can}
=-\frac{a_1}{30}
\left(279a_1^2+247a_2^2-1296\nu a_2\right).
}
\tag{3}
\]
The resonant pressure term is \(q_{1,\mathrm{res}}=(g_3^{\rm can}/7)r^{-4}\log r\,P_3\).

The global pressure normalization therefore changes the mixed-mode cancellation polynomial: the coefficient \(307\) becomes \(247\). It does not remove every cancellation branch.

## 2. Why the global dipole is fixed

Put \(a=r^{-1}(A_r e_r+\sin\theta\,B e_\theta)\). Its convection has radial component
\[
(a\cdot\nabla)a\cdot e_r=r^{-3}N_r,\qquad
N_r=-A_r^2-(1-c^2)(BA_r'+B^2).
\]
Writing \(S=\nabla\cdot((a\cdot\nabla)a)\), the degree-one pressure moment is obtained by the regular-at-zero, decaying-at-infinity \(l=1\) Green formula. Since the leading \(r^{-4}\) source has zero \(P_1\) projection, its first moment converges under the differentiated remainder above. The global matching identity gives
\[
M_z=\int_{S^2}
\left[cN_r-A_r(A_rc-(1-c^2)B)\right]\,d\omega,
\]
and hence
\[
\beta=\frac12\int_{-1}^{1}
\left[cN_r-A_r(A_rc-(1-c^2)B)\right]\,dc.
\tag{4}
\]
This is not a local pressure gauge choice. It is the degree-one coefficient selected by the canonical whole-space Riesz/Newtonian pressure. An additive spatial constant does not affect it.

## 3. Adjacent-mode selection

The first-moment map \(A\mapsto M\) is quadratic and rotation-equivariant, with vector-valued output of angular degree one. A bilinear contribution from poloidal degrees \(\ell,m\) can therefore contribute only if the tensor product contains degree one:
\[
|\ell-m|\le1\le\ell+m.
\]
The scalar pressure source from the pair has inversion parity \((-1)^{\ell+m}\); a degree-one scalar component is odd, so \(\ell+m\) must be odd. For \(\ell,m\ge1\), these two conditions force
\[
|\ell-m|=1.
\]
Thus same-degree and nonadjacent pairs vanish in the dipole moment. This is a selection rule for the global pressure dipole, not a claim that all other pressure harmonics vanish.

## 4. Exact coefficient for a neighboring pair

It is enough to take
\[
A_r=a_\ell P_\ell+a_{\ell+1}P_{\ell+1},\qquad
B=-\frac{a_\ell P_\ell'}{\ell(\ell+1)}
-\frac{a_{\ell+1}P_{\ell+1}'}{(\ell+1)(\ell+2)}.
\]
The coefficient of \(a_\ell a_{\ell+1}\) in the integrand of (4) is
\[
\begin{aligned}
J_{\ell,\ell+1}={}&-4cP_\ell P_{\ell+1}
+\frac{2c(1-c^2)}{(\ell+1)^2}P_\ell'P_{\ell+1}'\\
&-(1-c^2)\left(
\frac{P_\ell P_{\ell+1}'}{(\ell+1)(\ell+2)}
+\frac{P_{\ell+1}P_\ell'}{\ell(\ell+1)}
\right).
\end{aligned}
\tag{5}
\]
The last line integrates to zero. Indeed, with
\[
I_1=\int_{-1}^1cP_\ell P_{\ell+1}\,dc
=\frac{2(\ell+1)}{(2\ell+1)(2\ell+3)},
\]
the Legendre identities imply
\[
\int_{-1}^1(1-c^2)P_\ell P_{\ell+1}'\,dc=(\ell+2)I_1,
\]
\[
\int_{-1}^1(1-c^2)P_{\ell+1}P_\ell'\,dc=-\ell I_1.
\]
The remaining derivative integral is
\[
I_2=\int_{-1}^1c(1-c^2)P_\ell'P_{\ell+1}'\,dc
=\frac{2\ell(\ell+1)(\ell+2)}
{(2\ell+1)(2\ell+3)}.
\]
Consequently the coefficient in \(\beta=\tfrac12\int J\,dc\) is
\[
\frac12\left(-4I_1+\frac{2I_2}{(\ell+1)^2}\right)
=-\frac{2(\ell^2+2\ell+2)}
{(\ell+1)(2\ell+1)(2\ell+3)}.
\]
Combining this with the selection rule proves (1).

## 5. Consequences for the first \(P_3\) resonance

For the stationary tail \(A_r=a_1P_1+a_2P_2\), equation (1) gives \(\beta=-a_1a_2/3\). Substituting this into the stationary exact two-mode coefficient from
DSS_PRESSURE_L3_RESONANCE_TWO_MODE_AUDIT_20261205.md gives (3). The no-log condition for \(a_1\ne0\) is
\[
279a_1^2+247a_2^2-1296\nu a_2=0.
\tag{6}
\]
For \(a_1=\nu>0\), \(a_2=\kappa\nu\), it becomes
\[
247\kappa^2-1296\kappa+279=0,
\]
with two positive roots
\[
\boxed{\kappa_\pm=\frac{648\pm3\sqrt{38999}}{247}}
\]
(approximately \(0.2249192949\) and \(5.0220442678\)). Therefore canonical pressure matching removes the arbitrary \(\beta\), but does not yield a universal nonzero \(P_3\) resonance for all mixed tails.

The pure-mode checks remain:
- \(a_2=0\): \(g_3=-93a_1^3/10\), the pure-\(P_1\) result.
- \(a_1=0\): \(\beta=0\) and \(g_3=0\) at this order for a pure-\(P_2\) tail.

## 6. Immediate \(P_1+P_2+P_4\) consequence

For a stationary tail with modes \(P_1,P_2,P_4\) and \(a_3=0\), the adjacent-mode formula still gives \(\beta=-a_1a_2/3\); the \(P_4\) coefficient does not enter the dipole itself. The previously derived stationary \(P_3\) pressure-dipole interaction
\[
-6\beta a_2-20\beta a_4
\]
therefore becomes
\[
2a_1a_2^2+\frac{20}{3}a_1a_2a_4.
\]
This substitutes the globally selected dipole into the \(P_2/P_4\) coupling calculation. It does not replace the remaining viscous and cubic terms in the full three-mode resonance coefficient.

## 7. Hypotheses and limitations

The global moment formula requires the canonical whole-space pressure and a differentiated far-field remainder strong enough to make the degree-one moment converge. The mere bound \(W=O(r^{-1})\) does not establish these hypotheses. In particular, this note does not show that the Alpöge–Buckmaster profile has a stationary finite Legendre expansion, that its differentiated tail exists, or that its coefficients lie on or off the cancellation locus.

The exact angular identities are valid for the stated finite-mode ansatz. They do not establish profile existence, validate the numerical certificate, prove the profile-to-smooth-data step, or prove finite-time blow-up. The resonance calculation is a necessary asymptotic compatibility test only.

## 8. Reproducibility and related work

Run the companion standard-library checker:
python3 -B research/check_dss_canonical_pressure_dipole_modes.py

It checks the boundary-moment integral against the adjacent-mode formula for every pair of degrees through ten, deterministic multi-mode sums through degree twelve, the \(P_1+P_2\) specialization, the \(P_1+P_2+P_4\) dipole substitution, and the canonical substitution into the previously audited full two-mode \(P_3\) coefficient.

Related derivations:
- RESONANT_R3_PRESSURE_DIPOLE_MOMENT.md — global Riesz-pressure dipole from the far-field velocity.
- DSS_PRESSURE_L3_RESONANCE_TWO_MODE_AUDIT_20261205.md — full two-mode \(P_3\) coefficient.
- DSS_AXISYMMETRIC_POLOIDAL_PRESSURE_DIPOLE_L2_L4_20261205.md — \(P_2/P_4\) pressure-dipole coupling.
- DSS_PRESSURE_L3_SELECTION_RULES_20261205.md — angular-momentum and parity selection rules.
