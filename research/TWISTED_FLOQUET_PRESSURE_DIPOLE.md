# Uniform pressure-dipole control for rotational Floquet tails

**Date:** 2026-12-05
**Status:** conditional exact mode identity and uniform angular-stress bound
**Purpose:** close the rotational/Floquet-twist gap left by the homogeneous and untwisted log-periodic pressure-dipole calculations.

## 1. Summary of the improvement

The degree-one pressure equation has a small Floquet denominator when a nontrivial rotation angle is small. If its source is treated as an arbitrary scalar forcing, the inverse estimate loses a factor proportional to the inverse Floquet frequency.

For Navier--Stokes pressure the source is not arbitrary:

\[
S=\partial_i\partial_j T_{ij},\qquad T=W\otimes W.
\]

For every complex-homogeneous stress mode of degree \(\beta\), the degree-one source moment contains the factor \(\beta+2\). The degree-one Laplacian multiplier contains exactly the same factor. They cancel.

Consequences:

1. The degree-one source vanishes at the sole homogeneous resonance \(\beta=-2\).
2. Every nonresonant complex-homogeneous mode has a pressure coefficient with no \(1/|\kappa|\) loss.
3. The modewise pressure bound is uniform in the Floquet frequency, logarithmic period, and rotation angle.
4. A harmonic \(r^{-2}\) dipole can remain at the resonant mode. Its coefficient is not determined by the local Poisson equation; the canonical whole-space Riesz normalization fixes it.

This extends the homogeneous-stress cancellation in PR #135 and complements the global Riesz-moment formula in PR #138. It addresses the rotational/Floquet gap identified by the weak DSS tangent analysis, subject to a strong leading-stress expansion.

## 2. Complex-homogeneous double-divergence identity

Let \(\beta\in\mathbb C\), and let a smooth tensor field on \(\mathbb R^3\setminus\{0\}\) have the form

\[
T_{ij}(r,\theta)=r^\beta A_{ij}(\theta).
\]

Set

\[
G_i=\partial_jT_{ij}=r^{\beta-1}g_i(\theta),
\qquad
S=\partial_iG_i=r^{\beta-2}F(\theta).
\]

Define the angular moment vectors

\[
a_k=\int_{S^2}A_{kj}(\theta)\theta_j\,d\omega,
\qquad
b_k=\int_{S^2}\theta_k\,g_j(\theta)\theta_j\,d\omega.
\]

**Lemma.** If \(\beta\ne-2\), then

\[
\boxed{
\int_{S^2}\theta_kF(\theta)\,d\omega
=(\beta+2)(b_k-a_k).
}
\tag{1}
\]

**Proof.** Integrate over the annulus \(\mathcal A_{r_0,r_1}=\{r_0<|x|<r_1\}\). The first divergence theorem gives

\[
\begin{aligned}
\int_{\mathcal A_{r_0,r_1}}G_i\,dx
&=\int_{\partial\mathcal A_{r_0,r_1}}T_{ij}n_j\,dS\\
&=(r_1^{\beta+2}-r_0^{\beta+2})a_i.
\end{aligned}
\]

Direct radial integration gives

\[
\int_{\mathcal A_{r_0,r_1}}G_i\,dx
=\frac{r_1^{\beta+2}-r_0^{\beta+2}}{\beta+2}
\int_{S^2}g_i\,d\omega.
\]

Choose radii for which the common radial factor is nonzero. It follows that

\[
\int_{S^2}g_i\,d\omega=(\beta+2)a_i.
\tag{2}
\]

A second integration by parts yields

\[
\int_{\mathcal A_{r_0,r_1}}x_kS\,dx
=
\int_{\partial\mathcal A_{r_0,r_1}}x_kG\cdot n\,dS
-
\int_{\mathcal A_{r_0,r_1}}G_k\,dx.
\]

The two terms on the right are respectively

\[
(r_1^{\beta+2}-r_0^{\beta+2})b_k,
\qquad
(r_1^{\beta+2}-r_0^{\beta+2})a_k,
\]

where the second identity uses (2). Direct integration of the left side gives

\[
\frac{r_1^{\beta+2}-r_0^{\beta+2}}{\beta+2}
\int_{S^2}\theta_kF\,d\omega.
\]

Cancelling the radial factor proves (1). \(\square\)

At \(\beta=-2\), the annular homogeneous-stress lemma of PR #135 gives the limiting statement directly:

\[
\boxed{\int_{S^2}\theta_kF\,d\omega=0.}
\tag{3}
\]

Thus the degree-one source vanishes at the homogeneous resonance.

## 3. Cancellation with the degree-one pressure multiplier

The canonical pressure equation is

\[
\Delta q=-S.
\]

For a degree-one pressure mode

\[
q_1(r,\theta)=r^\beta p\cdot\theta,
\]

the spherical Laplacian identity gives

\[
\Delta q_1
=r^{\beta-2}\big(\beta(\beta+1)-2\big)p\cdot\theta
=r^{\beta-2}(\beta+2)(\beta-1)p\cdot\theta.
\]

If \(\Pi_1F=c\cdot\theta\), orthogonality of the coordinate harmonics gives

\[
c_k=\frac{3}{4\pi}\int_{S^2}\theta_kF\,d\omega
=\frac{3}{4\pi}(\beta+2)(b_k-a_k).
\]

The equation \(\Delta q_1=-r^{\beta-2}\Pi_1F\) therefore becomes

\[
(\beta+2)(\beta-1)p
=-\frac{3}{4\pi}(\beta+2)(b-a).
\]

For \(\beta\ne-2\), cancel the common factor:

\[
\boxed{
p=\frac{3}{4\pi}\frac{b-a}{1-\beta}.
}
\tag{4}
\]

The apparent resonant factor has disappeared. The only exceptional case is \(\beta=-2\), where both the source projection and the Laplacian multiplier vanish. The local Poisson equation then leaves the harmonic dipole \(r^{-2}p\cdot\theta\) undetermined.

For the log-frequency mode \(\beta=-2+i\kappa\),

\[
|1-\beta|=\sqrt{9+\kappa^2},
\]

and hence

\[
\boxed{
|p|\le
\frac{3}{4\pi\sqrt{9+\kappa^2}}|b-a|.
}
\tag{5}
\]

In particular, there is no inverse-\(|\kappa|\) loss as \(\kappa\to0\).

## 4. A frequency-uniform bound in angular stress norms

The angular divergence representation is

\[
g_i=\beta A_{ij}\theta_j+(\operatorname{div}_{S^2}A)_i,
\]

where

\[
(\operatorname{div}_{S^2}A)_i
=\sum_{j=1}^3
(\delta_{jk}-\theta_j\theta_k)\partial_{\theta_k}A_{ij}.
\]

Consequently,

\[
|a|\le\|A\|_{L^1(S^2)},
\]

\[
|b|\le
|\beta|\|A\|_{L^1(S^2)}
+\|\operatorname{div}_{S^2}A\|_{L^1(S^2)}.
\]

Combining these estimates with (4),

\[
|p|
\le\frac{3}{4\pi|1-\beta|}
\left[
(|\beta|+1)\|A\|_{L^1}
+\|\operatorname{div}_{S^2}A\|_{L^1}
\right].
\tag{6}
\]

For \(\beta=-2+i\kappa\),

\[
|\beta|=\sqrt{4+\kappa^2}\le2+|\kappa|,
\qquad
|1-\beta|=\sqrt{9+\kappa^2}.
\]

The exact scalar inequality

\[
(3+x)^2\le2(9+x^2),\qquad x\ge0,
\]

therefore yields

\[
\boxed{
|p|
\le
\frac{3\sqrt2}{4\pi}\|A\|_{L^1(S^2)}
+
\frac{1}{4\pi}
\|\operatorname{div}_{S^2}A\|_{L^1(S^2)}.
}
\tag{7}
\]

This bound is independent of \(\kappa\), the log-period, and the rotation angle. It is a modewise estimate for the nonresonant degree-one pressure coefficient, not a bound on the full pressure or on the globally normalized resonant harmonic coefficient.

## 5. Explicit symmetric-tensor check

Take a fixed vector \(c\in\mathbb C^3\) and

\[
A_{ij}(\theta)=\theta_i c_j+\theta_j c_i.
\]

A direct spherical integration gives

\[
a=\frac{16\pi}{3}c,
\qquad
b=\frac{8\pi}{3}(\beta+1)c,
\]

so

\[
b-a=\frac{8\pi}{3}(\beta-1)c.
\]

Formula (4) gives

\[
\boxed{p=-2c\qquad(\beta\ne-2).}
\]

The source degree-one coefficient is proportional to \(\beta+2\), and vanishes at \(\beta=-2\). The nonresonant pressure coefficient remains finite and independent of the log-frequency, even as that frequency tends to zero. At the exact homogeneous exponent \(\beta=-2\), the local equation no longer determines the harmonic coefficient.

This is an algebraic example for a symmetric tensor; it is not asserted to be a positive rank-one stress or a Navier--Stokes profile.

## 6. Rotational Floquet decomposition

Let \(R=R_\alpha\) be a rotation about the third axis, with principal angle \(\alpha\in[0,\pi]\), and let \(L>0\). Suppose the leading stress has the relative-periodic form

\[
T(\rho+L,\theta)
=R\,T(\rho,R^{-1}\theta)R^T,
\qquad \rho=\log r.
\tag{8}
\]

The scalar pressure and its source inherit the corresponding scalar twist. On the degree-one spherical harmonics, the rotation representation has weights \(m=-1,0,1\). With the convention

\[
Y_{1,m}(R^{-1}\theta)=e^{-im\alpha}Y_{1,m}(\theta),
\]

the Floquet frequencies are

\[
\boxed{
\kappa_{n,m}=\frac{2\pi n-m\alpha}{L},
\qquad n\in\mathbb Z,\quad m\in\{-1,0,1\}.
}
\tag{9}
\]

Each mode is complex-homogeneous with exponent \(\beta=-2+i\kappa_{n,m}\). Therefore (4)--(7) apply mode by mode.

- If \(R\ne I\), the only zero-frequency degree-one mode is \((n,m)=(0,0)\), the component along the rotation axis.
- If \(R=I\), the three zero-frequency degree-one modes are all present.
- Every nonzero Floquet mode has the uniform pressure bound (7), including twists with arbitrarily small nonzero angle.
- The zero-frequency source projection vanishes by (3); it cannot force an \(r^{-2}\log r\) pressure dipole.

A harmonic \(r^{-2}d\cdot\theta\) term is compatible with (8) only when \(Rd=d\). Thus a nontrivial rotation leaves at most the axial harmonic dipole. The canonical whole-space Riesz normalization fixes its coefficient; it must not be set to zero as a local gauge choice.

This is the key improvement over the arbitrary-source inverse estimate in PR #135. That estimate sees a small Floquet denominator. The double-divergence identity supplies the matching small factor in the Navier--Stokes source, so the apparent loss cancels.

## 7. Relation to the DSS velocity tangent

The weak blow-down result in PR #88 gives a velocity tangent of the form

\[
A_\infty(s,\sigma,\theta)=G(\sigma-s/2,\theta),
\]

with

\[
G(\xi+S/2,\theta)=Q^{-1}G(\xi,Q\theta).
\]

Setting \(R=Q^{-1}\) and \(L=S/2\), the stress \(G\otimes G\), if it has a sufficiently strong asymptotic expansion, satisfies (8).

The present lemma therefore addresses the precise rotational/Floquet pressure resonance left open by the untwisted calculation. It does not require a lower bound on the rotation angle and does not introduce a small-angle inverse constant.

## 8. Resonant harmonic mode and Riesz normalization

The cancellation above determines the forced, nonresonant degree-one pressure modes. It does **not** determine the harmonic mode at \(\beta=-2\).

Under the stronger differentiated far-field assumptions in the separate Riesz-moment calculation (PR #138), the canonical whole-space normalization fixes

\[
\Pi_1 Q(\theta)=\frac{M\cdot\theta}{4\pi},
\qquad
M=-\int_{S^2}
\big(2fX+|A|^2\theta\big)\,d\omega,
\]

for a leading divergence-free velocity coefficient \(A=f\theta+X\). If a nontrivial twist is present, compatibility restricts the harmonic dipole vector to the rotation-fixed subspace. The global moment calculation, not the local homogeneous Poisson equation, determines its value.

## 9. Limitations and remaining proof obligations

This is a conditional pressure-mode theorem, not a blow-up proof.

It requires a strong twisted log-periodic expansion of the leading stress and enough angular regularity to justify the mode decomposition and annular integrations. The weak-* velocity/vorticity tangent results in PR #88 do not by themselves give strong convergence of the quadratic stress \(A_n\otimes A_n\). Weak-* convergence alone cannot be used to pass that product to the limit.

Still outstanding:

1. Prove strong stress compactness or a suitable compensated-compactness statement from the profile equation.
2. Verify that the actual candidate profile has the required derivative-level far-field expansion.
3. Evaluate the axial Riesz dipole moment using the actual profile/certificate.
4. Bound the pressure remainder after subtracting the twisted leading stress.
5. Reconcile these estimates with the paper's exact pressure normalization and stability argument.
6. Independently reproduce the external numerical certificate.

The result removes an algebraic Floquet-resonance obstruction once the leading stress expansion is available. It does not supply that expansion or verify the candidate profile.

## 10. Exact-rational regression

Run the checker with:

    python3 -B research/check_twisted_floquet_pressure_dipole.py

The checker uses only the Python standard library and exact rational arithmetic. It verifies:

- The factorization of the degree-one Laplacian eigenvalue.
- Cancellation of the \(\beta+2\) source factor against the pressure multiplier.
- The exact symmetric-tensor example.
- The zero-mode/resonant-mode classification for rational twists, including 19-fold and half-step examples.
- The uniform scalar inequality used in (7).

It does not verify the analytic annular identity, the candidate's far-field assumptions, or the missing external interval certificate.

## References and branch relation

- PR #135: https://github.com/MatthewUtzig/navier-stokes/pull/135
- PR #138: https://github.com/MatthewUtzig/navier-stokes/pull/138
- PR #88: https://github.com/MatthewUtzig/navier-stokes/pull/88
- Alpöge--Buckmaster, *Finite-time blow-up for the Navier--Stokes equations*, 20 November 2026.

**Scope:** a new conditional, frequency-uniform pressure-dipole lemma for rotational Floquet tails. It is not an unconditional Navier--Stokes blow-up result.
