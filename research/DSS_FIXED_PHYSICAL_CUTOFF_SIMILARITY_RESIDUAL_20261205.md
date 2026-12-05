# Fixed-physical-radius cutoff cancels the similarity drift exactly

**Date:** 2026-12-05
**Status:** exact kinematic identity; nonlinear/pressure residual estimates remain open.

## 1. The apparent drift obstruction

A time-independent similarity cutoff \(\chi(r/R)W\) produces a drift residual of size \(R^{-1}\) in its transition annulus. That estimate is misleading for a cutoff at a fixed physical radius: in similarity variables the cutoff radius must move with time, and its time derivative cancels the drift term exactly.

Let \(\tau=T-t=e^{-s}\), \(y=x/\sqrt\tau\), and fix a physical outer radius \(L\). Then
\[
R(s)=\frac L{\sqrt\tau}=Le^{s/2},
\qquad \chi(r/R(s))=\chi(|x|/L).
\]
The cutoff is stationary in physical space and expands in similarity coordinates.

## 2. Exact cancellation for a solenoidal vector-potential cutoff

Let \(A(y)\) be homogeneous of degree zero and set \(W=\nabla_y\times A\), so \(W\) is homogeneous of degree \(-1\). Define
\[
U_R(y,s)=\nabla_y\times\big(\chi(r/R(s))A(y)\big).
\]
Because \(\chi(r/R(s))\) depends on \(s\) and \(y\) only through \(re^{-s/2}/L\),
\[
\left(\partial_s+\frac12y\cdot\nabla_y\right)
\big[\chi(r/R(s))A(y)\big]=0.
\]
For any vector field \(B\),
\[
\nabla\times(y\cdot\nabla B)
=(y\cdot\nabla+1)(\nabla\times B).
\]
Taking the curl of the preceding identity gives
\[
\boxed{
\partial_s U_R+\frac12(y\cdot\nabla U_R+U_R)=0.
}
\]
Thus the time-dependent fixed-physical-radius cutoff creates **no similarity-drift residual at all**, including in the transition annulus. The cutoff remains exactly divergence-free because it is a curl.

For the leading axisymmetric swirl field, use the explicit potential
\[
A=\sigma h e_\theta+\frac\alpha2h e_\phi.
\]
Then \(U_R=\nabla\times(\chi A)\) is the explicit solenoidal cutoff in DSS_DIVERGENCE_FREE_CUTOFF_ANNULUS_SCALING_20261205.md.

## 3. Remaining annular residual scales

Assume the exterior profile \(W\) solves the stationary similarity equation
\[
-\nu\Delta W+(W\cdot\nabla)W+\nabla P=0,
\qquad \nabla\cdot W=0,
\]
where the drift term vanishes because \(W\) is homogeneous of degree \(-1\). In the annulus \(r\asymp R\), the solenoidal cutoff field is \(O(R^{-1})\), its first derivatives are \(O(R^{-2})\), and its second derivatives are \(O(R^{-3})\). The local diffusion and nonlinear cutoff defects are therefore \(O(R^{-3})\); over an annulus of volume \(O(R^3)\), their unweighted \(L^2\) size is \(O(R^{-3/2})\), provided the angular profile and cutoff derivatives are bounded.

This estimate is only for the local diffusion/nonlinearity defects. It does **not** include the pressure correction.

## 4. The pressure matching obstruction remains global

Pressure is nonlocal. Recomputing pressure from \(U_R\) changes it inside \(r<R\) by a harmonic function whose coefficients are fixed by the global stress moments of the cutoff field. These are precisely the free \(r^{-2n}P_{2n-1}\) modes identified by the multipole analysis.

Within the generated axisymmetric parity class, the \(r^{-6}P_5\) coefficient is excluded, while \(r^{-4}P_3\) and \(r^{-8}P_7\) remain parity-compatible. The latter coefficients must be computed from the full solenoidal cutoff, including its annular correction. If they do not match the free coefficients in the inner profile, the pressure-gradient residual need not be small even though the local cutoff defects decay like \(R^{-3}\).

## 5. A concrete route toward a finite-energy approximate solution

1. Construct an exterior stationary profile \(W\) with the required \(1/r\) tail and fixed degree-zero vector potential \(A\).
2. Form the fixed-physical-radius cutoff \(U_R=\nabla\times(\chi(r/R(s))A)\), which is exactly divergence-free and has zero similarity-drift defect.
3. Recompute the pressure from \(U_R\) and evaluate its rank-three and rank-seven STF stress moments (rank five is parity-forbidden in the stated class).
4. Match those global harmonic coefficients to the inner profile's free pressure modes.
5. Bound the complete residual, including the nonlocal pressure-gradient difference, in a norm suitable for a stability/perturbation theorem.

This is a more precise finite-energy gluing program. It is not yet a construction of an exact solution: the exterior profile, global pressure matching, and stability estimate remain unproved.

## 6. Reproducibility

Run:

    python3 -B research/check_dss_fixed_physical_cutoff_scaling.py
    python3 -B research/test_dss_fixed_physical_cutoff_scaling.py

The exact-rational companion verifies the similarity scaling exponents and the annular local-residual estimate. It does not bound the nonlocal pressure correction.
