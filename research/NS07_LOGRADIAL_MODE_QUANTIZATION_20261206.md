# Log-radial mode quantization from the DSS rotational return

**Task:** NS-07-S10 (spectral basis for log-periodic tail)  
**Date:** 2026-12-06  
**Status:** exact representation-theoretic consequence of the DSS return, under a proper rotational return. It provides a Galerkin basis restriction, not a profile solution.

## 1. Twisted half-period relation

The log-radial tail from NS-07-S6 satisfies
\[
F(\xi,\theta)=QF(\xi+P/2,Q^{-1}\theta).
\tag{1.1}
\]
Define the rotation action on vector fields on the sphere by
\[
(\mathcal U_Q\Psi)(\theta)=Q\Psi(Q^{-1}\theta).
\]
Then (1.1) is
\[
F(\xi)=\mathcal U_QF(\xi+P/2).
\tag{1.2}
\]

Assume \(Q\in SO(3)\) is a rotation by angle \(\alpha\) about the \(z\)-axis. Choose vector spherical harmonics that diagonalize \(\mathcal U_Q\). For a mode \(\Psi_{\ell m}\) with
\[
\mathcal U_Q\Psi_{\ell m}=e^{im\alpha}\Psi_{\ell m},
\]
write its coefficient in \(F\) as \(f_{\ell m}(\xi)\). Equation (1.2) gives
\[
f_{\ell m}(\xi)=e^{im\alpha}f_{\ell m}(\xi+P/2),
\]
or
\[
f_{\ell m}(\xi+P/2)=e^{-im\alpha}f_{\ell m}(\xi).
\tag{1.3}
\]

## 2. Allowed log-radial frequencies

For a Fourier mode \(f_{\ell m}(\xi)=c_{\ell m}e^{i\omega\xi}\), (1.3) requires
\[
e^{i\omega P/2}=e^{-im\alpha}.
\]
Therefore
\[
\boxed{
\omega_{n,m}=\frac{4\pi n-2m\alpha}{P},
\qquad n\in\mathbb Z.
}
\tag{2.1}
\]
The rotational return shifts the log-radial Fourier lattice by an \(m\)-dependent phase. For \(Q=I\), \(\alpha=0\) and the frequencies reduce to \(4\pi n/P\), corresponding to period \(P/2\).

For a general proper rotation, this construction can be made in its axis-aligned spherical-harmonic basis. For a more general orthogonal return, diagonalize the induced finite-dimensional action on each spherical-harmonic subspace and use its eigenphases in place of \(m\alpha\).

## 3. Solenoidal coefficient constraints

The leading-tail divergence condition from NS-07-S6 is
\[
(1+\partial_\xi)F_r+
\operatorname{div}_{\mathbb S^2}F_{\tan}=0.
\tag{3.1}
\]
For a single log-radial mode \(e^{i\omega\xi}\), this becomes
\[
(1+i\omega)F_{r,\omega}
+\operatorname{div}_{\mathbb S^2}F_{\tan,\omega}=0.
\tag{3.2}
\]
Expanding the tangential component in gradient and divergence-free vector spherical harmonics turns (3.2) into an algebraic relation among the radial and poloidal coefficients at each \((\ell,m,n)\). Toroidal modes satisfy the angular-divergence part automatically.

Thus the DSS return and solenoidal constraint jointly remove inadmissible log-radial/angular modes before nonlinear Galerkin assembly.

## 4. Candidate-search implications

A finite candidate search can now:
1. choose a trial return angle \(\alpha\) and period \(P\);
2. retain only frequencies (2.1) for each azimuthal mode;
3. enforce (3.2) coefficient-by-coefficient;
4. impose reality conditions by pairing conjugate \((m,n)\) modes;
5. assemble the nonlinear profile residual on the reduced basis;
6. validate approximate coefficients with interval arithmetic and a functional-analytic existence theorem.

This is a structural reduction in the search space, not evidence that the reduced nonlinear system has a nonzero solution.

## 5. Evidence boundary

The mode quantization follows algebraically from the twisted DSS return. The existence and regularity of the log-radial tail, the differentiated solenoidal limit, and the nonlinear profile solution remain separate proof obligations. No P=NP implication or finite-energy blow-up result is claimed.
