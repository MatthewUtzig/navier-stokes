# DSS-to-BKM regularity-norm hierarchy: Sobolev family and Besov endpoint

**Date:** 2026-12-05
**Status:** conditional functional-analytic improvement; exact exponent checker supplied.
**Parent result:** \`DSS_GLOBAL_H1_TRACKING_TO_BKM_TRANSFER.md\`.

## 1. Conditional input

Let \(u\) be a smooth, divergence-free solution of the **unforced** three-dimensional Navier--Stokes equations on \([t_0,T)\). Let
\[
J_\delta=[T-4\delta,T-\delta],\qquad |J_\delta|=3\delta,
\]
and suppose a verified DSS tracking argument supplies a fixed \(b_0>0\) such that, for every sufficiently small \(\delta>0\),
\[
\boxed{\int_{J_\delta}\|\omega(t)\|_{L^\infty(\mathbb R^3)}\,dt\ge b_0.}\tag{1}
\]
The preceding global-\(\dot H^1\)-tracking-to-BKM proposition gives (1) whenever each late similarity-time slab contains at least one complete profile period and the profile's local vorticity mass and tracking-error budget are certified.

This note takes (1) as its sole blow-up-specific input. It does not construct the profile, certify its mass, or prove the tracking estimate.

For the unforced energy inequality,
\[
D_\delta:=\int_{J_\delta}\|\nabla u(t)\|_2^2\,dt
\le D_0:=\frac{\|u_0\|_2^2}{2\nu}.
\tag{2}
\]

## 2. A whole Sobolev hierarchy

For every \(s>5/2\), define
\[
\theta_s=\frac{3}{2(s-1)}\in(0,1).
\]
The three-dimensional Fourier-splitting/Gagliardo--Nirenberg inequality gives
\[
\|\omega\|_\infty
\le C_s\|\omega\|_2^{1-\theta_s}
              \|\omega\|_{\dot H^{s-1}}^{\theta_s}.
\tag{3}
\]
For divergence-free \(u\), Plancherel gives
\[
\|\omega\|_2=\|\nabla u\|_2,\qquad
\|\omega\|_{\dot H^{s-1}}\le \|u\|_{\dot H^s}.
\]
Thus, with \(M_s(\delta)=\sup_{t\in J_\delta}\|u(t)\|_{\dot H^s}\),
\[
b_0\le C_s M_s(\delta)^{\theta_s}
       \int_{J_\delta}\|\nabla u(t)\|_2^{1-\theta_s}\,dt.
\]
Hölder in time and (2) imply
\[
\int_{J_\delta}\|\nabla u\|_2^{1-\theta_s}\,dt
\le D_0^{(1-\theta_s)/2}
     (3\delta)^{(1+\theta_s)/2}.
\]
Consequently
\[
\boxed{
M_s(\delta)\ge
C_s^{-1/\theta_s} b_0^{1/\theta_s}
D_0^{-(1-\theta_s)/(2\theta_s)}
(3\delta)^{-(1+\theta_s)/(2\theta_s)}.
}\tag{4}
\]
The exponents simplify exactly to
\[
\frac{1}{\theta_s}=\frac{2(s-1)}{3},\qquad
\frac{1-\theta_s}{2\theta_s}=\frac{2s-5}{6},\qquad
\frac{1+\theta_s}{2\theta_s}=\frac{2s+1}{6}.
\]
For fixed \(u_0,\nu,b_0\), this yields
\[
\boxed{
\sup_{t\in J_\delta}\|u(t)\|_{\dot H^s}
\gtrsim \delta^{-(2s+1)/6},\qquad s>5/2.
}\tag{5}
\]
The implicit constant depends on \(s,\nu,\|u_0\|_2,b_0\) and the Fourier convention, but not on \(\delta\).

### Explicit Fourier-splitting constant

With the unitary Fourier transform, put \(r=s-1\) and \(\theta=3/(2r)\). Splitting \(\|\widehat\omega\|_1\) at frequency radius \(R\) gives
\[
\int_{|\xi|\le R}|\widehat\omega|
\le \left(\frac{4\pi}{3}\right)^{1/2}R^{3/2}\|\omega\|_2,
\]
\[
\int_{|\xi|>R}|\widehat\omega|
\le \left(\frac{4\pi}{2r-3}\right)^{1/2}
R^{(3-2r)/2}\|\omega\|_{\dot H^r}.
\]
Balancing the two terms yields the valid choice
\[
C_s=
2(2\pi)^{-3/2}
\left(\frac{4\pi}{3}\right)^{(1-\theta)/2}
\left(\frac{4\pi}{2s-5}\right)^{\theta/2}.
\tag{6}
\]
Any independently certified upper bound for this constant may be substituted in (4). The checker below validates exponent algebra, not floating-point evaluations of (6).

## 3. Endpoint Besov estimate

The Sobolev interpolation above requires \(s>5/2\). At the endpoint, use the Littlewood--Paley embedding
\[
\dot B^{3/2}_{2,1}(\mathbb R^3)\hookrightarrow L^\infty(\mathbb R^3).
\]
Since curl is a first-order Fourier multiplier,
\[
\|\omega\|_\infty
\le C_B\|\omega\|_{\dot B^{3/2}_{2,1}}
\le C_B\|u\|_{\dot B^{5/2}_{2,1}},
\tag{7}
\]
for a constant \(C_B\) fixed by the dyadic partition. Define
\[
M_B(\delta)=\sup_{t\in J_\delta}
\|u(t)\|_{\dot B^{5/2}_{2,1}}.
\]
Combining (1) and (7) gives the endpoint estimate
\[
\boxed{
M_B(\delta)\ge \frac{b_0}{3C_B\delta}.
}\tag{8}
\]
This is the endpoint of the \(L^\infty\)-embedding route; \(\dot B^{5/2}_{2,1}\) is **not** the scale-critical Navier--Stokes velocity space. The scale-critical velocity Besov index is \(1/2\). Equation (8) is a lower bound on a stronger regularity norm that controls the BKM integrand.

## 4. Checks and special cases

At \(s=8/3\),
\[
\theta=9/10,\quad
\frac{1-\theta}{2\theta}=1/18,\quad
\frac{1+\theta}{2\theta}=19/18.
\]
Raising (4) to the eighteenth power recovers the previously recorded estimate
\[
M_{8/3}^{18}\ge
\frac{b_0^{20}}{C_{8/3}^{20}D_0(3\delta)^{19}}.
\]
At \(s=3\), the time exponent is \(7/6\); as \(s\downarrow5/2\), it decreases to \(1\), matching the Besov endpoint rate.

The exponents also pass the Navier--Stokes scaling check. Under \(u_\lambda(t,x)=\lambda u(\lambda^2t,\lambda x)\), \(D_0\) scales like \(\lambda^{-1}\), \(\delta\) like \(\lambda^{-2}\), and the right side of (4) scales like \(\lambda^{s-1/2}\), exactly the scaling of \(\|u\|_{\dot H^s}\). The Besov bound (8) scales like \(\lambda^2\), exactly the scaling of \(\|u\|_{\dot B^{5/2}_{2,1}}\).

## 5. Logical scope and remaining gates

This is a conditional consequence of the BKM slab lower bound (1). It does not prove that (1) holds for an actual Navier--Stokes solution. That still requires:

1. An exact nonzero DSS profile with the required decay and recurrence.
2. A positive local vorticity-mass lower bound on each profile period.
3. A global \(\dot H^1\) tracking estimate strong enough to transfer that mass to the physical solution.
4. A certified period bound ensuring each \(J_\delta\) contains a complete period.
5. A valid smooth finite-energy reconstruction from admissible initial data.
6. Exactly zero external forcing.

The result strengthens the previous \(s=8/3\) corollary into a full \(s>5/2\) family and supplies the Besov endpoint. It is a regularity-norm blow-up consequence, not a profile construction, certificate verification, or unconditional blow-up theorem.
