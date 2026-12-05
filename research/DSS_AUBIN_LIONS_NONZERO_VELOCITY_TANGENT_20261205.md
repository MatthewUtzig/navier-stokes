# Aubin–Lions extraction of a nonzero DSS velocity tangent from positive radial trace

**Date:** 2026-12-05

**Status:** conditional compactness theorem; no profile-existence or blow-up theorem is claimed.

**Purpose:** replace a pointwise-in-time (1/5)-Hölder modulus and local-uniform Arzelà–Ascoli extraction by an Aubin–Lions argument. The weaker strong-(L^2_{mathrm{loc}}) limit is enough to preserve the positive radial trace, and the uniform (L^infty) envelope upgrades it to strong (L^3_{mathrm{loc}}).

## 1. Hypotheses and inputs

Let (W(s,y)) be a smooth divergence-free solution of the unforced backward profile equation
[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\nu\Delta W,
\qquad \nabla\cdot W=0,
]
with relative period (P>0) and orthogonal rotation (Q\in SO(3)):
[
W(s+P,y)=QW(s,Q^{-1}y).
]

Assume the uniform first-order tails
[
|W(s,y)|\le C_0(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C_1(1+|y|)^{-2}.
]
Use the canonical pressure and the uniform local (H^{-1}) estimate for similarity-time derivatives established in
[DSS_LOG_ANNULAR_HMINUS1_TIME_DERIVATIVE_20261205.md](DSS_LOG_ANNULAR_HMINUS1_TIME_DERIVATIVE_20261205.md).

Define the period-averaged radial trace
[
S(R)=\int_0^P\int_{\partial B_R}|W(s,y)|^2\,dS\,ds.
]
Assume the critical-tail radial energy-flux identity in
[CRITICAL_TAIL_ENERGY_FLUX_IDENTITY.md](CRITICAL_TAIL_ENERGY_FLUX_IDENTITY.md), so that
[
L=\lim_{R\to\infty}\frac{1}{R}
\int_0^P\int_{B_R}|W|^2\,dy\,ds>0.
]
Its shell-averaged consequence gives, for every sufficiently large (R), at least one (r\in[R,2R]) with
[
S(r)\ge \frac L2.
]
This is a sequence-of-radii lower bound; no pointwise-in-radius lower bound is assumed.

## 2. Extend one good radius to a fixed log-annulus

Set
[
Z(s,\rho,\theta)=e^\rho W(s,e^\rho\theta),
\qquad \rho=\log r,\quad \theta\in\mathbb S^2.
]
The first-order tails imply a uniform bound
[
|Z|+|\partial_\rho Z|+|\nabla_{\mathbb S^2}Z|\le M.
]
Moreover,
[
S(e^\rho)=\int_0^P\int_{\mathbb S^2}|Z(s,\rho,\theta)|^2\,d\theta\,ds.
]
Consequently (\rho\mapsto S(e^\rho)) is Lipschitz, with
[
\left|\frac{d}{d\rho}S(e^\rho)\right|
\le 2\int_0^P\int_{\mathbb S^2}|Z|\,|\partial_\rho Z|
\le 8\pi P M^2=:C_S.
]
Choose a sequence (\rho_n\to\infty) such that
(S(e^{\rho_n})\ge L/2), and set
[
\delta=\min\left\{1,\frac{L}{8C_S}\right\}>0.
]
Then
[
S(e^{\rho_n+\sigma})\ge \frac L4
\qquad (|\sigma|\le\delta).
]
Thus the positive trace is available on a fixed logarithmic annulus around each selected radius, even though the original energy-flux identity only supplies one good radius per dyadic shell.

