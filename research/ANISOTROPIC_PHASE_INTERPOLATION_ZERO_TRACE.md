# Anisotropic phase interpolation closes the zero-trace endpoint gap (conditional)

**Date:** 2026-12-05
**Status:** conditional lemma; all profile hypotheses remain to be verified from the construction.

## 1. Purpose

The cutoff profile-energy identity gives a nonnegative trace constant
\[
L=\lim_{R\to\infty}R^{-1}\int_0^P\int_{B_R}|W|^2\,dy\,ds\geq0,
\qquad
S(R)=\int_0^P\int_{\partial B_R}|W|^2\,dS\,ds=L+O(R^{-1}).
\]
The unresolved case is \(L=0\), which yields \(S(R)=O(R^{-1})\). Space-time \(L^3\) integrability alone does not imply the endpoint \(L^\infty_sL^3_y\) bound needed for Kato/ESS continuation. This note supplies a quantitative route from the profile equation to uniform phase continuity and then to that endpoint bound.

## 2. Log-radial profile and pressure

Set \(r=e^\rho\), \(W(s,r\theta)=r^{-1}Z(s,\rho,\theta)\), and \(q(s,r\theta)=r^{-2}Q(s,\rho,\theta)\). The profile equation is
\[
\partial_sW+(W\cdot\nabla)W+\tfrac12(y\cdot\nabla)W+\tfrac12W
=-\nabla q+\nu\Delta W.
\]
In three dimensions,
\[
\Delta W=r^{-3}(\partial_\rho^2Z-\partial_\rho Z+\Delta_{\mathbb S^2}Z),
\quad
\tfrac12(y\cdot\nabla W+W)=\tfrac1{2r}\partial_\rho Z,
\]
\[
\nabla q=r^{-3}((\partial_\rho Q-2Q)\theta+\nabla_{\mathbb S^2}Q),
\quad
(W\cdot\nabla)W=r^{-3}\mathcal N(Z,\partial_\rho Z,\nabla_{\mathbb S^2}Z).
\]
Multiplication by \(r\) therefore gives
\[
\partial_sZ+\tfrac12\partial_\rho Z
-\nu e^{-2\rho}(\partial_\rho^2Z-\partial_\rho Z+\Delta_{\mathbb S^2}Z)
+e^{-2\rho}\{\mathcal N+(\partial_\rho Q-2Q)\theta+\nabla_{\mathbb S^2}Q\}=0.
\]

Assume the uniform tails \(|W|\le C r^{-1}\), \(|\nabla W|\le C r^{-2}\), and use the canonical decaying pressure
\(q=R_iR_j(W_iW_j)\), with no nonconstant harmonic addition. Then \(F=W\otimes W\) satisfies \(|F|\lesssim r^{-2}\), \(|\nabla F|\lesssim r^{-3}\). The double-Riesz kernel is a mean-zero degree-\(-3\) principal-value kernel plus a local multiple of \(F\). Splitting the integral into \(|x-y|<|x|/2\), the middle region, and \(|y|>2|x|\), subtracting \(F(x)\) in the near region, gives
\[
|q(s,x)|\lesssim |x|^{-2}
\]
uniformly in phase. The far integral is absolutely convergent; its radial majorant is \(r^2r^{-3}r^{-2}=r^{-3}\). This pressure estimate is conditional on the stated velocity tails and the canonical pressure reconstruction.

## 3. Uniform negative-Sobolev time derivative

On each unit log-radial slab \(D_\rho=[\rho,\rho+1]\times\mathbb S^2\), the spatial tails imply
\[
\|Z(s)\|_{H^1(D_\rho)}+\|Z(s)\|_{W^{1,\infty}(D_\rho)}\le C.
\]
The pressure estimate gives \(\|Q(s)\|_{L^2(D_\rho)}\le C\). Test the transformed equation on a slightly larger slab with a fixed translated cutoff. Integration by parts in the second-order diffusion term and in the first derivatives of \(Q\) yields
\[
\sup_{\rho,s}\|\partial_sZ(s)\|_{H^{-1}(D_\rho)}\le C.
\]
There are no boundary terms because the test cutoff is compactly supported in the larger slab. Thus
\[
\|Z(s)-Z(s')\|_{H^{-1}(D_\rho)}\le C|s-s'|.
\]
The uniform \(H^1\) bound on each time slice gives a uniform \(H^1\) bound for the difference. Interpolation yields
\[
\|Z(s)-Z(s')\|_{L^2(D_\rho)}\le C|s-s'|^{1/2}.
\]
The difference is uniformly spatially Lipschitz. In dimension three, the elementary Lipschitz-to-sup interpolation
\(\|g\|_\infty\lesssim \operatorname{Lip}(g)^{3/5}\|g\|_2^{2/5}\)
then gives
\[
\sup_\rho\|Z(s)-Z(s')\|_{L^\infty(D_\rho)}\le C|s-s'|^{1/5}.
\]
In particular \(F_R(s,\theta)=Z(s,\log R,\theta)=RW(s,R\theta)\) has a phase Hölder modulus \(1/5\), uniform in \(R\), and a uniform angular Lipschitz bound.

## 4. Anisotropic interpolation on phase × sphere

Let \(F:[0,P]\times\mathbb S^2\to\mathbb R^m\) have the stated time Hölder and angular Lipschitz bounds, and set \(g=|F|\). The scalar \(g\) inherits both bounds by the reverse triangle inequality. In the relative-periodic case, \(g\) is exactly periodic in \(s\), even when \(F(P,\cdot)\) is a fixed orthogonal transform of \(F(0,\cdot)\). Write \(A=\|g\|_\infty\), \(N=\|g\|_{L^2([0,P]\times\mathbb S^2)}\). For \(A\) sufficiently small relative to \(H P^\alpha\) and \(L_\theta\), choose a maximum point \((s_0,\theta_0)\) and radii
\[
\delta_s=(A/(4H))^{1/\alpha},\qquad
\delta_\theta=A/(4L_\theta).
\]
On the product of the periodic time interval of radius \(\delta_s\) and the spherical cap of radius \(\delta_\theta\), the reverse triangle inequality gives \(|F|\ge A/2\). A spherical cap of small geodesic radius \(\delta\) has area at least \(c\delta^2\), so
\[
N^2\ge c A^2\delta_s\delta_\theta^2
\ge c_{\alpha,P,H,L_\theta} A^{4+1/\alpha}.
\]
Consequently
\[
\boxed{A\le C N^{\,2/(4+1/\alpha)}}.
\]
For \(\alpha=1/5\), this is \(A\le C N^{2/9}\). The exponent is dimensionally sharp for this argument: a product bump of amplitude \(A\), temporal width \(A^{1/\alpha}\), and angular radius \(A\) has squared \(L^2\) mass proportional to \(A^{4+1/\alpha}\).

## 5. Zero trace implies uniform-in-phase \(L^3\)

If \(L=0\), then
\[
N_R^2=\int_0^P\int_{\mathbb S^2}|RW(s,R\theta)|^2\,d\theta\,ds=S(R)=O(R^{-1}).
\]
Apply the anisotropic interpolation estimate with \(\alpha=1/5\):
\[
\sup_{s,\theta}|RW(s,R\theta)|\lesssim R^{-1/9},
\qquad
|W(s,R\theta)|\lesssim R^{-10/9}.
\]
Therefore, uniformly in phase,
\[
\int_{|y|\ge R_0}|W(s,y)|^3\,dy
\lesssim\int_{R_0}^\infty r^2r^{-10/3}\,dr
=\int_{R_0}^\infty r^{-4/3}\,dr<\infty.
\]
Smoothness and relative periodicity control the compact core, hence
\[
\sup_{s\in[0,P]}\|W(s)\|_{L^3(\mathbb R^3)}<\infty.
\]
The reconstructed discretely self-similar physical solution has the same \(L^3\) norm by critical scaling. If it belongs to the standard mild \(L^3\) solution class and has a nonzero \(\dot H^1\) blow-up along its repeated phase, Kato continuation contradicts the singularity. Under these hypotheses \(L=0\) is impossible, so \(L>0\).

## 6. Exact scope and unresolved gates

This is a conditional gap-closure lemma, not a construction of the profile and not a proof of Navier–Stokes blow-up. The following must be verified from the actual profile/certificate theorem:

1. Uniform \(W=O(r^{-1})\) and \(\nabla W=O(r^{-2})\) bounds over the full relative-periodic phase.
2. The pressure is exactly the canonical double-Riesz pressure in a decaying gauge, with no uncontrolled harmonic component.
3. The transformed profile equation and pressure estimates hold in the stated weak spaces on nested log-radial slabs.
4. The relative-periodic endpoint identification preserves the magnitude and the Hölder modulus.
5. The reconstructed solution is in the Kato mild \(L^3\) class on every pre-blow-up time slice.
6. The profile is nontrivial in a way that forces a repeated-phase \(\dot H^1\) divergence.

No numerical profile or certificate has been supplied by this lemma. Do not label \(L>0\) unconditional until all six gates are discharged.
