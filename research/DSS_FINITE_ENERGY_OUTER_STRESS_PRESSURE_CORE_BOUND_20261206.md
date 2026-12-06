# Finite-energy exterior-stress pressure bound for a localized DSS core

**Date:** 2026-12-06
**Task:** NS-07-S1
**Classification:** R1 conditional analytic lemma; no profile or physical solution is constructed.

## 1. Purpose and hypotheses

A positive \(1/r\) DSS trace cannot itself be the finite-energy physical solution. A localized-core construction instead has a finite-energy exterior. The exterior velocity may have no pointwise decay estimate, but the global energy bound still controls its quadratic stress in \(L^1\).

Work in \(\mathbb R^3\). Let \(u(t)\) be divergence-free and suppose
\[
\sup_{t<T}\|u(t)\|_2^2\le E_0<\infty.
\]
Fix a physical radius \(R>0\) and split the stress, not the velocity:
\[
F^{\rm out}_{ij}(t,y)
=\mathbf1_{\{|y|\ge R\}}u_i(t,y)u_j(t,y).
\]
Then
\[
\|F^{\rm out}(t)\|_{L^1_F}
=\int_{|y|\ge R}|u(t,y)|^2\,dy\le E_0,
\]
where \(L^1_F\) uses the matrix Frobenius norm.

Let \(G(z)=(4\pi|z|)^{-1}\), so \(-\Delta G=\delta_0\). Under the canonical whole-space pressure normalization for
\[
-\Delta p=\partial_i\partial_j(u_i u_j),
\]
define the exterior pressure in \(|x|<R\) by
\[
p_{\rm out}(t,x)
=\int_{|y|\ge R}\partial_i\partial_jG(x-y)
\,u_i(t,y)u_j(t,y)\,dy.
\]
The integral and all its \(x\)-derivatives are absolutely convergent on compact subsets of \(B_R\), since the source is separated from \(x\) and the stress is in \(L^1\). There is no singular-integral or delta contribution in this interior region. The exterior pressure is harmonic in \(B_R\). An additive function of time is immaterial; the displayed formula fixes the canonical representative.

## 2. Exact rank-one kernel contractions

Write \(z=rn\), \(|n|=1\). Direct differentiation gives
\[
D^2G(z)[v,v]
=\frac{3(n\cdot v)^2-|v|^2}{4\pi r^3},
\]
and, with the third derivative contracted in its last two indices,
\[
D^3G(z)[v,v]
=\frac{6(n\cdot v)v+
(3|v|^2-15(n\cdot v)^2)n}{4\pi r^4}.
\]
For \(v\ne0\), set \(a=(n\cdot v)^2/|v|^2\in[0,1]\). The pressure angular factor obeys
\[
|3a-1|\le2.
\]
The squared gradient angular factor is
\[
\frac{16\pi^2r^8}{|v|^4}|D^3G(z)[v,v]|^2
=9-18a+45a^2.
\]
The exact factorization
\[
36-(9-18a+45a^2)=9(1-a)(5a+3)\ge0
\]
shows that its maximum is \(36\), attained at \(a=1\). Thus the sharp rank-one bounds are
\[
|D^2G(z)[v,v]|
\le\frac{|v|^2}{2\pi r^3},
\qquad
|D^3G(z)[v,v]|
\le\frac{3|v|^2}{2\pi r^4}.
\tag{2.1}
\]
The constants are sharp at the kernel level when \(v\) is parallel to \(z\). This uses the rank-one Navier–Stokes stress \(v\otimes v\), rather than a general matrix-valued stress.

## 3. Interior pressure and pressure-gradient bounds

For \(|x|\le\rho<R\) and \(|y|\ge R\),
\[
|x-y|\ge R-\rho.
\]
Apply (2.1) pointwise with \(v=u(t,y)\), then integrate the exterior stress:
\[
\boxed{
\sup_{|x|\le\rho}|p_{\rm out}(t,x)|
\le \frac{E_0}{2\pi(R-\rho)^3},
\qquad
\sup_{|x|\le\rho}|\nabla p_{\rm out}(t,x)|
\le \frac{3E_0}{2\pi(R-\rho)^4}.
}
\tag{3.1}
\]
In particular, on the half-radius core,
\[
\boxed{
\|p_{\rm out}(t)\|_{L^\infty(B_{R/2})}
\le\frac{4E_0}{\pi R^3},
\qquad
\|\nabla p_{\rm out}(t)\|_{L^\infty(B_{R/2})}
\le\frac{24E_0}{\pi R^4}.
}
\tag{3.2}
\]
These estimates are uniform in time under the energy bound. They require no pointwise velocity tail, no derivative bound on the exterior velocity, and no Bogovskii estimate. The pressure-value bound is for the canonical Newtonian representative; the gradient bound is gauge-independent.

## 4. Pressure-flux estimate in the local energy identity

Let \(\phi(t,\cdot)\in W^{1,\infty}_c(B_{R/2})\). Since \(\nabla\cdot u=0\),
\[
\int p_{\rm out}\,u\cdot\nabla\phi\,dx
=-\int \phi\,u\cdot\nabla p_{\rm out}\,dx.
\]
The constant part of the harmonic pressure therefore drops out. By Cauchy–Schwarz and (3.2),
\[
\begin{aligned}
\left|\int p_{\rm out}\,u\cdot\nabla\phi\,dx\right|
&\le \|\phi\|_\infty
\|\nabla p_{\rm out}\|_{L^\infty(B_{R/2})}
|B_{R/2}|^{1/2}\|u\|_2\\
&\le \frac{24E_0}{\pi R^4}\,
\|\phi\|_\infty
\left(\frac{\pi R^3}{6}\right)^{1/2}E_0^{1/2}.
\end{aligned}
\]
Consequently,
\[
\boxed{
\left|\int p_{\rm out}\,u\cdot\nabla\phi\,dx\right|
\le 4\sqrt{\frac6\pi}\,
\|\phi\|_\infty E_0^{3/2}R^{-5/2}.
}
\tag{4.1}
\]
The same estimate can be integrated over a time interval by integrating its right-hand side. This controls the exterior-pressure part of the local energy flux; it does not control the convective or viscous fluxes.

## 5. Similarity-variable consequence

Let \(\tau=T-t\), \(x=\sqrt{\tau}\,y\), and use the Navier–Stokes scaling
\[
u(t,x)=\tau^{-1/2}U(s,y),\qquad
p(t,x)=\tau^{-1}q(s,y).
\]
Define \(q_{\rm out}(s,y)=\tau p_{\rm out}(t,\sqrt{\tau}y)\). If
\(\sqrt{\tau}\rho\le R/2\), (3.2) and the chain rule give
\[
\boxed{
\|q_{\rm out}(s)\|_{L^\infty(B_\rho)}
\le\frac{4E_0}{\pi R^3}\tau,
\qquad
\|\nabla_yq_{\rm out}(s)\|_{L^\infty(B_\rho)}
\le\frac{24E_0}{\pi R^4}\tau^{3/2}.
}
\tag{5.1}
\]
Thus a fixed-physical-radius finite-energy exterior contributes a pressure gradient that vanishes like \((T-t)^{3/2}\) in every fixed similarity core. This is a forcing estimate for the pressure component only.

## 6. Relation to existing cutoff estimates

- BOGOVSKII_CUTOFF_NONLOCAL_PRESSURE_TAIL_20261205.md assumes a pointwise \(A/r\) profile bound and an \(L^2\)-sized annular divergence correction. It obtains pressure and gradient errors of orders \(R^{-2}\) and \(R^{-3}\).
- DSS_FIXED_CUTOFF_PRESSURE_GRADIENT_L2_20261205.md uses profile and derivative-tail bounds to obtain a global \(L^2\) pressure-gradient estimate and a pointwise interior estimate of order \(R^{-3}\).
- The present estimate instead applies to the actual finite-energy exterior stress. It uses only \(\sup_t\|u(t)\|_2^2\le E_0\) and source separation, yielding the physical interior gradient bound \(O(E_0R^{-4})\) and the local pressure-flux bound \(O(E_0^{3/2}R^{-5/2})\).

These estimates are complementary. If the exterior annular energy itself grows like \(R\), (3.1) gives \(O(R^{-3})\), consistent with the inverse-radius cutoff estimates. The \(R^{-4}\) gain applies when the exterior stress has a radius-independent total-energy bound.

## 7. Remaining obligations and non-claims

This lemma does **not** construct a localized DSS core or an exact outer solution. It does not control:
1. the time derivative of a moving cutoff or Bogovskii correction;
2. the convective and viscous cutoff commutators;
3. the nonlinear interaction across the transition annulus;
4. the inner pressure generated by the core;
5. stable-manifold persistence or profile-to-solution tracking;
6. smooth finite-energy initial-data reconstruction.

The next step is to combine (4.1) with independent estimates for those terms in one uniform-in-time local energy or stability norm. The result is an R1 pressure sublemma for NS-07-S1, not a finite-time blow-up theorem.

## 8. Reproduction

Run:

    python3 -B research/check_dss_finite_energy_outer_pressure_tail.py

The checker verifies the exact angular factorization, sharp endpoint constants, half-radius separation factors, and the algebraic coefficient in (4.1). The kernel differentiation, pressure representation, integration by parts, and PDE hypotheses are established analytically above; finite tests are not a substitute for those arguments.
