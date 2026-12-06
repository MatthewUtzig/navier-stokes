# DSS physical H1 growth versus accumulated viscous dissipation

**Date:** 2026-12-06
**Branch:** `research/dss-h1-dissipation-integrability-20261206`
**Status:** conditional similarity-scaling lemma; not a profile construction or blow-up theorem.

## 1. Question

A candidate backward self-similar profile can imply
\[
\|\nabla u(t)\|_2 \asymp (T-t)^{-1/4}.
\]
Does this contradict the Leray energy inequality, which controls the time integral of the squared gradient?

No. The rate is pointwise divergent but square-integrable in time.

## 2. Lower bound from an inverse-square profile-gradient tail

Set \(\tau=T-t\), \(y=x/\sqrt{\tau}\), and
\[
u(x,t)=\tau^{-1/2}U(y,s),\qquad s=-\log\tau.
\]
Then \(\nabla_xu=\tau^{-1}\nabla_yU\).

Assume on a fixed angular patch \(\Gamma\subset S^2\), of area \(m>0\),
\[
|\nabla_yU(y,s)|\ge b|y|^{-2}
\]
for \(R_0\le |y|\le R_1/\sqrt\tau\), uniformly for all sufficiently late times. Direct polar integration gives
\[
\|\nabla u(t)\|_2^2
\ge b^2m\left((R_0\sqrt\tau)^{-1}-R_1^{-1}\right).
\]
For \(0<\tau\le (R_1/(2R_0))^2\), this implies
\[
\|\nabla u(t)\|_2^2\ge \frac{b^2m}{2R_0}\tau^{-1/2}.
\]

## 3. The singular rate is integrable in time

For \(0<\varepsilon\le (R_1/(2R_0))^2\), integrate the lower rate:
\[
\int_{T-\varepsilon}^{T}\|\nabla u(t)\|_2^2\,dt
\ge \frac{b^2m}{2R_0}\int_0^\varepsilon\tau^{-1/2}\,d\tau
=\frac{b^2m}{R_0}\sqrt\varepsilon.
\]
The right side is finite and tends to zero as \(\varepsilon\downarrow0\). Thus this lower blow-up rate alone does not force infinite viscous dissipation.

If a matching upper estimate \(\|\nabla u(t)\|_2^2\le C(T-t)^{-1/2}\) also holds, then
\[
\int_{T-\varepsilon}^{T}\|\nabla u(t)\|_2^2\,dt
\le 2C\sqrt\varepsilon<\infty.
\]
So the two-sided rate \(\|\nabla u(t)\|_2\asymp(T-t)^{-1/4}\) is fully compatible with finite accumulated dissipation.

## 4. General exponent test

If \(\|\nabla u(t)\|_2\asymp (T-t)^{-\gamma}\), then the dissipation integral near \(T\) has the same convergence as
\[
\int_0^\varepsilon\tau^{-2\gamma}\,d\tau.
\]
It is finite exactly when \(\gamma<1/2\), logarithmically divergent at \(\gamma=1/2\), and power divergent when \(\gamma>1/2\).

The proposed \(\gamma=1/4\) is subcritical for this time-integrability test.

## 5. Mathematical consequence

This calculation removes a possible false objection: a physical H1 blow-up rate of order \((T-t)^{-1/4}\) is not ruled out by the global energy inequality's finite-dissipation requirement.

It does **not** establish a solution with this rate. A complete profile-to-solution argument still needs:

1. A verified profile satisfying the PDE and pressure equation.
2. Uniform lower and upper derivative-tail bounds on the expanding similarity annuli.
3. Divergence-free matching to a finite-energy exterior field.
4. Control of pressure, cutoff and nonlinear residuals.
5. A physical-solution tracking/stability theorem up to \(T\).

The upper rate additionally requires control of the similarity core and the exterior matching region; it does not follow from the annular lower bound.

## 6. Reproducibility

Run:

`python3 -B -W error research/check_dss_h1_dissipation_integrability.py`

The checker uses exact rational arithmetic for the exponent threshold and the integral of the proposed quarter-power rate. It checks scaling identities, not the Navier–Stokes PDE.
