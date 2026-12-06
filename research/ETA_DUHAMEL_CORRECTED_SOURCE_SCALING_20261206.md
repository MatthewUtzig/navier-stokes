# Corrected 5D swirl-to-vorticity Duhamel scaling audit

Date: 2026-12-06 UTC

Status: exact exponent audit for the free heat-semigroup step. This corrects the source exponent used in the earlier endpoint note. It is an obstruction to a particular estimate, not a blow-up result.

## 1. Equation and spaces

For the axisymmetric 5D lift, write
\[
(\partial_t+V\cdot\nabla_5-\nu\Delta_5)\eta
=\partial_z(\xi^2),\qquad \operatorname{div}_5 V=2a.
\]
The target under investigation is
\[
\eta\in L^1_t L^{5,1}_X,
\]
which would control the time integral of the order-one potential coefficient
\(a=-\partial_z\Delta_5^{-1}\eta\), subject to the usual potential-theoretic hypotheses.

The lifted Navier--Stokes scaling is
\[
\xi_\lambda(X,t)=\lambda^2\xi(\lambda X,\lambda^2t),
\quad
\eta_\lambda(X,t)=\lambda^3\eta(\lambda X,\lambda^2t).
\]
Thus the scale-critical spatial exponent for \(\xi\) in 5D is \(L^{5/2}\), not \(L^5\). Consequently \(\xi^2\) is critical in \(L^{5/4}\).

## 2. Heat derivative exponent

In dimension five,
\[
\|\nabla e^{\nu\tau\Delta_5}f\|_{L^q}
\lesssim (\nu\tau)^{-\gamma}\|f\|_{L^p},
\qquad
\gamma=\frac12+\frac52\left(\frac1p-\frac1q\right).
\]
For \(q=5\) and \(f=\xi^2\in L^{s/2}\), this becomes
\[
\gamma(s)=\frac12+\frac52\left(\frac2s-\frac15\right)
=\frac5s.
\]
In particular:

| Assumed spatial class for \(\xi\) | Source class for \(\xi^2\) | Heat exponent |
|---|---|---:|
| \(L^{10/3}\) (energy-Sobolev) | \(L^{5/3}\) | \(3/2\) |
| \(L^{5/2}\) (scaling-critical) | \(L^{5/4}\) | \(2\) |
| \(L^5\) (stronger integrability) | \(L^{5/2}\) | \(1\) |
| \(L^s,\ s>5\) | \(L^{s/2}\) | \(<1\) |

The endpoint note's calculation with source \(L^{5/2}\) and target \(L^5\) correctly gives exponent 1 for that pair, but it must not be described as the scale-critical pair for \(\xi\). The energy estimate supplies only \(\xi\in L^2_tL^{10/3,2}_X\), hence \(\xi^2\in L^1_tL^{5/3,1}_X\), which gives exponent \(3/2\).

## 3. Consequence for absolute Duhamel integration

For a source \(F=\xi^2\), the free heat estimate yields
\[
\|\nabla e^{\nu(t-s)\Delta_5}F(s)\|_{L^{5,1}}
\lesssim (\nu(t-s))^{-\gamma}\|F(s)\|_{L^{p,1}}.
\]
The time kernel is locally integrable at \(s=t\) only when \(\gamma<1\), i.e. only when the assumed spatial exponent for \(\xi\) satisfies \(s>5\). At \(s=5\) there is logarithmic divergence; for the energy class \(s=10/3\), the kernel behaves like \((t-s)^{-3/2}\), which is more singular.

When \(\gamma<1\), Tonelli gives the finite-horizon estimate
\[
\int_0^T\!\int_0^t (\nu(t-s))^{-\gamma}\|F(s)\|\,ds\,dt
\le \frac{\nu^{-\gamma}T^{1-\gamma}}{1-\gamma}
\|F\|_{L^1_t}.
\]
This estimate is only for the free heat semigroup and the stated source norm. It does not handle the meridional drift, pressure, or coupled nonlinear feedback.

## 4. What is established

1. The heat exponent is an exact consequence of parabolic scaling and standard heat-kernel smoothing.
2. The energy-Sobolev class \(\xi\in L^2_tL^{10/3,2}_X\) produces a source in \(L^1_tL^{5/3,1}_X\).
3. The direct absolute-value Duhamel estimate into \(L^1_tL^{5,1}_X\) is not integrable at the time diagonal for that energy class.
4. Even the scale-critical spatial class \(\xi\in L^{5/2}\) is farther from this direct target: its heat exponent is 2.

This does not show that the desired estimate is false along Navier--Stokes trajectories. A repair could use cancellation in \(\partial_z(\xi^2)\), time-frequency structure, commutators with the drift, or a different coupled norm. Such a repair must be proved for the actual unforced equations with all pressure and boundary terms retained.

## 5. Next falsifiable research question

Can the special derivative structure \(\partial_z(\xi^2)\), together with the coupled 5D transport field, yield a bound into \(L^1_tL^{5,1}_X\) that beats the free heat exponent without assuming the unavailable \(\xi\in L^2_tL^s_X\) regularity for \(s>5\)?

A proposed answer must include either a rigorous bilinear estimate with explicit hypotheses and constants, or an explicit counterexample to that estimate. Numerical growth alone is not evidence.

## 6. Claim boundary

No singular solution, finite-time blow-up, or global regularity theorem is established here.
