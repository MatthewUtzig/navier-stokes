# Correction: degree -3 divergence is implied by the pressure Poisson equation

**Supersedes the claimed pure-swirl degree -3 obstruction in the prior draft.** The apparent nonzero divergence came from an incorrect contraction for the pressure source. With the correct source and pressure sign, the divergence vanishes identically.

Let a be smooth and divergence-free, and let q satisfy
\[
-\Delta q=\partial_i a_j\,\partial_j a_i.
\]
For the steady coefficient
\[
C_*=(a\cdot\nabla)a+\nabla q-\Delta a,
\]
the product rule gives
\[
\begin{aligned}
\nabla\cdot((a\cdot\nabla)a)
&=\partial_i a_j\,\partial_j a_i
 +a_j\partial_j(\partial_i a_i)\\
&=\partial_i a_j\,\partial_j a_i,
\end{aligned}
\]
and therefore
\[
\nabla\cdot C_*
=\partial_i a_j\,\partial_j a_i+\Delta q
-\Delta(\nabla\cdot a)=0.
\]
Thus the divergence-free condition for this forced correction is automatic once the leading pressure Poisson equation is satisfied and all terms are justified in the same function/distribution class. It is not a separate Fredholm gate.

For the explicit swirl family, the corrected calculation in `SPHERICAL_PRESSURE_SWIRL_FREDHOLM_EXAMPLE.md` gives a pressure polynomial Q(c) for every real alpha, and the l=1 projection vanishes. The prior assertion that alpha nonzero fails pressure compatibility and that alpha zero fails correction divergence is withdrawn.

Independent next-order obstructions must come from the remaining components of the next profile equation, periodic solvability, asymptotic matching, or controlled remainder estimates—not from rechecking a divergence identity already enforced by pressure.
