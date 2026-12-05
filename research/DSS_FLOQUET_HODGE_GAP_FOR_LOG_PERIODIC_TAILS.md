# Floquet–Hodge gap for log-periodic DSS velocity tails

**Date:** 2026-12-05

**Status:** exact kinematic spectral theorem for finite-energy log-cylinder tangents; not a profile-existence theorem or a blow-up proof.

## 1. Objective and setup

The homogeneous critical-tail inequality gives
\[
\|\mathcal C A\|_{L^2(S^2)}^2\ge \frac43\|A\|_{L^2(S^2)}^2,
\]
with equality on the degree-one poloidal Stokeslet family. The existing velocity-tangent theorem, however, allows a leading tail that is periodic in logarithmic radius, not necessarily independent of that variable.

This note extends the Hodge inequality to those log-periodic tails. It identifies the exact Floquet-mode defect and proves that the defect controls both logarithmic oscillation and distance from the rotation-invariant Stokeslet subspace.

Let \(\Lambda>0\), \(Q\in SO(3)\), and define the unitary angular action
\[
(\mathcal U_QG)(\theta)=Q^{-1}G(Q\theta).
\]
Assume
\[
G(\xi+\Lambda,\theta)=\mathcal U_QG(\xi,\theta).
\tag{1}
\]
For a DSS velocity tangent, \(\Lambda=S/2\) and (1) is precisely the twist inherited from
\[
G(\xi+S/2,\theta)=Q^{-1}G(\xi,Q\theta).
\]
Assume \(G\in H^1_{\rm loc}(\mathbb R_\xi\times S^2;\mathbb R^3)\), with finite \(H^1\) norm on one Floquet period.

Write
\[
V(y)=r^{-1}G(\log r,\theta),\qquad r=|y|,\quad\theta=y/r.
\]
Decompose \(G=a\theta+B\), where \(B\) is tangent to \(S^2\), and let \(J B=\theta\times B\).## 2. Divergence and curl on the logarithmic cylinder

A direct spherical-coordinate calculation gives
\[
\nabla\cdot V
=r^{-2}\left(\partial_\xi a+a+\operatorname{div}_{S^2}B\right).
\]
Thus incompressibility is
\[
\partial_\xi a+a+\operatorname{div}_{S^2}B=0.
\tag{2}
\]
With \(\operatorname{curl}_{S^2}B\) denoting the scalar surface curl, the curl coefficient is
\[
\nabla\times V=r^{-2}\mathcal C_1G,
\]
where
\[
\mathcal C_1G
=(\operatorname{curl}_{S^2}B)\theta
+J(\partial_\xi B-\nabla_{S^2}a).
\tag{3}
\]
The Floquet condition and orthogonality of \(Q\) make the following integrals independent of the chosen interval of length \(\Lambda\):
\[
L=\int_0^\Lambda\int_{S^2}|G|^2\,d\theta\,d\xi,
\qquad
M=\int_0^\Lambda\int_{S^2}|\mathcal C_1G|^2\,d\theta\,d\xi.
\]
Set
\[
\mathcal D(G)=M-\frac43L.
\tag{4}
\]

The tangential Hodge decomposition on \(S^2\) is
\[
B=\nabla_{S^2}\psi+J\nabla_{S^2}\chi,
\]
with mean-zero potentials \(\psi,\chi\). Since
\(\operatorname{div}_{S^2}J\nabla_{S^2}\chi=0\), equation (2) becomes
\[
\partial_\xi a+a+\Delta_{S^2}\psi=0.
\tag{5}
\]
## 3. Exact Floquet–spherical mode identity

Complexify the angular harmonic spaces. On a degree-\(\ell\) scalar harmonic,
\[
-\Delta_{S^2}Y_{\ell m}=\lambda_\ell Y_{\ell m},
\qquad \lambda_\ell=\ell(\ell+1)\ge2.
\]
The action \(\mathcal U_Q\) preserves the poloidal and toroidal degree-\(\ell\) subspaces. A Floquet mode has dependence \(e^{ik\xi}\), where
\[
e^{ik\Lambda}\in
\operatorname{spec}(\mathcal U_Q|_{\ell}).
\]
For a rotation of angle \(\vartheta_Q\), the allowed frequencies are
\[
k=\frac{2\pi n+m\vartheta_Q}{\Lambda},
\qquad n\in\mathbb Z,\quad m=-\ell,\ldots,\ell,
\tag{6}
\]
up to the immaterial sign convention for \(m\).

For a poloidal mode \(\psi_{\ell m k}e^{ik\xi}Y_{\ell m}\), equation (5) gives
\[
a_{\ell m k}=\frac{\lambda_\ell}{1+ik}\psi_{\ell m k}.
\]
Writing \(x=k^2\), its kinetic and curl contributions are
\[
L_p(\lambda,x)
=\lambda\frac{\lambda+1+x}{1+x}|\psi_{\ell m k}|^2,
\]
\[
M_p(\lambda,x)
=\lambda\frac{(\lambda+x)^2+x}{1+x}|\psi_{\ell m k}|^2.
\tag{7}
\]
For a toroidal mode \(\chi_{\ell m k}e^{ik\xi}Y_{\ell m}\),
\[
L_t(\lambda,x)=\lambda|\chi_{\ell m k}|^2,
\qquad
M_t(\lambda,x)=\lambda(\lambda+x)|\chi_{\ell m k}|^2.
\tag{8}
\]
The \(\ell=0\) radial mode vanishes: (2) would require
\((1+ik)a_{000}=0\), and \(1+ik\ne0\) for real \(k\).

Consequently, Parseval gives the exact defect identity
\[
\begin{aligned}
\mathcal D(G)
={}&\sum_{\ell,m,k}
\frac{\lambda_\ell}{3(1+x)}
\left[3\lambda_\ell^2-4\lambda_\ell-4
 +(6\lambda_\ell-1)x+3x^2\right]|\psi_{\ell m k}|^2\\
&+\sum_{\ell,m,k}
\lambda_\ell\left(\lambda_\ell-\frac43+x\right)
|\chi_{\ell m k}|^2.
\end{aligned}
\tag{9}
\]
All sums are over the admissible Floquet frequencies and spherical harmonics.
## 4. Coercivity: logarithmic oscillation is controlled

Let \(x=k^2\). Subtracting \(xL_p\) from the poloidal defect coefficient in (9) gives
\[
D_p-xL_p
=\frac{\lambda}{3(1+x)}
\left[3\lambda^2-4\lambda-4+(3\lambda-4)x\right]
|\psi_{\ell m k}|^2\ge0,
\tag{10}
\]
because \(\lambda\ge2\). For the toroidal coefficient,
\[
D_t-xL_t
=\lambda\left(\lambda-\frac43\right)|\chi_{\ell m k}|^2\ge0.
\tag{11}
\]
Parseval therefore yields the first coercive estimate:
\[
\boxed{\quad
\mathcal D(G)\ge
\|\partial_\xi G\|_{L^2((0,\Lambda)\times S^2)}^2.
\quad}
\tag{12}
\]
In particular, a small Hodge excess forces the log-radius dependence to be small in \(L^2\).

The only zero-defect mode in (9) is poloidal \(\ell=1\), \(k=0\). For \(\ell\ge2\), the poloidal ratio satisfies
\[
\frac{M_p}{L_p}-\frac43\ge\frac{80}{21}.
\tag{13}
\]
For every toroidal mode,
\[
\frac{M_t}{L_t}-\frac43
=\lambda-\frac43+x\ge\frac23.
\tag{14}
\]
For poloidal \(\ell=1\) with \(k\ne0\),
\[
\frac{M_p}{L_p}-\frac43
=\frac{x(11+3x)}{3(3+x)}\ge x.
\tag{15}
\]
## 5. Floquet gap away from the rotation-invariant Stokeslet

Let \(\vartheta_Q\in[0,\pi]\) be the principal rotation angle of \(Q\). Define the smallest nonzero Floquet frequency in the degree-one poloidal sector by
\[
\kappa_Q=
\begin{cases}
2\pi/\Lambda,&Q=I,\\
\vartheta_Q/\Lambda,&Q\ne I.
\end{cases}
\tag{16}
\]
For \(Q\ne I\), the degree-one representation has eigenphases
\(0,\pm\vartheta_Q\); its zero-frequency mode is exactly the vector fixed by \(Q\). For \(Q=I\), all three degree-one poloidal modes are zero-frequency modes.

Let
\[
\mathcal E_Q=
\left\{A_b(\theta)=b+(b\cdot\theta)\theta:
b\in\mathbb R^3,\ Qb=b\right\},
\]
viewed as fields constant in \(\xi\), and let \(\Pi_Q\) be the \(L^2((0,\Lambda)\times S^2)\) orthogonal projection onto this finite-dimensional space.

Equations (13)–(15), together with the Floquet frequency gap, imply
\[
\boxed{\quad
\mathcal D(G)\ge c_Q
\|G-\Pi_QG\|_{L^2((0,\Lambda)\times S^2)}^2,
\qquad
c_Q=\min\left\{\frac23,\kappa_Q^2\right\}>0.
\quad}
\tag{17}
\]
Equality in \(\mathcal D(G)\ge0\) occurs precisely when
\[
G(\xi,\theta)=A_b(\theta),\qquad Qb=b.
\]
Thus for \(Q=I\) the nullspace is the full three-dimensional Stokeslet family; for a nontrivial rotation it is the one-dimensional Stokeslet family aligned with the rotation axis.

## 6. Consequence for DSS velocity tangents

The companion result DSS_VELOCITY_TANGENT_LIOUVILLE.md shows that a velocity blow-down tangent has the form
\[
A_\infty(s,\sigma,\theta)=G(\sigma-s/2,\theta)
\]
and inherits the twisted period (1). Whenever this tangent has the stated finite cylinder \(H^1\) regularity, (12) and (17) apply directly.

This upgrades the homogeneous spherical Hodge estimate in
DSS_TAIL_SPECTRAL_STABILITY_AND_ROTATION_AXIS.md to log-periodic velocity tangents. It gives a quantitative test for whether a candidate tail is close to a stationary Stokeslet or contains substantial log-radius oscillation.
## 7. Scope and remaining obligations

1. This is a kinematic inequality for divergence-free log-periodic tails. It does not construct such a tail or show that a Navier–Stokes profile has a nonzero tangent.
2. The weak blow-down theorem supplies local \(W^{1,\infty}\) bounds under its hypotheses, which are stronger than the finite-cylinder \(H^1\) regularity used here. The actual candidate profile must still be checked against those hypotheses.
3. The Floquet decomposition uses the standard unitary rotation representation on vector spherical harmonics. The proof of (6) should be retained when formalizing the result.
4. The inequality does not by itself imply a contradiction with the profile equation. The resonant log-periodic pressure identity shows that nonconstant fluxes cannot be discarded without a global pressure-matching argument.
5. The result does not establish finite-time blow-up or independently verify the Alpöge–Buckmaster certificate.

## 8. Reproduction

Run the following from the repository root:

    python3 -B -W error research/check_dss_log_periodic_hodge_gap.py
    PYTHONPATH=research python3 -m unittest research/test_dss_log_periodic_hodge_gap.py -v

The checker verifies the exact rational mode coefficients, defect factorization, and stated spectral gaps on representative modes. It does not prove Floquet completeness, Hodge decomposition, the DSS tangent theorem, or any PDE existence statement.

**Classification:** exact conditional spectral theorem and quantitative tail-structure improvement; not a blow-up proof.

## 9. Algebra behind the explicit gap constants

For poloidal modes the defect-to-kinetic ratio is
\[
\frac{M_p}{L_p}-\frac43
=\frac{3\lambda^2-4\lambda-4+(6\lambda-1)x+3x^2}
       {3(\lambda+1+x)}.
\]
When \(\lambda=2\), this equals
\[
\frac{x(11+3x)}{3(3+x)}\ge x,
\]
because \(11+3x\ge9+3x\). When \(\lambda\ge6\), subtracting \(80/21\) gives
\[
\frac{7\lambda^2-36\lambda-36+(14\lambda-29)x+7x^2}
     {7(\lambda+1+x)}\ge0.
\]
Indeed, \(7\lambda^2-36\lambda-36\) is zero at \(\lambda=6\) and increasing thereafter, while \(14\lambda-29>0\). For toroidal modes the ratio is exactly \(\lambda+x\), so its excess over \(4/3\) is at least \(2/3\).

These identities prove (13)–(15) without an asymptotic estimate. The only non-explicit input in (17) is the geometric Floquet frequency \(\kappa_Q\), which is determined by the DSS rotation and period.
