# Profile-energy Rayleigh identity gives a Laplacian/gradient gap

**Date:** 2026-12-05  
**Status:** exact conditional theorem for smooth, spatially decaying, similarity-periodic profiles; not a profile construction or blow-up theorem.

## 1. Question

The strain-moment hierarchy depends on
\[
A=\overline{\|\Delta W\|_2^2},\qquad
B=\overline{\|\nabla W\|_2^2},
\]
and a previous scaling audit correctly observed that divergence-free structure and whole-space Sobolev information alone cannot bound A/B away from zero. The dilation W_L(y)=W(y/L) makes that ratio scale like L^{-2}.

Can the *similarity-profile equation itself* supply the missing scale constraint?

## 2. Exact profile energy balance

Use the unforced three-dimensional discretely self-similar equation
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0,
\qquad \nabla\cdot W=0.
\]
Assume W is smooth, periodic in s, and has sufficient uniform spatial decay for all integrations by parts below. Set
\[
C=\overline{\|W\|_2^2},\quad
B=\overline{\|\nabla W\|_2^2},\quad
A=\overline{\|\Delta W\|_2^2}.
\]
Pair the equation with W and integrate in space and over one similarity period. The time derivative averages to zero; convection and pressure vanish by incompressibility; viscosity contributes nu B. In dimension three,
\[
\tfrac12\int (y\cdot\nabla W)\cdot W
=-\tfrac34\|W\|_2^2,
\]
which combines with the amplitude term +1/2 W to give -1/4 C. Therefore
\[
\boxed{\nu B=\tfrac14 C.}
\tag{1}
\]
This is the d=3 case of the existing dimension-d identity in PERIODIC_SELF_SIMILAR_ENERGY_BALANCE.md.

## 3. New consequence: a scale-independent spectral gap

For each s, integration by parts gives
\[
\|\nabla W(s)\|_2^2
=-\int W(s)\cdot\Delta W(s).
\]
Cauchy--Schwarz on space-time (normalized period measure) yields
\[
B^2\leq C A.
\]
Combining with (1), for a nonzero profile (so B,C>0),
\[
\frac AB\geq\frac BC
=\boxed{\frac1{4\nu}}.
\tag{2}
\]
Thus the low-frequency dilation family remains a valid obstruction for arbitrary divergence-free test fields, but it cannot satisfy the actual smooth periodic similarity-profile equation and all its decay hypotheses while retaining arbitrarily small A/B. The profile energy identity fixes the mean-square frequency, and Cauchy forces a corresponding lower bound on the second frequency moment.

Equality in (2) requires equality in space-time Cauchy, hence -Delta W = (B/C)W almost everywhere in the period-space cylinder (in the real Hilbert-space sense). On R^3, a nonzero L2 field cannot be an exact eigenfunction of -Delta with a single positive eigenvalue: its Fourier transform would be supported on a sphere of Lebesgue measure zero. Consequently, under the stated whole-space L2 assumptions, the inequality is strict for a nonzero profile, although the universal infimum remains 1/(4 nu).

## 4. Immediate combination with existing strain estimates

The existing Sobolev strain-moment closure states
\[
Y_*^2\geq\frac{9\sqrt3\pi^2}{4}
\frac{(1/4+\nu r)^2}{\sqrt r},
\qquad r=A/B.
\]
Using r >= 1/(4 nu), the right-hand side is increasing for r>0 because its logarithmic derivative is
\[
\frac{2\nu}{1/4+\nu r}-\frac1{2r}
=\frac{3\nu r-1/4}{2r(1/4+\nu r)},
\]
which is nonnegative for r >= 1/(4 nu). Hence
\[
\boxed{Y_*^2\geq
\frac{9\sqrt3\pi^2}{4}
\frac{(1/2)^2}{1/(2\sqrt\nu)}
=\frac{9\sqrt3\pi^2}{8}\sqrt\nu.}
\tag{3}
\]
This is a valid sharpened necessary bound within the same smooth, decaying, periodic profile class. It does not prove that a profile exists, nor does it exclude the claimed construction without a rigorous upper bound for Y_*.

## 5. Hypotheses and limitations

- The profile must be periodic in similarity time (or satisfy a version with zero averaged energy derivative).
- W, grad W and Delta W must be square-integrable in space-time; decay must justify the drift boundary term.
- Pressure and nonlinear terms must have sufficient integrability for their cancellations.
- The result is specific to the unforced profile equation and its stated normalization.
- Forced equations, different similarity exponents, nonperiodic profiles, or weak profiles require a fresh balance with all defect/boundary terms retained.
- This is a necessary condition only. No blow-up theorem follows.

## 6. Verification

Run `python3 -B research/check_profile_energy_rayleigh_gap.py`. The companion exact-rational checker verifies the Cauchy consequence and monotonicity algebra for rational test values. Analytic integrations by parts remain conditional on the hypotheses stated above.

**Conclusion:** the profile L2 energy identity supplies precisely the missing low-frequency scale information that function-space estimates alone cannot provide. This is a useful bridge from the similarity-profile PDE to the existing enstrophy/strain hierarchy.
