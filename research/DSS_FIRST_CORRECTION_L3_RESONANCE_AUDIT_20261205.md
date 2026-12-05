# First correction and the l=3 pressure resonance: exact coefficient and parity audit

**Date:** 2026-12-05
**Status:** exact first-correction calculation in the axisymmetric homogeneous expansion.

## 1. Leading field and pressure

Take
\[
a=r^{-1}(\alpha c e_r-\tfrac\alpha2h e_\theta+\sigma h e_\phi),
\quad h^2=1-c^2.
\]
The convective acceleration has components
\[
N_r=r^{-3}\left[\left(\frac{\alpha^2}{4}-\sigma^2\right)
-\left(\frac{5\alpha^2}{4}-\sigma^2\right)c^2\right],
\]
\[
N_\theta=r^{-3}h c\left(\frac{\alpha^2}{4}-\sigma^2\right),
\qquad
N_\phi=-r^{-3}\alpha\sigma c h.
\]
Solving \(-\Delta p_0=\nabla\cdot N\) gives
\[
p_0=r^{-2}\left[-\frac{\alpha^2+4\sigma^2}{12}
+\frac{\alpha^2-2\sigma^2}{3}P_2(c)+\beta c\right],
\]
where \(\beta r^{-2}P_1\) is the free harmonic mode.

## 2. First velocity correction

For the backward self-similar profile equation
\[
-\nu\Delta W+\tfrac12(y\cdot\nabla W+W)
+(W\cdot\nabla)W+\nabla P=0,
\]
the degree-\(-3\) drift on \(C\) is \(-C\). Thus
\[
C=-\nu\Delta a+(a\cdot\nabla)a+\nabla p_0.
\]
Set
\[
K=\frac{3\alpha^2}{4}-\sigma^2,
\qquad A=\nu\alpha-\beta.
\]
The resulting degree-\(-3\) components are
\[
\boxed{
F_1(c)=2Ac-2K P_2(c),\quad
G_1(c)=A-Kc,\quad
J_1(c)=\sigma(2\nu-\alpha c).
}
\]
The divergence-free identity is exact:
\[
F_1=-\frac d{dc}\big((1-c^2)G_1\big).
\]

## 3. Correct cross-pressure source and l=3 coefficient

For \(a\) (homogeneity \(-1\)) interacting with \(C\) (homogeneity \(-3\)), the radial and polar coefficients of
\((a\cdot\nabla)C+(C\cdot\nabla)a\) are
\[
B=-4F_0F_1-h^2\big(G_0F_1'+G_1F_0'+2G_0G_1+2J_0J_1\big),
\]
\[
H=-2F_0G_1+2cG_0G_1-h^2(G_0G_1)'-2cJ_0J_1.
\]
The order-one pressure source is
\[
S_{01}=-3B-\frac d{dc}(h^2H).
\]
Its \(c^3\) coefficient is
\[
[S_{01}]_{c^3}=\alpha\left(-31K+14\sigma^2\right)
=\alpha\left(-\frac{93}{4}\alpha^2+45\sigma^2\right).
\]
Since \(c^3=\frac25P_3(c)+\frac35P_1(c)\), the Legendre-\(3\) source coefficient is
\[
\boxed{
[S_{01}]_{P_3}=\frac{2\alpha}{5}
\left(45\sigma^2-\frac{93}{4}\alpha^2\right).
}
\]
For \(\alpha\ne0\), cancellation of the first \(l=3\) resonance therefore requires
\[
\boxed{\sigma^2=\frac{31}{60}\alpha^2.}
\]
This coefficient is independent of the free pressure parameter \(\beta\) and viscosity \(\nu\). They affect lower angular components, but not the resonant \(P_3\) projection.

## 4. Important correction to the alternating-parity hypothesis

The first correction does **not** lie in the simple alternating parity class previously tested when \(\nu\sigma\ne0\):
\[
J_1(c)=2\nu\sigma-\alpha\sigma c
\]
contains a nonzero even constant term. Choosing \(\beta=\nu\alpha\) removes the even constant in \(G_1\) and the odd term in \(F_1\), but it cannot remove \(2\nu\sigma\) from \(J_1\).

Therefore the earlier parity filter is only a conditional invariant-subspace result; it cannot be applied to the nonzero-swirl viscous first correction without an additional argument or a different profile ansatz. In particular, the vanishing of the free \(r^{-6}P_5\) coefficient is **not established** for the actual viscous swirl expansion. Its global rank-five STF moment must be computed from the corrected coefficients and cutoff annulus.

## 5. Scope and next step

This calculation establishes the first correction and the exact local \(l=3\) cancellation condition. It does not prove that the subsequent profile coefficients exist, that the free \(P_3\) coefficient matches the global stress moment, or that any finite-energy cutoff has a small full residual. The next task is to use these corrected \(F_1,G_1,J_1\) in the rank-three global moment and then compute the rank-five moment at the next order without imposing the unverified parity restriction.

No blow-up theorem is claimed.

## 6. Reproducibility

Run:

    python3 -B research/check_dss_first_correction_l3_resonance.py
    python3 -B research/test_dss_first_correction_l3_resonance.py

The exact-rational checker verifies the divergence-free identity, the \(P_3\) source coefficient, its independence from \(\beta,\nu\), and the parity obstruction for \(\nu\sigma\ne0\).
