# Temporal Hölder obstruction in the Betchov enstrophy lower-bound route

**Date:** 2026-12-05  
**Status:** exact functional obstruction and proof audit; not a Navier–Stokes counterexample.  
**Target:** the time-Hölder step used by the proposed enstrophy lower-bound argument in PR #77.

## 1. The valid spatial and period identities

For a smooth decaying divergence-free similarity profile, set
\[
X(s)=\|\nabla W(s)\|_2,\qquad Y(s)=\|\Delta W(s)\|_2,
\]
and
\[
A=\int_0^P Y(s)^2\,ds,\qquad E=\int_0^P X(s)^2\,ds.
\]
The period-integrated gradient-enstrophy identity gives
\[
\nu A+\tfrac14E=-\int_0^P N(s)\,ds.
\]
The Betchov–Talenti estimate from EXPLICIT_SOBOLEV_STRAIN_PROFILE_THRESHOLD.md gives the valid pointwise bound
\[
|N(s)|\le C_0X(s)^{3/2}Y(s)^{3/2},
\qquad C_0=\frac{2}{3^{9/4}\pi}.
\]
Consequently,
\[
\nu A+\tfrac14E
\le C_0\int_0^P X(s)^{3/2}Y(s)^{3/2}\,ds.
\tag{1}
\]
This is a valid reduction. The remaining mixed temporal moment must be controlled by an additional estimate.

## 2. The proposed Hölder step is invalid

PR #77 claims
\[
\int_0^P X^{3/2}Y^{3/2}\,ds
\le E^{3/4}A^{3/4},
\tag{2}
\]
describing this as Hölder with exponents \(4/3\) and \(4/3\). Those exponents cannot be used for two factors: their reciprocal sum is
\[
\frac{3}{4}+\frac{3}{4}=\frac32>1.
\]
More importantly, (2) is false even for smooth nonnegative periodic functions. Separate \(L^2_s\) bounds on \(X\) and \(Y\) do not control this degree-three mixed moment.

## 3. Smooth synchronized-spike counterexample

Choose a nonzero \(\varphi\in C_c^\infty((-1,1))\), \(\varphi\ge0\), normalized by
\[
\int_{\mathbb R}\varphi(t)^2\,dt=1.
\]
Fix \(s_0\in(0,P)\). For sufficiently large integer \(n\), define on one period
\[
X_n(s)=Y_n(s)=n\,\varphi(n^2(s-s_0)),
\]
and extend periodically. These are smooth periodic functions because their support stays strictly inside the period.

Changing variables \(t=n^2(s-s_0)\) gives
\[
\int_0^P X_n^2\,ds=\int_0^P Y_n^2\,ds=1,
\]
whereas
\[
\int_0^P X_n^{3/2}Y_n^{3/2}\,ds
=\int_0^P X_n^3\,ds
=n\int_{\mathbb R}\varphi(t)^3\,dt
\longrightarrow\infty.
\]
Thus the left side of (2) is unbounded while its proposed right side equals \(1\). No universal constant can repair (2) using only \(E\) and \(A\).

## 4. Divergence-free test-field realization

The same temporal scaling can be realized by smooth divergence-free test fields (not solutions of the profile PDE). Fix a nonzero
\(\psi\in C_c^\infty(\mathbb R^3;\mathbb R^3)\) with
\(\nabla\cdot\psi=0\), and set
\[
W_n(s,y)=a_n(s)\psi(y),\qquad
a_n(s)=n\varphi(n^2(s-s_0)).
\]
Then
\[
X_n(s)=a_n(s)\|\nabla\psi\|_2,\qquad
Y_n(s)=a_n(s)\|\Delta\psi\|_2.
\]
The period integrals of \(X_n^2\) and \(Y_n^2\) are independent of \(n\), while
\[
\int_0^P X_n^{3/2}Y_n^{3/2}\,ds
=n\,\|\nabla\psi\|_2^{3/2}\|\Delta\psi\|_2^{3/2}
\int\varphi^3\to\infty.
\]
This confirms that smoothness, periodicity, divergence-free structure, and the two quadratic temporal norms alone do not imply (2). The fields \(W_n\) do not solve the Navier–Stokes similarity-profile equation; they are not blow-up examples.

## 5. What would repair the argument

A valid replacement must provide additional temporal information, for example:
- \(X,Y\in L^3(0,P)\) with quantitative bounds, followed by Cauchy–Schwarz on \(X^3,Y^3\);
- uniform-in-time bounds \(X_*,Y_*<\infty\), giving the different estimate
  \[
  \int_0^P X^{3/2}Y^{3/2}\,ds
  \le P X_*^{3/2}Y_*^{3/2};
  \]
- a profile-equation or certificate estimate that directly controls the mixed moment.

Smoothness of a profile may imply finite temporal suprema when combined with uniform spatial decay, but those constants must be stated and quantitatively connected to the claimed enstrophy threshold. They do not follow from \(E,A\) by the asserted Hölder step.

The existing note WEIGHTED_STRAIN_SECOND_MOMENT_TEMPORAL_OBSTRUCTION.md gives a related spike obstruction for the \(Y^3\) moment in the weighted-strain route. The present construction targets the exact \(X^{3/2}Y^{3/2}\) moment in PR #77.

## 6. Valid replacement already merged

If a quantitative peak bound \(X_*=\operatorname*{ess\,sup}_{s\in[0,P]}X(s)\) is retained, the mixed moment does admit a valid estimate:
\[
X^{3/2}Y^{3/2}\le X_*X^{1/2}Y^{3/2},
\]
and Hölder with exponents \(4\) and \(4/3\) gives
\[
\int_0^P X^{3/2}Y^{3/2}\,ds
\le X_* E^{1/4}A^{3/4}.
\]
The reciprocal exponents now sum to \(1\). The factor \(X_*\) is essential.

The repository already contains a stronger, valid implementation of this route in
BETCHOV_L2_PERIOD_AVERAGED_RESIDUAL_FLOOR.md, merged as PR #230. It uses the fractional-Betchov constant \(C_f=1/(3\sqrt6\pi)\) and a normalized period-averaged \(L^2_sL^2_y\) residual budget. For residual ratio \(\eta<\sqrt\nu\), it proves
\[
X_*\ge \frac1{C_f}\frac{4\nu z_*-2\eta}{3\sqrt{z_*}},
\qquad
z_*=\frac{\sqrt{\eta^2+3\nu}-\eta}{2\nu}.
\]
At zero residual this gives
\[
X_*\ge \frac{12\pi}{3^{1/4}}\nu^{3/4}.
\]
This is a peak-strain necessary condition, not a lower bound for the period-integrated enstrophy \(E\). See https://github.com/MatthewUtzig/navier-stokes/pull/230.

## 7. Audit conclusion

Equation (1) is valid. The step from (1) to the claimed \(E^{3/4}A^{3/4}\) bound is not. Therefore the numerical lower bound in PR #77 is not established by the submitted argument. This is a proof-gap finding, not a disproof of the underlying profile-existence or blow-up claim. The result must not be merged as a theorem unless a valid PDE-derived temporal estimate replaces (2).


## 8. Reproduction

Run python3 -B research/check_betchov_time_holder_obstruction.py. The checker verifies the exact amplitude/width scaling and the invalid Hölder exponent sum; it does not prove the PDE identities or a Navier–Stokes counterexample.
