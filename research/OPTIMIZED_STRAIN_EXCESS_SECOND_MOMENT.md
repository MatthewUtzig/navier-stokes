# Optimized strain-excess second-moment bound

**Date:** 2026-12-05
**Status:** Exact consequence of the averaged vorticity-enstrophy identity; no global strain cap is required.
**Scope:** Necessary profile constraint, not a profile construction or a blow-up theorem.

Let \(W\) be a smooth, divergence-free, similarity-periodic profile with sufficient decay for the integrations by parts. Set
\[
\Omega=\nabla\times W,\qquad
S_W=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
\lambda=\lambda_{\max}(S_W),
\]
and
\[
A=\overline{\|\nabla\Omega\|_2^2}>0,\qquad
B=\overline{\|\Omega\|_2^2}>0.
\]
Assume
\[
\overline{\int\Omega\cdot S_W\Omega}
=\nu A+\tfrac14B.
\tag{1}
\]
The Rayleigh inequality implies, for every \(s\geq0\),
\[
\overline{\int(\lambda-\tfrac14-s)_+|\Omega|^2}
\geq\nu A-sB.
\tag{2}
\]
Indeed, \((z)_+\geq z\), and (1) supplies the average of
\((\lambda-\tfrac14-s)|\Omega|^2\).

Choose the finite cutoff
\[
\delta=\frac{\nu A}{B}>0.
\]
Integrating (2) over \(0\leq s\leq\delta\) gives
\[
\overline{\int|\Omega|^2
\left[\int_0^\delta(\lambda-\tfrac14-s)_+\,ds\right]}
\geq\nu A\delta-\tfrac12B\delta^2.
\]
For every \(y\geq0\),
\[
\int_0^\delta(y-s)_+\,ds\leq\int_0^\infty(y-s)_+\,ds
=\tfrac12y^2.
\]
Tonelli's theorem therefore yields
\[
\tfrac12\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\geq\nu A\delta-\tfrac12B\delta^2.
\]
Substituting \(\delta=\nu A/B\) proves
\[
\boxed{
\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\geq\frac{\nu^2A^2}{B}.
}
\tag{3}
\]

This argument integrates only over the finite interval \([0,\nu A/B]\). It does not integrate to a global strain cap, does not require such a cap, and does not require a separate cap-reach condition. The exact-rational companion for the Sobolev closure also checks
\[
\frac{\nu^2A^2}{B}
-\left(2\nu A\delta-B\delta^2\right)
=B\left(\delta-\frac{\nu A}{B}\right)^2\geq0.
\]

The bound is useful for enstrophy-weighted strain-distribution diagnostics. It is necessary, not sufficient, and does not establish existence of a profile or finite-time blow-up.
