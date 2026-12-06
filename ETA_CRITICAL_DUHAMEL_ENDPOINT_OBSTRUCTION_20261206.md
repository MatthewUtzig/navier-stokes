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

More generally, for a one-derivative heat map in dimension \(d\), the time exponent is
\[
\gamma=\frac12+\frac d2\left(\frac1p-\frac1q\right).
\]
Absolute time integration near \(\tau=0\) is possible from this kernel bound exactly when
\[
\frac1p-\frac1q<\frac1d.
\]
Equality is the logarithmic endpoint; reversing the inequality produces a power divergence. This criterion is a property of the heat-kernel majorant, not a necessary condition for every estimate exploiting cancellation or the full PDE.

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

## 4. Scale-by-scale form of the endpoint failure

The endpoint defect is not merely a loose integral test. On each dyadic time shell
\[
I_k=[2^{-(k+1)}T,2^{-k}T],
\]
one has
\[
\int_{I_k}\frac{d\tau}{\tau}=\log 2.
\]
Thus every logarithmic time scale contributes the same amount. Summing over \(N\) shells gives \(N\log 2\), so no scale-independent bound follows from a uniform-in-time source norm. This is the precise obstruction to closing the endpoint by absolute-value Duhamel integration.

A sufficient *additional* temporal gain would be a bound of the form
\[
\|\xi(t-\tau)^2\|_{L^{5/2,1}}\le M\tau^\alpha,\qquad \alpha>0,
\]
near the evaluation time. Then the scalar kernel majorant is integrable:
\[
\int_0^T \tau^{-1}\,M\tau^\alpha\,d\tau
=\frac{M T^\alpha}{\alpha}.
\]
This is only a conditional sufficient condition. The Navier–Stokes evolution does not automatically provide this vanishing estimate; deriving it from the coupled transport-diffusion system is the unresolved step.

## 5. Next decisive research question

Find the weakest scale-compatible hypothesis on \(\xi\) and the coupled transport field \(V\) that upgrades the endpoint \((t-s)^{-1}\) estimate to an integrable time bound, or prove that the required cancellation is unavailable for a candidate concentration profile.

This is a precise obstruction at the critical bridge between swirl control and radial-strain control. It is not evidence that the obstruction can be saturated by a Navier--Stokes solution.
