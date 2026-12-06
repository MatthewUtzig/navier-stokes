# Critical scaling of the axisymmetric swirl strain gate

**Date:** 2026-12-06  
**Status:** exact scaling lemma; conditional consequence for smooth axisymmetric solutions, not a blow-up theorem.

Let \(a=u^r/r\) and \(a^-=\max\{-a,0\}\). The swirl-quotient maximum principle gives
\[
\|\xi(t)\|_\infty\leq \|\xi(0)\|_\infty
\exp\!\left(2\int_0^t\|a^-(s)\|_\infty\,ds\right).
\]

Under Navier--Stokes scaling
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),
\qquad p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t),
\]
the radial component obeys \(u_\lambda^r(r,z,t)=\lambda u^r(\lambda r,\lambda z,\lambda^2t)\). Hence
\[
a_\lambda(r,z,t)=\frac{u_\lambda^r(r,z,t)}r
=\lambda^2 a(\lambda r,\lambda z,\lambda^2t),
\]
and therefore
\[
\|a_\lambda^-(t)\|_\infty
=\lambda^2\|a^-(\lambda^2t)\|_\infty.
\]
For every \(\lambda>0\), with the correspondingly rescaled interval,
\[
\int_0^{T/\lambda^2}\|a_\lambda^-(t)\|_\infty\,dt
=\int_0^T\|a^-(s)\|_\infty\,ds.
\]

Thus the strain budget controlling the swirl quotient is exactly scale invariant. Energy-class bounds alone cannot produce a smallness factor in this quantity by parabolic rescaling. A closure must use additional information (for example, a meridional strain estimate, pressure structure, or a vorticity alignment mechanism), not dimensional analysis alone.

This is a necessary amplification gate for divergence of \(\|u^\theta/r\|_\infty\) under the hypotheses of the maximum-principle lemma. It is not sufficient for blow-up of the full velocity or its derivatives.
