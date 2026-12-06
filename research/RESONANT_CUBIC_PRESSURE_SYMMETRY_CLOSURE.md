# Symmetry closure of the resonant cubic far-field coefficient

**Date:** 2026-12-05

**Status:** conditional coefficient theorem under a differentiated far-field expansion; not a profile-existence or blow-up proof.

## 1. Question and hypotheses

The earlier notes derive the pressure resonance and the degree-\(-3\) velocity equation, but leave one point open: the pressure equation determines its degree-\(-2\) angular coefficient only modulo a degree-one spherical harmonic. That harmonic can depend on similarity time, so discrete periodicity alone does not make the cubic forcing time-independent.

Assume the stronger expansion
\[
W(s,r\theta)=r^{-1}A(\theta)+r^{-3}C(s,\theta)+o(r^{-3}),
\qquad
q(s,r\theta)=r^{-2}Q(s,\theta)+o(r^{-2}),
\]
with differentiated remainders sufficient to substitute into the profile equation and the pressure Poisson equation. Assume the preceding fractional-mode argument has established \(A_s=0\).

For the specific Alpöge--Buckmaster certificate profile, the manuscript states that the exact profile retains:
- invariance under \(G_z\), rotation by \(2\pi/19\) about the \(y_3\) axis;
- invariance under \(G_x\), rotation by \(\pi\) about the \(y_1\) axis;
- period \(S\) in \(s\) with identity isometry over the full period.

The manuscript also states that the approximate profile is not axisymmetric. The argument below uses only the two discrete spatial symmetries; it does not assume axisymmetry. See Alpöge--Buckmaster, *Finite-time blow-up for the Navier--Stokes equations*, §1.1, especially the discussion of the certificate symmetries on pp. 4--5.

## 2. Pressure equation and the degree-one kernel

For a divergence-free profile,
\[
-\Delta q=\partial_iW_j\,\partial_jW_i
          =\partial_i\partial_j(W_iW_j).
\]
For \(a(r\theta)=r^{-1}A(\theta)\) and \(q=r^{-2}Q(\theta)\), the leading pressure equation is
\[
-(\Delta_{S^2}+2)Q=G_A,
\qquad
G_A(\theta)=r^4\partial_i a_j\,\partial_j a_i.
\]
On degree-\(\ell\) spherical harmonics, the operator
\(-(\Delta_{S^2}+2)\) has eigenvalue \(\ell(\ell+1)-2\). Its kernel is exactly
\[
\mathcal H_1=\{b\cdot\theta:b\in\mathbb R^3\}.
\]

The prior annular-flux identity in
PRESSURE_RESONANCE_FAR_FIELD_COMPATIBILITY.md, §7, proves
\[
\Pi_{\mathcal H_1}G_A=0
\]
for every sufficiently smooth, exactly homogeneous, divergence-free degree-\(-1\) field \(a\). Thus the pure-power pressure equation is solvable and does not force an \(r^{-2}\log r\) pressure term. It does **not**, by itself, remove the homogeneous pressure dipole:
\[
Q(s,\theta)=Q_\perp(s,\theta)+b(s)\cdot\theta,
\qquad Q_\perp(s,\cdot)\perp\mathcal H_1.
\]

## 3. The exact profile symmetries eliminate the pressure dipole

A spatial symmetry of the velocity induces the corresponding scalar symmetry of the pressure coefficient. More precisely, if
\[
W(s,Gy)=G\,W(s,y)
\]
for an orthogonal map \(G\), invariance of the profile equation gives
\[
\nabla_y\big(q(s,Gy)-q(s,y)\big)=0.
\]
The difference is spatially constant (a pressure gauge); it has no degree-\(-2\) coefficient. Hence
\[
Q(s,G\theta)=Q(s,\theta).
\]

Write the degree-one component as \(Q_1(s,\theta)=b(s)\cdot\theta\). Its invariance under \(G\) implies \(G b(s)=b(s)\). For the two certificate symmetries,
\[
\operatorname{Fix}(G_z)=\operatorname{span}\{e_3\},
\qquad
\operatorname{Fix}(G_x)=\operatorname{span}\{e_1\}.
\]
Their intersection is \(\{0\}\). Therefore
\[
\boxed{b(s)=0\quad\text{for every }s.}
\]

This is the missing pressure-normalization step for this symmetry class. The degree-one source compatibility makes the elliptic equation solvable; the two spatial symmetries remove its entire homogeneous kernel. Consequently \(Q\) is the unique solution in \(\mathcal H_1^\perp\). Since \(A\) and hence \(G_A\) are independent of \(s\), this normalized \(Q\) is independent of \(s\) as well.

For comparison, a nonzero dipole \(Q_1=b\cdot\theta\) would contribute
\[
-\nabla(r^{-2}Q_1)
=r^{-3}\big(3(b\cdot\theta)\theta-b\big).
\]
The two symmetries eliminate precisely this otherwise admissible divergence-free degree-\(-3\) pressure-gradient field.

## 4. Correct componentwise coefficient equation

For a Cartesian-component vector field \(A(\theta)\),
\[
\Delta(r^{-1}A)=r^{-3}\Delta_{S^2}^{\rm comp}A.
\]
Here \(\Delta_{S^2}^{\rm comp}\) means that the scalar spherical Laplacian acts separately on the three Cartesian components. It is not an intrinsic tangent-vector Laplacian; curvature corrections must not be inserted.

Also,
\[
-\nabla(r^{-2}Q)
=r^{-3}(2Q\theta-\nabla_{S^2}Q).
\]
Set
\[
N_A(\theta)=r^3(a\cdot\nabla)a,\qquad a=r^{-1}A.
\]
The degree-\(-3\) coefficient equation is
\[
(\partial_s-1)C=F_A,
\]
where
\[
F_A=
2Q\theta-\nabla_{S^2}Q
+\Delta_{S^2}^{\rm comp}A-N_A.
\]
Equivalently,
\[
\partial_s C-C+(a\cdot\nabla)a\,r^3
=2Q\theta-\nabla_{S^2}Q+\Delta_{S^2}^{\rm comp}A.
\]

The symmetry argument in §3 shows that \(Q\), and therefore \(F_A\), is independent of \(s\) for this profile. The general solution is
\[
C(s,\theta)=-F_A(\theta)+e^sD(\theta).
\]
The full profile has period \(S>0\) with identity isometry, and the coefficient inherits this period. Thus
\[
e^S D=D,
\]
which forces \(D=0\). The unique periodic coefficient is
\[
\boxed{
C(\theta)=
N_A(\theta)+\nabla_{S^2}Q(\theta)
-2Q(\theta)\theta-\Delta_{S^2}^{\rm comp}A(\theta).
}
\]

A useful caution: for a general periodic forcing \(F(s)\), periodicity does **not** imply \(C=-F(s)\). The unique periodic solution of \(C_s-C=F(s)\) is
\[
C(s)=-\int_0^\infty e^{-t}F(s+t)\,dt.
\]
The constant formula above is justified here only after the spatial symmetries remove the time-dependent pressure dipole.

## 5. Divergence constraint on the correction

For a homogeneous vector field \(r^\alpha H(\theta)\), with radial and tangential parts \(H=H_r\theta+H_T\),
\[
\nabla\cdot(r^\alpha H)
=r^{\alpha-1}\big((\alpha+2)H_r+\operatorname{div}_{S^2}H_T\big).
\]
Thus the leading field and the cubic correction must satisfy
\[
A_r+\operatorname{div}_{S^2}A_T=0,
\qquad
-C_r+\operatorname{div}_{S^2}C_T=0.
\]

The second condition is automatic for the coefficient just obtained, provided \(Q\) solves the pressure Poisson equation. Indeed,
\[
F_A=-\nabla(r^{-2}Q)+\Delta a-(a\cdot\nabla)a
\]
at homogeneous degree \(-3\), and
\[
\nabla\cdot F_A
=-\Delta(r^{-2}Q)-\nabla\cdot((a\cdot\nabla)a)=0
\]
by \(-\Delta q=\nabla\cdot((a\cdot\nabla)a)\) and \(\nabla\cdot a=0\). Since \(C=-F_A\), the correction is divergence-free. This is a compatibility check, not an additional equation that can be imposed independently.

## 6. Logarithmic terms at this order

There are two distinct possible logarithms.

**Pressure.** For \(Y_1\in\mathcal H_1\),
\[
-\Delta(r^{-2}\log r\,Y_1)=3r^{-4}Y_1.
\]
The annular-flux identity gives zero degree-one projection of the pressure source, so the coefficient of this forced logarithmic pressure term is zero. The remaining pure-power harmonic dipole is then eliminated by the two spatial symmetries in §3.

**Velocity.** If a term \(r^{-3}\log r\,D(s,\theta)\) is inserted into the profile equation, the coefficient of \(r^{-3}\log r\) is
\[
(\partial_s-1)D=0.
\]
The full-period condition makes \(D\) periodic, while the ODE gives \(D(s+S)=e^S D(s)\). Hence \(D=0\). The same descending argument excludes a finite polynomial in \(\log r\) at this order.

Therefore, under the stated differentiated expansion, neither a pressure \(r^{-2}\log r\) resonance nor a velocity \(r^{-3}\log r\) correction is needed for the certificate's symmetry class.

## 7. What this closes, and what it does not

This calculation closes the **algebraic** resonant-order audit:

1. the pressure source is orthogonal to the degree-one kernel;
2. the exact discrete symmetries remove the homogeneous pressure dipole;
3. the pressure coefficient is then fixed by the leading angular velocity;
4. the cubic velocity coefficient is uniquely determined and divergence-free;
5. the periodicity rules out the growing homogeneous mode and the cubic velocity logarithm.

It does **not** establish the required far-field expansion. The profile hypotheses quoted in the paper give upper bounds such as \(|W|=O(r^{-1})\), \(|\nabla W|=O(r^{-2})\), and \(|\nabla^2W|=O(r^{-3})\); these bounds alone do not prove that \(rW(s,r\theta)\) converges to an angular trace \(A(\theta)\), nor do they give differentiated \(r^{-3}\) remainder estimates. No profile-existence, nonexistence, or blow-up conclusion follows from this note alone.

The next mathematical gap is to derive (or disprove) the differentiated homogeneous tail expansion from the actual certificate/profile estimates, without silently strengthening the theorem's hypotheses.

## References

- Alpöge and Buckmaster, *Finite-time blow-up for the Navier--Stokes equations* (20 November 2026), §1.1, especially pp. 4--5 for the profile symmetries; companion repository: https://github.com/tristanbuckmaster/navier-stokes.
- PRESSURE_RESONANCE_FAR_FIELD_COMPATIBILITY.md, §7, for the homogeneous divergence-free annular-flux identity.
- RESONANT_CUBIC_FAR_FIELD_EQUATION.md for the preceding conditional coefficient equation.
