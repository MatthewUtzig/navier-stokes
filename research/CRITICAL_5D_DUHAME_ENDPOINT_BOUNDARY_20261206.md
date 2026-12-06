# Critical 5D Duhamel endpoint: exact heat exponent and proof boundary

Date: 2026-12-06 UTC  
Status: exact scaling/semigroup obstruction. This is not a blow-up theorem and does not establish that the endpoint is saturated by a Navier–Stokes trajectory.

## 1. Coupled axisymmetric lift

For the standard axisymmetric swirl variables, set
\[
\xi=u^\theta/r,\qquad \eta=\omega^\theta/r,
\]
and use the five-dimensional meridional lift. In the lifted equation the source includes
\[
\partial_t\eta+V\cdot\nabla_5\eta
=\nu\Delta_5\eta+\partial_z(\xi^2).
\]
A natural critical bridge is the order-one potential estimate
\[
\|\nabla(-\Delta_5)^{-1}\eta\|_{L^\infty}
\lesssim \|\eta\|_{L^{5,1}},
\]
so a time-integrated $L^{5,1}$ estimate would control the corresponding time-integrated strain coefficient.

## 2. Exact heat-semigroup exponent

For $1\le p\le q\le\infty$,
\[
\|\nabla e^{\nu\tau\Delta_d}f\|_{L^q}
\lesssim (\nu\tau)^{-\gamma}\|f\|_{L^p},
\qquad
\gamma=\frac12+\frac d2\left(\frac1p-\frac1q\right).
\]
For the scale-matched pair in dimension five, $p=5/2$, $q=5$,
\[
\gamma=\frac12+\frac52\left(\frac25-\frac15\right)=1.
\]
The Lorentz refinement has the same time exponent:
\[
\|\nabla e^{\nu\tau\Delta_5}f\|_{L^{5,1}}
\lesssim (\nu\tau)^{-1}\|f\|_{L^{5/2,1}}.
\]
Consequently, the absolute-value Duhamel estimate for $\partial_z(\xi^2)$ contains
\[
\int_0^t(t-s)^{-1}\|\xi(s)^2\|_{L^{5/2,1}}\,ds.
\]
A mere $L_t^\infty L_x^{5/2,1}$ bound does not make this time integral finite.

## 3. Sharp boundary of this particular argument

For the same source exponent $p=5/2$:
- target $q=4$ gives $\gamma=7/8<1$, locally integrable in time;
- target $q=5$ gives $\gamma=1$, logarithmic endpoint divergence;
- target $q=6$ gives $\gamma=13/12>1$, a stronger nonintegrable singularity.

This identifies the exact boundary of the free-heat, absolute-value Duhamel route. It does not prove that the desired $L_t^1L_x^{5,1}$ estimate is false. The equation may provide cancellation, time regularity, frequency localization, or coupled transport-diffusion structure that the scalar heat estimate discards.

## 4. Required next lemma

Any repair must exhibit a quantitative gain that is valid along the same Navier–Stokes trajectory. Candidate routes are:
1. a cancellation estimate for $\partial_z(\xi^2)$ that gains a positive time power;
2. a parabolic maximal-regularity estimate with explicitly stated mixed-norm hypotheses;
3. a frequency-localized commutator estimate whose dyadic sum converges at the endpoint;
4. a coupled estimate retaining transport, pressure, and boundary fluxes.

The estimate must be proved with all hypotheses and cannot be inferred from formal cancellation in a truncated model.

## 5. Research classification

This is an exact scaling obstruction to one proposed proof route, not evidence that the obstruction is attained by a solution. It neither proves nor disproves finite-time blow-up. Its value is to prevent repeated use of a nonintegrable endpoint estimate as if it closed the strain-control gap.
