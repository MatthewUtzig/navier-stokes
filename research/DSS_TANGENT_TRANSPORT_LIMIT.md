# Distributional transport equation for the nonzero DSS far-field tangent

**Status:** conditional limiting-equation theorem. It derives the leading tangent equation under the explicit backward DSS convention below. It does not prove that the tangent is impossible; the leading system admits nonzero tangential fields.

## 1. Profile convention and exact equation

Use
\[
u(t,x)=(T-t)^{-1/2}W(s,y),\qquad
s=-\log(T-t),\qquad y=\frac{x-x_0}{\sqrt{T-t}}.
\]
The unforced Navier–Stokes equation gives the profile system
\[
\partial_sW+\frac12(y\cdot\nabla)W+\frac12W
+(W\cdot\nabla)W+\nabla Q=\nu\Delta W,
\qquad \nabla\cdot W=0.
\]
Define \(r=|y|=e^\rho\), \(\theta=y/r\), \(Z(s,\rho,\theta)=rW(s,r\theta)\), and the scaled pressure \(\Pi(s,\rho,\theta)=r^2Q(s,r\theta)\).

The radial drift cancels the amplitude term:
\[
r\left(\frac12y\cdot\nabla W+\frac12W\right)
=\frac12\partial_\rho Z,
\qquad r\partial_sW=\partial_sZ.
\]
The remaining terms have the exact scaling
\[
r(W\cdot\nabla W)=r^{-2}\mathcal N(Z),
\]
\[
r\nabla Q=r^{-2}\mathcal G(\Pi),\qquad
\mathcal G(\Pi)=\theta(\partial_\rho\Pi-2\Pi)+\nabla_{S^2}\Pi,
\]
and
\[
r\Delta W=r^{-2}\mathcal LZ,\qquad
\mathcal LZ=\partial_\rho^2Z-\partial_\rho Z+\Delta_{S^2}^{\rm comp}Z.
\]
Here \(\mathcal N(Z)\) is the contraction of \(Z\) with the Euclidean log-spherical gradient
\[
(\partial_\rho Z-Z)\otimes\theta+\nabla_{S^2}Z.
\]
The angular Laplacian is componentwise in Cartesian coordinates. Thus
\[
\boxed{
\partial_sZ+\frac12\partial_\rho Z
+e^{-2\rho}\bigl(\mathcal N(Z)+\mathcal G(\Pi)-\nu\mathcal LZ\bigr)=0.
}
\]

## 2. Vanishing of the remainder in distributions

Assume the critical first-order tail gives uniform bounds on \(Z,\partial_\rho Z,\nabla_{S^2}Z\), and the canonical pressure-value estimate gives \(\Pi=r^2Q=O(1)\). On every compact cylinder in \((s,\rho,\theta)\):

- \(\mathcal N(Z)\) is uniformly bounded;
- \(\mathcal G(\Pi)\) is a first-order distribution with uniformly bounded \(W^{-1,\infty}\) action;
- \(\mathcal LZ\) is a second-order distribution with uniformly bounded \(W^{-2,\infty}\) action.

Equivalently, for compactly supported smooth tests \(\varphi\),
\[
|\langle\mathcal N(Z)+\mathcal G(\Pi)-\nu\mathcal LZ,\varphi\rangle|
\le C_K\|\varphi\|_{W^{2,1}(K)},
\]
with \(C_K\) independent of the translated annulus. Derivatives of the coefficient \(e^{-2\rho}\) have the same \(O(e^{-2\rho})\) size. Hence for \(\rho_n\to\infty\),
\[
e^{-2(\rho_n+\sigma)}
\bigl(\mathcal N(Z_n)+\mathcal G(\Pi_n)-\nu\mathcal LZ_n\bigr)
\longrightarrow0
\]
in distributions on compact \((s,\sigma,\theta)\)-cylinders, where \(Z_n(s,\sigma,\theta)=Z(s,\rho_n+\sigma,\theta)\).

If \(Z_n\to Z_\infty\) locally uniformly as in the nonzero-tangent compactness theorem, the limiting field satisfies
\[
\boxed{\partial_sZ_\infty+\frac12\partial_\sigma Z_\infty=0}
\]
in distributions.

## 3. Divergence constraint and characteristic form

In spherical coordinates,
\[
\nabla\cdot W
=r^{-2}\left(\partial_\rho Z_r+Z_r+
\operatorname{div}_{S^2}Z_T\right).
\]
Therefore the tangent also satisfies
\[
\partial_\sigma(Z_\infty)_r+(Z_\infty)_r+
\operatorname{div}_{S^2}(Z_\infty)_T=0.
\]
The transport equation gives
\[
Z_\infty(s,\sigma,\theta)=F(\xi,\theta),
\qquad \xi=\sigma-\frac12s,
\]
and the divergence constraint becomes
\[
\partial_\xi F_r+F_r+\operatorname{div}_{S^2}F_T=0.
\]

Let \(m(\xi)=\int_{S^2}F_r(\xi,\theta)\,d\theta\). Integrating over the closed sphere gives
\[
m'(\xi)+m(\xi)=0.
\]
Since the tangent is bounded for all \(\xi\in\mathbb R\), \(m(\xi)=c e^{-\xi}\) can be bounded on the whole line only when \(c=0\). Thus every such tangent has zero spherical mean radial flux:
\[
\boxed{\int_{S^2}F_r(\xi,\theta)\,d\theta=0.}
\]

## 4. Trace and relative periodicity

The preceding positive-trace theorem gives
\[
\frac1P\int_0^P\int_{S^2}|Z_\infty(s,\sigma,\theta)|^2\,d\theta\,ds=L.
\]
Writing \(E_F(\xi)=\int_{S^2}|F(\xi,\theta)|^2\,d\theta\), the characteristic representation yields
\[
\frac2P\int_{\sigma-P/2}^{\sigma}E_F(\xi)\,d\xi=L.
\]
Differentiating this identity gives
\[
E_F(\sigma)=E_F(\sigma-P/2);
\]
the angular \(L^2\) energy of the tangent is \(P/2\)-periodic in log radius.

If the profile convention is \(Z(s+P,\rho,\theta)=QZ(s,\rho,Q^{-1}\theta)\), the relative-periodic identification passes to the limit as
\[
F(\xi-P/2,\theta)=QF(\xi,Q^{-1}\theta).
\]
For the inverse convention, replace \(Q\) by \(Q^{-1}\).

## 5. Scope and next gate

This establishes a nonzero bounded tangent satisfying a linear transport equation, a divergence constraint, zero mean radial flux, and a periodic angular energy. It is not a contradiction: nonzero tangential divergence-free fields are compatible with the leading system. The next gate is to retain and control the \(e^{-2\rho}\) correction terms, including the canonical pressure, and derive a solvability condition that uses the nonlinear/viscous Q5 structure.


## 6. Spherical-harmonic classification of the leading tangent

The leading system can be described mode by mode. Let \(Y_{\ell m}\) be scalar spherical harmonics normalized in any fixed convention, so
\[
\Delta_{S^2}Y_{\ell m}=-\ell(\ell+1)Y_{\ell m}.
\]
For a smooth tangent write its radial and tangential parts as
\[
F_r(\xi,\theta)=\sum_{\ell\ge0,m}a_{\ell m}(\xi)Y_{\ell m}(\theta),
\]
\[
F_T(\xi,\theta)=\sum_{\ell\ge1,m}
\left[
b_{\ell m}(\xi)\nabla_{S^2}Y_{\ell m}
+c_{\ell m}(\xi)\,\theta\times\nabla_{S^2}Y_{\ell m}
\right].
\]
This is the Hodge decomposition of a smooth tangential field on \(S^2\): there are no nonzero harmonic one-forms on the sphere. The second, toroidal term is surface-divergence-free:
\[
\operatorname{div}_{S^2}(\theta\times\nabla_{S^2}Y_{\ell m})=0,
\]
whereas the poloidal term has divergence
\[
\operatorname{div}_{S^2}(\nabla_{S^2}Y_{\ell m})
=-\ell(\ell+1)Y_{\ell m}.
\]
Consequently the log-spherical divergence constraint is equivalent, mode by mode, to
\[
a'_{\ell m}+a_{\ell m}
-\ell(\ell+1)b_{\ell m}=0
\qquad(\ell\ge1),
\]
and
\[
a'_{00}+a_{00}=0
\qquad(\ell=0).
\]
Boundedness for all \(\xi\in\mathbb R\) forces the monopole coefficient \(a_{00}=0\). For every \(\ell\ge1\),
\[
b_{\ell m}(\xi)
=\frac{a'_{\ell m}(\xi)+a_{\ell m}(\xi)}
{\ell(\ell+1)},
\]
while the toroidal coefficients \(c_{\ell m}\) are unconstrained by divergence. Thus the leading tangent space is infinite-dimensional. It contains toroidal modes whose coefficients are constrained only by relative periodicity and smoothness, together with radial/poloidal pairs linked by the displayed first-order relation. Smoothness imposes the usual convergence and angular regularity of the harmonic series.

Relative periodicity twists each fixed-\(\ell\) coefficient block by the finite-dimensional orthogonal representation induced by \(Q\). In the untwisted case \(Q=I\), the coefficients are \(P/2\)-periodic in \(\xi\). The mode relation above is compatible with this periodicity.

### An explicit nonzero tangent with positive trace

Take the admissible untwisted case \(Q=I\), choose a nonzero constant vector \(a\), and set
\[
F_r=0,\qquad F_T(\xi,\theta)=a\times\theta.
\]
This is the toroidal \(\ell=1\) mode (up to sign and normalization). For \(a=e_3\), its spherical components are
\[
F_\theta=0,\qquad F_\phi=\sin\theta.
\]
The surface divergence is
\[
\operatorname{div}_{S^2}F_T
=\frac1{\sin\theta}
\left[
\partial_\theta(\sin\theta F_\theta)
+\partial_\phi F_\phi
\right]=0.
\]
The field is independent of \(s\) and \(\xi\), so it satisfies the transport equation, is bounded, and obeys the untwisted relative-periodicity condition. For \(a=e_3\), its angular energy is strictly positive and constant:
\[
E_F=\int_{S^2}|F_T|^2\,d\theta
=2\pi\int_0^\pi\sin^3\theta\,d\theta
=\frac{8\pi}{3}.
\]
Rotational invariance gives \(E_F=8\pi|a|^2/3\) for general \(a\). Therefore it satisfies the positive-trace conclusion with \(L=8\pi|a|^2/3\). This is a tangent of the limiting linear system, not a Navier--Stokes profile or a blow-up solution.

The classification and this witness show exactly why the leading transport equation, divergence constraint, and positive trace do not by themselves yield a contradiction. Any exclusion argument must use additional information from the \(e^{-2\rho}\) nonlinear, pressure, and viscous corrections, together with the global pressure normalization and finite-energy matching. Merely sending the correction to zero on fixed translated cylinders loses the information needed to constrain these nonzero toroidal modes. The exact-rational checker covers the coefficient algebra and the explicit degree-one witness; it does not prove the Hodge decomposition, tangent compactness, or the Navier--Stokes remainder estimates.
