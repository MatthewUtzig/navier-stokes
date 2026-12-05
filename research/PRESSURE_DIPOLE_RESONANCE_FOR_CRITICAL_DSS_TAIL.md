# No dipole resonance in the pressure tail of a critical DSS profile

**Date:** 2026-12-05  
**Status:** exact conditional pressure-compatibility lemma; not a profile-existence theorem.

## Purpose

A homogeneous velocity tail of degree \(-1\) produces a pressure Poisson source of
degree \(-4\). The corresponding homogeneous pressure ansatz has a resonance at
spherical harmonic degree one. This note proves that the resonant degree-one component
of the source vanishes identically for every divergence-free homogeneous degree-\(-1\)
velocity field.

Consequently, the leading pressure Poisson equation admits a pure \(r^{-2}\) angular
solution without a forced \(r^{-2}\log r\) dipole term. The degree-one harmonic pressure
coefficient remains free and is exactly the pressure mode associated with a Stokeslet
tail.

## Setup

Let
\[
V(y)=r^{-1}A(\theta),\qquad r=|y|,\quad \theta=y/r,
\]
be smooth on \(\mathbb R^3\setminus\{0\}\), homogeneous of degree \(-1\), and
divergence-free. Define
\[
h(y)=\partial_iV_j(y)\,\partial_jV_i(y)
=r^{-4}h_A(\theta).
\]
The pressure equation obtained by taking the divergence of incompressible
Navier–Stokes is
\[
-\Delta q=h.
\]

Because \(\nabla\cdot V=0\),
\[
\begin{aligned}
\partial_i\partial_j(V_iV_j)
&=\partial_i\big((\partial_jV_i)V_j\big)\\
&=(\partial_i\partial_jV_i)V_j
  +(\partial_jV_i)(\partial_iV_j)\\
&=\partial_iV_j\,\partial_jV_i.
\end{aligned}
\]
Thus
\[
h=\partial_i\partial_jT_{ij},\qquad T_{ij}=V_iV_j.
\]
The tensor \(T\) is homogeneous of degree \(-2\).

## Theorem: the degree-one pressure source vanishes

For each Cartesian coordinate \(k\),
\[
\boxed{\quad
\int_{S^2}h_A(\theta)\,\theta_k\,dS=0.
\quad}
\]
Equivalently, the degree-one spherical-harmonic projection of \(h_A\) is zero.

### Proof by an annular moment identity

Let \(\mathcal A_R=\{x:1<|x|<R\}\). Since \(h=r^{-4}h_A(\theta)\),
\[
\int_{\mathcal A_R}h(x)x_k\,dx
=\left(\int_1^R\frac{dr}{r}\right)
  \int_{S^2}h_A(\theta)\theta_k\,dS
=(\log R)\int_{S^2}h_A\theta_k\,dS.
\]

On the other hand, using \(h=\partial_i\partial_jT_{ij}\) and integrating by parts
twice,
\[
\int_{\mathcal A_R}\partial_i\partial_jT_{ij}\,x_k\,dx
=\int_{\partial\mathcal A_R}
 n_i(\partial_jT_{ij})x_k\,dS
-\int_{\partial\mathcal A_R}n_jT_{kj}\,dS.
\]
The first boundary integrand has total homogeneity
\((-3)+1+2=0\) after surface integration; the second has total homogeneity
\((-2)+2=0\). Hence each spherical boundary contribution is independent of its
radius. The inner and outer boundaries have opposite outward normals, so the two
boundary contributions cancel exactly. The annular integral is therefore zero for
every \(R>1\).

It follows that
\[
(\log R)\int_{S^2}h_A\theta_k\,dS=0,
\]
which proves the claim.

## Consequence for the leading pressure coefficient

Seek a homogeneous pressure coefficient
\[
q(y)=r^{-2}Q(\theta).
\]
The scalar Laplacian formula gives
\[
\Delta(r^{-2}Q)
=r^{-4}(2Q+\Delta_{S^2}Q).
\]
The leading pressure equation is therefore
\[
\boxed{\quad
(\Delta_{S^2}+2)Q=-h_A.
\quad}
\]

The operator \(\Delta_{S^2}+2\) is self-adjoint and its kernel consists exactly of
the degree-one spherical harmonics, since
\[
(\Delta_{S^2}+2)Y_{\ell m}
=(2-\ell(\ell+1))Y_{\ell m}.
\]
The annular-moment theorem proves that \(h_A\) is orthogonal to this kernel.
The Fredholm solvability condition is therefore automatically satisfied.

There exists a solution \(Q\), unique modulo an arbitrary degree-one harmonic.
Thus the nonlinear pressure source does not force an \(r^{-2}\log r\) dipole term.
The homogeneous mode
\[
q_{\mathrm{dip}}(y)=r^{-2}(b\cdot\theta)
=\frac{b\cdot y}{r^3}
\]
is harmonic away from the origin and is not determined by the pressure Poisson source.

## Stokeslet example

For the degree-one poloidal equality mode from
SPHERICAL_HODGE_GAP_FOR_CRITICAL_DSS_TAIL.md, take \(b=a e_3\):
\[
V(y)=\frac{a e_3}{r}+\frac{a y_3y}{r^3}.
\]
Its spherical components are
\[
V_r=\frac{2a\cos\theta}{r},\qquad
V_\theta=-\frac{a\sin\theta}{r},\qquad V_\phi=0.
\]
Direct differentiation gives
\[
h_A(\theta)=a^2(8\cos^2\theta-2)
=a^2\left(\frac23+\frac{16}{3}P_2(\cos\theta)\right).
\]
There is no degree-one component. A particular pressure coefficient is
\[
Q_{\mathrm{nl}}(\theta)
=a^2\left(-\frac13+\frac43P_2(\cos\theta)\right)
=a^2(2\cos^2\theta-1),
\]
because
\[
(\Delta_{S^2}+2)Q_{\mathrm{nl}}=-h_A.
\]
An arbitrary degree-one harmonic \(b_1\cdot\theta\) may be added to \(Q\). This is the
harmonic dipole pressure mode associated with the Stokeslet angular velocity field.

## Application to the Navier–Stokes similarity profile

For a divergence-free similarity profile, taking the divergence of
\[
\partial_sW+\frac12W+\frac12(y\cdot\nabla)W
-\nu\Delta W+(W\cdot\nabla)W+\nabla q=0
\]
gives
\[
-\Delta q=\partial_iW_j\,\partial_jW_i.
\]
The similarity-drift divergence vanishes because
\(\nabla\cdot W=0\). If the leading velocity and first-derivative asymptotics are
\[
W(s,r\theta)=r^{-1}A(s,\theta)+o(r^{-1}),
\]
then the leading \(r^{-4}\) pressure source is \(h_{A(s)}\). The degree-one
compatibility holds at each similarity time \(s\).

This removes one possible obstruction to a pure \(r^{-2}\) leading pressure expansion.
It does not determine the free harmonic dipole coefficient, prove the full pressure
asymptotic, or establish that the velocity tail exists.

## Research implications

1. The degree-one resonance of the pressure operator is real, but its forcing vanishes
   identically for every divergence-free homogeneous degree-\(-1\) velocity tail.
2. The Stokeslet pressure dipole is a free harmonic component, not a component forced by
   the quadratic pressure source.
3. The smooth-core to far-field matching problem must determine this free coefficient.
4. The next useful calculation is the coupled next-order velocity-pressure system,
   including the divergence constraint on the \(r^{-3}\) velocity coefficient.

This is a compatibility theorem for a proposed critical tail, not a construction of a
DSS profile and not a proof of finite-time blow-up.
