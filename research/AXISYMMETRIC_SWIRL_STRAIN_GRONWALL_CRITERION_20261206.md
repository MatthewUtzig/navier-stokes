# Axisymmetric swirl quotient: exact strain-controlled maximum principle

**Date:** 2026-12-06  
**Status:** conditional a priori estimate for smooth axisymmetric solutions; not a global regularity or blow-up theorem.

## 1. Exact scalar equation

For an axisymmetric incompressible velocity with swirl, write
\[
\xi(r,z,t)=\frac{u^\theta(r,z,t)}r,\qquad a(r,z,t)=\frac{u^r(r,z,t)}r.
\]
The angular momentum equation gives
\[
(\partial_t+u^r\partial_r+u^z\partial_z)\xi+2a\xi
=\nu(\partial_{rr}+3r^{-1}\partial_r+\partial_{zz})\xi.
\tag{1}
\]
Lift radially to \(x'\in\mathbb R^4\), with \(r=|x'|\), and set
\[
V(x',z,t)=\big(a(r,z,t)x',u^z(r,z,t)\big).
\]
Then (1) is the five-dimensional non-divergence equation
\[
\partial_t\xi+V\cdot\nabla_5\xi+2a\xi=\nu\Delta_5\xi.
\tag{2}
\]
The same equation has conservative form \(\partial_t\xi+\operatorname{div}_5(V\xi)=\nu\Delta_5\xi\), because \(\operatorname{div}_5V=2a\).

## 2. Maximum-principle estimate

Assume on \([0,T)\) that the solution is smooth, \(a^-:=\max\{-a,0\}\in L^1_tL^\infty_x\), and the lifted scalar has sufficient decay (or a standard bounded-domain exhaustion permits the maximum principle without a boundary contribution). Then
\[
\boxed{\quad
\|\xi(t)\|_{L^\infty(\mathbb R^5)}
\le \|\xi(0)\|_{L^\infty(\mathbb R^5)}
\exp\!\left(2\int_0^t\|a^-(s)\|_{L^\infty}\,ds\right).
\quad}
\tag{3}
\]

**Proof.** Let \(M(t)=\|\xi(t)\|_\infty\). At a positive spatial maximum of \(\xi\), the transport term vanishes and \(\Delta_5\xi\le0\), so (2) gives \(D^+M\le2\|a^-\|_\infty M\). Apply the same argument to \(-\xi\) to control the absolute maximum. Gronwall yields (3). For non-attained suprema, apply the argument to standard coercive penalizations on expanding balls and pass to the limit under the stated decay/boundedness assumptions. No sign condition on \(a\) is assumed.

## 3. Interpretation as a necessary amplification gate

The only positive contribution to the pointwise growth of \(|\xi|\) is negative radial strain \(a=u^r/r<0\). In particular, if
\[
\int_0^T\left\|\left(\frac{u^r}{r}\right)^-(s)\right\|_\infty ds<\infty,
\]
then the swirl quotient remains bounded through \(T\). Any scenario in which \(\|u^\theta/r\|_\infty\) diverges at a finite time must therefore have non-integrable negative radial strain, subject to the smoothness and maximum-principle hypotheses above.

This is a diagnostic, not a blow-up criterion for the full velocity: bounded \(u^\theta/r\) alone does not control the meridional vorticity or all derivatives. Nor does (3) show that the required negative strain can be generated dynamically. The unresolved feedback question is whether the meridional subsystem can sustain enough compression to make the time integral diverge while respecting the full Navier–Stokes energy and pressure constraints.

## 4. Relation to the five-dimensional energy identity

The conservative lift also gives
\[
\frac12\frac d{dt}\|\xi\|_2^2+\nu\|\nabla_5\xi\|_2^2
=-\int_{\mathbb R^5}a\,\xi^2\,dX.
\]
Thus the same negative-strain region is the source of both pointwise amplification in (3) and positive production in the lifted \(L^2\) balance. The two estimates are complementary: (3) depends on the time-integrated spatial supremum of negative strain, whereas the energy identity weights strain by \(\xi^2\).

**Conclusion.** The axisymmetric swirl quotient has an exact strain-controlled maximum principle. It isolates a necessary mechanism for unbounded swirl quotient: non-integrable negative radial strain. Closing or excluding that strain scenario remains a separate, genuinely nonlinear problem.
