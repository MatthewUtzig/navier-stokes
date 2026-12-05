# Log-periodic pressure dipole transfer law

**Date:** 2026-12-05  
**Status:** conditional exact l=1 pressure reduction  
**Depends on:** the log-radius cylinder equations and pressure normalization in the preceding research notes.

## 1. Setup

Assume a smooth whole-space divergence-free profile with canonical pressure
\[
\Delta q=-S,\qquad
S=\partial_iW_j\,\partial_jW_i
=\nabla\cdot N,\qquad
N=(W\cdot\nabla)W,
\]
and the log-radius far-field form
\[
W\sim r^{-1}F(\zeta,\theta),\qquad
q\sim r^{-2}Q(\zeta,\theta),\qquad
\zeta=\log r-\tfrac12s.
\]
Assume the differentiated remainder is strong enough to justify the boundary-flux limits and first-moment identities. Write
\[
F=f\theta+X,\qquad X\cdot\theta=0,\qquad
(\partial_\zeta+1)f+\operatorname{div}_{S^2}X=0.
\]
Use the whole-space Riesz/Newtonian pressure normalization, so no harmonic pressure addition is chosen independently of the full profile.

## 2. Cumulative first moment

For a fixed profile time, define
\[
M_k(R)=\int_{|y|<R}y_k S(y)\,dy.
\]
Since S=div N,
\[
M_k(R)=\int_{\partial B_R}y_kN\cdot n\,dS
-\int_{B_R}N_k\,dy.
\]
Also \(N_k=\partial_j(W_jW_k)\), hence
\[
\int_{B_R}N_k\,dy
=\int_{\partial B_R}W_k(W\cdot n)\,dS.
\]
At large radius, with rho=log R and zeta=rho-s/2, the boundary limits give
\[
M_k(\zeta)=
\int_{S^2}\left[\theta_k(N_F)_r-fF_k\right]d\omega,
\]
where
\[
N_F=f(-F+\partial_\zeta F)+D_XF.
\]
Its radial component is
\[
(N_F)_r=X\cdot\nabla_{S^2}f-|F|^2+f\,\partial_\zeta f.
\]
Using the leading divergence constraint and integration by parts on S2 gives
\[
\boxed{
M(\zeta)=
\int_{S^2}\left[-2fX+
\left(2f\,\partial_\zeta f-|F|^2\right)\theta
\right]d\omega.
}
\]
For a zeta-independent F, this reduces to the homogeneous-tail formula
\(M=-\int_{S^2}(2fX+|F|^2\theta)\,d\omega\).

Differentiating the cumulative moment with respect to rho (equivalently zeta in the limiting cylinder) yields
\[
\partial_\zeta M_k(\zeta)
=\int_{S^2}\theta_k S_F(\zeta,\theta)\,d\omega.
\]
Thus periodicity of M is exactly the mean degree-one source compatibility condition.

## 3. Degree-one pressure equation

The relation can be derived globally, not merely from the far-field approximation. At a fixed profile time, write the degree-one part of the full pressure as
\[
q_1(r,\theta)=r^{-2}b(\rho)\cdot\theta,\qquad \rho=\log r,
\]
and the degree-one source as
\[
S_1(r,\theta)=r^{-4}s(\rho)\cdot\theta.
\]
The exact radial Laplacian gives
\[
b''-3b'=-s.
\]
For the full cumulative moment
\[
M_k(\rho)=\int_{|y|<e^\rho}y_kS(y)\,dy,
\]
differentiation in rho yields
\[
M'(\rho)=\int_{S^2}\theta\,e^{4\rho}S(e^\rho\theta)\,d\omega
=\frac{4\pi}{3}s(\rho).
\]
Consequently,
\[
b''-3b'=-\frac{3}{4\pi}M'(\rho),
\qquad
b'-3b=-\frac{3}{4\pi}M(\rho)+C.
\]
For a globally smooth pressure at the origin, b=O(e^(3 rho)); smoothness of S gives M=O(e^(4 rho)). Hence b'-3b and M both tend to zero as rho tends to minus infinity, so C=0. The canonical Newtonian/Riesz normalization therefore gives the exact global relation
\[
\boxed{
b'-3b=-\frac{3}{4\pi}M(\rho).
}
\]
In the log-periodic far field, the boundary-flux formula in Section 2 makes M approach the periodic function M(zeta), and b approaches its unique periodic solution. Its homogeneous solution e^(3 zeta) is not periodic.

For Fourier frequency k_n=2 pi n/L,
\[
\boxed{
\widehat b_n=
\frac{3}{4\pi}\,
\frac{\widehat M_n}{3-i k_n}.
}
\]
In particular, the mean mode satisfies
\[
\boxed{\overline b=\frac{\overline M}{4\pi}.}
\]
The nonzero log-periodic pressure-dipole modes are a filtered version of the cumulative moment, with transfer function \(3/(3-i k_n)\).

## 4. Constant-tail limit and nonzero example

If F is independent of zeta, M is constant, so the transfer law reduces to
\[
b=\frac{M}{4\pi}.
\]
For the smooth divergence-free angular example
\[
\psi(\mu)=\mu+\tfrac12(3\mu^2-1),\quad
f=9\mu^2+2\mu-3,\quad
X=\nabla_{S^2}\psi,
\]
the exact angular integral gives M_z=-16 pi. Hence b_z=-4 and
\[
\Pi_1Q=-4\cos\theta.
\]
This recovers the nonzero dipole example from the homogeneous-tail audit.

## 5. Interpretation

The degree-one source compatibility and the degree-one pressure coefficient are different objects:
- the mean l=1 source must vanish for a periodic log-radius pressure;
- the cumulative first moment M can still have a nonzero mean;
- the mean pressure dipole is mean(M)/(4 pi);
- nonzero log-periodic modes of the pressure dipole are fixed by the transfer law above.

Thus one must not set the degree-one pressure mode to zero merely because the degree-one source projection has zero mean.

## 6. Scope and limitations

This is conditional on the existence of the log-radius far-field profile, differentiated remainders sufficient for the boundary-flux limits, global smoothness at the origin, and the canonical whole-space pressure normalization. The constant C in the integrated equation is fixed by the global pressure problem; it is zero under the stated smooth-origin Newtonian setup, but must be re-established if the candidate profile uses a different domain or pressure normalization.

The actual candidate profile must still be shown to satisfy these assumptions, and the resulting M(zeta) must be evaluated with rigorous enclosures. This is not a blow-up proof.
