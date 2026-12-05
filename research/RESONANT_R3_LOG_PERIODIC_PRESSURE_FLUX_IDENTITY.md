# Log-periodic \(l=1\) pressure source as a renormalized stress flux

**Status:** exact conditional identity for a smooth log-periodic tail. This is not a construction of a Navier–Stokes similarity profile and does not prove blow-up.

## 1. Setup

Let \(r=|y|\), \(\theta=y/r\), and
\[
\zeta=\log r-\frac{s}{2},\qquad W(s,r\theta)=r^{-1}\Phi(\zeta,\theta).
\]
Assume \(\Phi\) is sufficiently smooth, periodic in the relevant \(\zeta\)-phase (or periodic after the finite rotational cycle), and that \(W\) is divergence-free. The pressure Poisson equation is
\[
\Delta q=-\partial_i\partial_j(W_iW_j).
\]
For its \(l=1\) component write
\[
q_{(1)}(s,r\theta)=r^{-2}p(\zeta)\cdot\theta.
\]
All identities below are pointwise in the similarity phase and require enough angular and phase regularity to justify differentiation and integration by parts.

## 2. Exact source projection

Set
\[
\Phi_r=\Phi\cdot\theta,\qquad \Phi_T=\Phi-\Phi_r\theta,\qquad
T_{ij}=W_iW_j=r^{-2}\Phi_i\Phi_j.
\]
Define \(N_i=\partial_jT_{ij}=r^{-3}\mathcal N_i\). Applying the spherical divergence formula to the \(j\)-index gives
\[
\mathcal N_i
=\partial_\zeta(\Phi_i\Phi_r)
+\operatorname{div}_{S^2}(\Phi_i\Phi_T).
\]
Here \(\operatorname{div}_{S^2}\) acts on the tangential \(j\)-index, with \(i\) held fixed. A second divergence gives
\[
r^4\partial_iN_i
=(\partial_\zeta-1)\mathcal N_r
+\operatorname{div}_{S^2}\mathcal N_T.
\]

Let \(G(\zeta,\theta)=r^4\partial_iN_i\). The coefficient of \(\theta_k\) in the \(l=1\) spherical harmonic projection of \(G\) is
\[
a_k(\zeta)=\frac{3}{4\pi}\int_{S^2}\theta_kG(\zeta,\theta)\,d\Omega.
\]
Integration by parts on \(S^2\), using
\(\nabla_{S^2}\theta_k=e_k-\theta_k\theta\), yields
\[
\int_{S^2}\theta_kG\,d\Omega
=\partial_\zeta\int_{S^2}\theta_k\mathcal N_r\,d\Omega
-\int_{S^2}\mathcal N_k\,d\Omega.
\]
The angular-divergence term in \(\mathcal N_k\) integrates to zero, so
\[
\int_{S^2}\mathcal N_k\,d\Omega
=\partial_\zeta\int_{S^2}\Phi_k\Phi_r\,d\Omega.
\]
Consequently, with
\[
H_k(\zeta)=
\int_{S^2}\left(\theta_k\mathcal N_r-\Phi_k\Phi_r\right)d\Omega,
\]
the exact first-moment identity is
\[
\boxed{\quad a_k(\zeta)=\frac{3}{4\pi}H_k'(\zeta).\quad}
\]

This is the log-periodic version of the stress-flux calculation. The relevant flux is the *renormalized* combination \(H_k\), not merely the stress flux \(\int\Phi_k\Phi_r\). The extra \(\int\theta_k\mathcal N_r\) term is essential.

For convenient normalization define
\[
J_k^{\rm ren}(\zeta)=\frac{H_k(\zeta)}{8\pi^2}.
\]
Then \(a_k=6\pi(J_k^{\rm ren})'\).

## 3. The resonant pressure equation and periodic inverse

For \(q_{(1)}=r^{-2}p(\zeta)\cdot\theta\),
\[
\Delta q_{(1)}
=r^{-4}(p''-3p')\cdot\theta.
\]
Since \(\Delta q=-\partial_iN_i\), the exact \(l=1\) pressure equation is
\[
\boxed{\quad p''-3p'=-6\pi(J^{\rm ren})'.\quad}
\]

If \(J^{\rm ren}\) is \(L\)-periodic, write
\[
J^{\rm ren}(\zeta)=\sum_{n\in\mathbb Z}J_ne^{i\omega_n\zeta},
\qquad \omega_n=\frac{2\pi n}{L}.
\]
For every \(n\ne0\),
\[
\boxed{\quad p_n=\frac{6\pi}{3-i\omega_n}J_n.\quad}
\]
The \(n=0\) pressure dipole is in the local kernel and is not fixed by this ODE. A global whole-space Riesz-pressure matching argument, with the required far-field limit justified for the log-periodic tail, is still needed to determine it.

The multiplier is bounded and decays like \(1/|\omega_n|\) at high frequency. Thus smooth periodic \(J^{\rm ren}\) has a smooth bounded periodic local pressure response. In particular, the \(l=1\) resonance does **not** force the log-periodic flux to be constant.

For the full spherical operator, the Fourier/spherical-harmonic eigenvalue is
\[
\lambda_\ell(\omega)
=2-\ell(\ell+1)-\omega^2-3i\omega.
\]
For real \(\omega\), its only zero is \((\ell,\omega)=(1,0)\). This identifies the local kernel but does not settle the global pressure normalization.

## 4. Manufactured divergence-free log-periodic example

This example verifies that a nonconstant renormalized flux can arise from a smooth divergence-free \(r^{-1}\) tail. It is a pressure-Poisson test field, **not** a solution of the full Navier–Stokes similarity-profile equation.

Let \(\mu=\cos\vartheta\), \(P_2(\mu)=(3\mu^2-1)/2\), \(C=\cos(\omega\zeta)\), \(S=\sin(\omega\zeta)\), and
\[
A(\mu)=\mu+P_2(\mu)=\frac{3\mu^2+2\mu-1}{2}.
\]
Take the axisymmetric no-swirl field
\[
\Phi=f e_r+g e_\vartheta,\qquad
f=A(\mu)C,\qquad
g=-\frac12\sqrt{1-\mu^2}(1+\mu)(C-\omega S).
\]
The divergence-free condition for \(W=r^{-1}\Phi\) is
\[
(\partial_\zeta+1)f-\partial_\mu(\sqrt{1-\mu^2}\,g)=0.
\]
It holds because
\[
\partial_\mu\left[\frac{(\mu-1)(\mu+1)^2}{2}\right]=A(\mu).
\]
The tangential vector is smooth at both poles because
\(\sqrt{1-\mu^2}\,e_\vartheta=-\nabla_{S^2}\mu\).

Writing \(\mathcal N_r=r^3N_r\), direct evaluation and exact angular integration give
\[
\int_{S^2}\Phi_z\Phi_r\,d\Omega=\frac{16\pi}{15}C^2,
\]
\[
\int_{S^2}\mu\mathcal N_r\,d\Omega
=-\frac{4\pi}{15}
\left(\omega^2S^2+3\omega\sin(2\omega\zeta)+C^2\right).
\]
Hence
\[
H_z(\zeta)
=-\frac{4\pi}{15}
\left(\omega^2S^2+3\omega\sin(2\omega\zeta)+5C^2\right).
\]
For \(\omega>0\), this is nonconstant. Solving the pressure equation gives
\[
p_z(\zeta)=p_{z,0}
-\frac{3(3\omega^2+5)}{10(4\omega^2+9)}
 \cos(2\omega\zeta)
-\frac{\omega(\omega^2+4)}{5(4\omega^2+9)}
 \sin(2\omega\zeta).
\]
Substitution verifies \(p_z''-3p_z'=-3H_z'/(4\pi)\) exactly.

## 5. Research consequences and remaining obligations

1. A constant-flux obstruction derived for a homogeneous \(r^{-1}A(\theta)\) tail cannot be applied unchanged to a log-periodic \(\Phi(\zeta,\theta)\).
2. The exact log-periodic source is the derivative of \(H_k\), which includes both the nonlinear radial acceleration moment and the stress radial flux.
3. The manufactured example rules out the claim that divergence-free structure alone forces this \(l=1\) source to vanish.
4. The actual candidate profile must still be shown to satisfy the ansatz and regularity assumptions, and its \(H_k\) must be computed or bounded.
5. The local pressure dipole \(p_0\) remains a global matching problem. The existing homogeneous-tail dipole identity does not automatically extend to a log-periodic tail.
6. Nothing here constructs a Navier–Stokes profile or proves blow-up. It removes an overly strong local pressure obstruction and supplies a checkable identity for the next profile/certificate audit.
