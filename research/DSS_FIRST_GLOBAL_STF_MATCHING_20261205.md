# First global STF moments after the l=3 resonance cancellation

**Date:** 2026-12-05
**Status:** exact angular contractions for the leading/first-correction cross stress; radial asymptotics are conditional on the homogeneous expansion.

## 1. STF angular kernels

For an axisymmetric stress pair \(u\otimes v+v\otimes u\), let \(u_r,v_r\) be radial components, \(u_z,v_z\) their Cartesian axial components, and \(u\cdot v\) the Euclidean dot product. With the common azimuthal factor \(2\pi\) omitted, the rank-three and rank-five STF contractions against the axial harmonics are
\[
K_3/r=5u_zv_zc-(u_zv_r+v_zu_r)-(u\cdot v)c,
\]
\[
\begin{aligned}
K_5/r^3={}&\frac{21}{2}u_zv_zc^3
-\frac{21}{4}(u_zv_r+v_zu_r)c^2
-\frac74(u\cdot v)c^3\\
&+\frac34(u_zv_r+v_zu_r)
+\frac34(u\cdot v)c
+\frac32u_rv_rc.
\end{aligned}
\]
These follow by polarizing the solid harmonics \(r^3P_3(z/r)\) and \(r^5P_5(z/r)\).

## 2. Cross moment of the leading field and first correction

Use
\[
a_r=\alpha c,\quad a_\theta=-\frac\alpha2h,\quad a_\phi=\sigma h,
\]
\[
C_r=2(\nu\alpha-\beta)c-2K P_2(c),\quad
C_\theta=h(\nu\alpha-\beta-Kc),\quad
C_\phi=h\sigma(2\nu-\alpha c),
\]
where \(K=3\alpha^2/4-\sigma^2\). Exact angular integration gives
\[
\boxed{I_3(a,C)=\frac{2\alpha}{105}(-31K+14\sigma^2),}
\]
\[
\boxed{I_5(a,C)=\frac{2\alpha K}{15}.}
\]
Both are independent of the free pressure coefficient \(\beta\) and viscosity \(\nu\). The leading self-stress \(a\otimes a\) has zero rank-three and rank-five angular moments by the parity calculation in the solenoidal-cutoff note.

## 3. Consequence at the first resonance ratio

The local \(P_3\) resonance cancellation is \(\sigma^2=31\alpha^2/60\). Then
\[
K=\frac{7\alpha^2}{30},\qquad I_3(a,C)=0,
\qquad \boxed{I_5(a,C)=\frac{7\alpha^3}{225}\ne0\quad(\alpha\ne0).}
\]
Thus the rank-three logarithmic moment vanishes with the local resonance, while the rank-five leading/first-correction angular moment remains nonzero. This is a direct reason not to discard the free \(P_5\) global coefficient using the conditional parity hypothesis.

## 4. Radial cutoff consequences

For the free \(r^{-4}P_3\) pressure mode, the stress moment order is one. The \(a\otimes C\) stress has radial degree \(-4\), so its moment integrates as \(\int dr/r\). Its logarithmic coefficient is proportional to \(I_3(a,C)\); the first resonance condition removes it. The leading \(a\otimes a\) rank-three moment is zero, so the remaining rank-three coefficient is a finite part determined by the core and the solenoidal cutoff annulus.

For the free \(r^{-6}P_5\) mode, the stress moment order is three. The \(a\otimes C\) contribution integrates as \(\int r\,dr\), giving an \(R^2\) outer-cutoff term with nonzero angular coefficient at the first resonance ratio. The next profile-order pair \(a\otimes D+C\otimes C\) is the logarithmic order; the angular-degree selection rule excludes its forced \(P_5\) projection in the filtered branch. Therefore, conditionally on the expansion,
\[
M_3(R)=\widetilde C_{3,1}R^2+M_3^{\rm ren}+o(1),
\qquad \widetilde C_{3,1}\ne0\text{ for }\alpha\ne0,
\]
where the omitted normalization includes the common \(2\pi\) factor and the chosen STF convention.

With \(R=L/\sqrt\tau\), the corresponding physical pressure coefficient is multiplied by \(\tau^2\), so this \(R^2\) term contributes at scale \(\tau L^2\) and vanishes at fixed physical \(x\) as \(t\uparrow T\). It is nevertheless present in the time-dependent similarity pressure and must be included in matching the cutoff family.

## 5. What remains open

1. Derive the next velocity correction \(D\) with the same sign/normalization conventions.
2. Compute the full rank-five logarithmic projection from \(a\otimes D+C\otimes C\) and verify the angular-degree cancellation directly.
3. Evaluate the rank-three finite part for the explicit solenoidal cutoff, including the transition annulus.
4. Recompute the nonlocal pressure of the fixed-physical-radius cutoff and match its \(P_3/P_5\) coefficients to the inner expansion.
5. Bound the complete residual and prove a stability/perturbation theorem.

This is a global matching calculation, not an exact solution or blow-up proof.

## 6. Reproducibility

Run:

    python3 -B research/check_dss_first_global_stf_moments.py
    python3 -B research/test_dss_first_global_stf_moments.py

The exact-rational checker verifies the STF angular contractions for several rational parameter sets and the nonzero rank-five coefficient at the first resonance ratio. Radial powers and full pressure normalization are handled separately.
