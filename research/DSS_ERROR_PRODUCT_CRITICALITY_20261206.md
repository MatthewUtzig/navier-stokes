# Critical product-norm audit for the DSS error forcing

Date: 2026-12-06  
Status: exact Hölder/Sobolev bookkeeping; identifies a potentially circular closure.

## 1. Nonlinear tensor

For U=W+E, the tensor in the projected DSS error equation expands as
\[
F=E\otimes U+W\otimes E
=E\otimes W+W\otimes E+E\otimes E.
\]
The pressure estimate in the gauge-normalized cutoff note is naturally available at p=3/2 if F∈L^{3/2}(R³), since the double Riesz transforms are bounded on L^{3/2}.

## 2. Cross terms versus the quadratic error

If W∈\dot H^1(R³) and E∈L²(R³), Sobolev gives W∈L⁶ and Hölder gives
\[
\|E\otimes W\|_{3/2}
\le \|E\|_2\|W\|_6
\le C\|E\|_2\|\nabla W\|_2.
\]
The same bound holds for W⊗E. Thus these two cross terms are controlled by L² tracking of E and a uniform profile \dot H¹ bound.

The remaining quadratic term is different:
\[
\|E\otimes E\|_{3/2}=\|E\|_3^2.
\]
The three-dimensional interpolation inequality gives
\[
\|E\|_3^2\le C\|E\|_2\|\nabla E\|_2.
\]
Therefore the full L^{3/2} pressure-forcing bound requires a uniform \dot H¹ bound on E (or a genuinely different estimate for E⊗E). L² tracking alone does not close it.

## 3. Consequence for the L²-to-H¹ bootstrap

The pressure-aware cutoff estimate and the global Calderón–Zygmund estimate do not by themselves upgrade L² similarity tracking to H¹. The cross terms are affordable under a profile \dot H¹ bound, but the quadratic error term contains precisely the gradient norm the proposed parabolic bootstrap is trying to obtain.

This is a concrete circularity test:
- If a candidate argument inserts \|E\|_3²≤C\|E\|_2\|∇E\|_2 and then assumes the desired uniform \|∇E\|_2 bound, it has not closed the bootstrap.
- If the error equation supplies a coercive estimate that absorbs the quadratic term with constants independent of phase and cutoff radius, that estimate must be proved explicitly.
- Alternatively, use a smallness/structure condition that controls E⊗E without presupposing H¹ tracking, and state its scale and time integrability.

## 4. Pressure and tail qualifications

Even if F∈L^{3/2}, the pressure estimate applies to the canonical whole-space Riesz pressure only after the decay/gauge and global integrability assumptions are justified. If the profile/error decomposition carries a harmonic pressure component, its annular oscillation still requires a separate exterior estimate. The cutoff commutator and Bogovskii correction terms remain in force.

## 5. Research decision

The direct global L^{3/2} Calderón–Zygmund route is not a free consequence of the L² tracking hypothesis. It closes the profile-error cross terms but leaves the self-interaction E⊗E as a critical obstruction. The next step is to search for a coercive relative-energy estimate, a small-data-in-critical-space regime, or a cancellation in the projected quadratic error that avoids assuming the target H¹ bound.

No uniform H¹ estimate, candidate profile, certificate verification, or blow-up theorem is established.
