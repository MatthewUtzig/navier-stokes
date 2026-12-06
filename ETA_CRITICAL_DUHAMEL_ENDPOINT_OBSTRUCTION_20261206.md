# Endpoint Duhamel obstruction for the 5D meridional-vorticity source

Date: 2026-12-06 UTC

Status: scaling and heat-semigroup obstruction audit. This identifies a failure of a naive estimate; it neither proves nor disproves blow-up.

## 1. The critical bridge being investigated

For the axisymmetric 5D lift,
\[
\Delta_5\phi=-\eta,\qquad a=-\partial_z\phi.
\]
The order-one potential estimate has the endpoint form
\[
\|a(t)\|_\infty\lesssim \|\eta(t)\|_{L^{5,1}(\mathbb R^5)}
\]
under the usual potential-theoretic hypotheses. Since \(a\) scales like \(\lambda^2\) and time scales like \(\lambda^{-2}\), the target
\[
\eta\in L_t^1L_x^{5,1}
\]
is scale-compatible with controlling \(\int\|a_-(t)\|_\infty\,dt\), which appears in the swirl-quotient maximum principle.

The meridional-vorticity equation contains the source \(\partial_z(\xi^2)\):
\[
\partial_t\eta+V\cdot\nabla_5\eta
=\nu\Delta_5\eta+\partial_z(\xi^2).
\tag{1}
\]

## 2. Exact heat-semigroup exponent

In dimension \(d=5\), the heat estimate for one derivative is
\[
\|\nabla e^{\nu\tau\Delta_5}f\|_{L^{q}}
\lesssim
(\nu\tau)^{-\gamma}\|f\|_{L^{p}},
\quad
\gamma=\frac12+\frac52\left(\frac1p-\frac1q\right).
\]
For the scale-matched source/target pair \(p=5/2\), \(q=5\),
\[
\gamma=\frac12+\frac52\left(\frac25-\frac15\right)=1.
\tag{2}
\]
The same scaling exponent applies to the corresponding Lorentz-space estimate
\[
L^{5/2,1}\longrightarrow L^{5,1}.
\]
Thus the direct Duhamel estimate for the source term has the endpoint kernel
\[
\|\nabla e^{\nu(t-s)\Delta_5}(\xi(s)^2)\|_{L^{5,1}}
\lesssim
(t-s)^{-1}\|\xi(s)^2\|_{L^{5/2,1}}.
\tag{3}
\]

The time singularity is non-integrable. A bound on
\(\|\xi^2\|_{L^\infty_tL^{5/2,1}_x}\) alone therefore does not justify the desired \(L_t^1L_x^{5,1}\) estimate by absolute-value Duhamel integration.

## 3. What this rules out—and what it does not

It rules out the naive argument:
\[
\text{bounded }L^\infty_tL^{5/2,1}_x\text{ source}
\quad\Longrightarrow\quad
\eta\in L^1_tL^{5,1}_x
\]
using only the absolute heat-kernel bound (3).

It does **not** rule out the target estimate. Possible missing ingredients include:
- cancellation in the derivative source \(\partial_z(\xi^2)\);
- time regularity or vanishing of the source near the evaluation time;
- paraproduct/frequency-localized estimates;
- transport-diffusion structure not retained by the free heat semigroup;
- a stronger time-space norm for \(\xi\);
- a coupled estimate in which the meridional and swirl terms cancel.

Any proposed repair must be proved along the same solution trajectory and must retain the pressure and boundary contributions. A formal cancellation in a truncated or forced model is insufficient.

## 4. Next decisive research question

Find the weakest scale-compatible hypothesis on \(\xi\) and the coupled transport field \(V\) that upgrades the endpoint \((t-s)^{-1}\) estimate to an integrable time bound, or prove that the required cancellation is unavailable for a candidate concentration profile.

This is a precise obstruction at the critical bridge between swirl control and radial-strain control. It is not evidence that the obstruction can be saturated by a Navier--Stokes solution.
