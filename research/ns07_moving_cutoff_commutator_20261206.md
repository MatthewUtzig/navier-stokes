# NS-07-S7: exact moving-cutoff commutator for radial homotopy potentials

**Status:** R1 exact identity under the stated smoothness hypotheses. This is a cutoff-calculus lemma, not a DSS profile construction, stability theorem, or Navier–Stokes blow-up result.

## 1. Setup

Let \(s\mapsto R(s)>0\) be \(C^1\), and set
\[
\rho=\frac{|y|}{R(s)},\qquad \chi_R(y,s)=\chi(\rho),
\]
where \(\chi\in C^\infty([0,\infty))\) is radial and constant near the origin. Write
\[
a(s)=\frac{R'(s)}{R(s)},\qquad e_r=\frac{y}{|y|}\quad(y\ne0).
\]
For the exponential schedule \(R(s)=R_0e^{\alpha s}\), \(a(s)=\alpha\).

Let \(A(s,y)\) be a smooth scalar, vector, or tensor field, and consider the componentwise advection-diffusion operator
\[
\mathcal L_b A=\partial_s A+b(s,y)\cdot\nabla A-\nu\Delta A+C(s,y)A,
\]
where \(C\) is any linear pointwise multiplication operator. Since \(\chi_R\) is scalar, it commutes with \(C\).

## 2. Exact radial derivatives

For \(y\ne0\),
\[
\partial_s\chi_R=-a(s)\rho\chi'(\rho),
\qquad
\nabla\chi_R=\frac{\chi'(\rho)}{R(s)}e_r,
\]
and in three dimensions
\[
\Delta\chi_R=\frac1{R(s)^2}
\left(\chi''(\rho)+\frac2\rho\chi'(\rho)\right).
\]
The expressions extend smoothly across the origin because \(\chi\) is constant near zero.

For the similarity drift \(b_0(y)=y/2\),
\[
b_0\cdot\nabla\chi_R=\frac12\rho\chi'(\rho).
\]
Thus the combined moving-cutoff/similarity-drift coefficient is exactly
\[
(\partial_s+b_0\cdot\nabla)\chi_R
=\left(\frac12-a(s)\right)\rho\chi'(\rho).
\]
In particular, the first-order radial transport term cancels when \(a=1/2\), i.e. \(R(s)=R_0e^{s/2}\). This cancellation does **not** cancel the diffusion commutator or the transport by the profile velocity.

## 3. Exact commutator identity

The product rule gives
\[
\boxed{
\mathcal L_b(\chi_R A)-\chi_R\mathcal L_b A
=
\left(\partial_s\chi_R+b\cdot\nabla\chi_R-\nu\Delta\chi_R\right)A
-2\nu\,\nabla\chi_R\cdot\nabla A.
}
\]
For \(b=y/2+U(s,y)\), this becomes
\[
\boxed{
\begin{aligned}
[\mathcal L_b,\chi_R]A
={}&\left[
\left(\frac12-a(s)\right)\rho\chi'(\rho)
+\frac{\chi'(\rho)}{R(s)}U\cdot e_r\right.\\
&\left.\quad-\frac{\nu}{R(s)^2}
\left(\chi''(\rho)+\frac2\rho\chi'(\rho)\right)
\right]A\\
&-\frac{2\nu\chi'(\rho)}{R(s)}\,e_r\cdot\nabla A.
\end{aligned}
}
\]
All terms are supported in the transition annulus on which \(\chi'\) or \(\chi''\) is nonzero. If \(\chi=1\) on \([0,1]\) and \(\chi=0\) on \([2,\infty)\), the commutator is supported in \(R(s)\le |y|\le2R(s)\).

## 4. Consequence for a radial-homotopy solenoidal cutoff

If \(W=\nabla\times A\), define
\[
W_R=\nabla\times(\chi_R A)
=\chi_R W+\nabla\chi_R\times A.
\]
Then \(\nabla\cdot W_R=0\) identically, and
\[
\partial_s W_R
=\nabla\times\left(\chi_R\partial_s A+
(\partial_s\chi_R)A\right).
\]
The extra term \(\nabla\times((\partial_s\chi_R)A)\) is the exact moving-boundary contribution. It must be retained when differentiating a time-dependent cutoff; treating \(R\) as fixed drops it.

The commutator formula above applies directly to the potential equation before taking curl. Taking curl then preserves the identity distributionally under the stated smoothness/decay assumptions. It does not by itself control the Leray pressure projection: multiplication by \(\chi_R\) does not commute with the nonlocal Leray projector. The pressure/gradient-pressure correction remains a separate obligation.

## 5. What this closes and what it does not

This calculation closes the algebraic moving-cutoff derivative and the componentwise advection-diffusion commutator for a prescribed smooth potential. It gives the exact coefficient needed to choose a radius schedule and exposes the profile-transport, diffusion, and gradient-potential terms that must be estimated on the transition annulus.

It does **not** establish any of the following:

1. Existence or nontriviality of the underlying DSS profile.
2. Bounds on \(A\), \(\nabla A\), or \(\partial_s A\) uniform in the similarity phase.
3. A bound for the nonlocal pressure/Leray commutator.
4. Smallness of the full nonlinear cutoff residual in a stability space.
5. A stable-manifold or localization theorem.
6. Finite-energy smooth initial data producing blow-up.

## 6. Next proof obligations

For the NS-07-S6 construction, the next rigorous steps are:

- Prove phase-uniform annular bounds for \(A\) and \(\nabla A\) from the actual profile tail assumptions.
- Estimate the displayed commutator in the precise norm used by the linearized inverse/stability theorem, keeping the \(R^{-1}\), \(R^{-2}\), and profile-transport contributions separate.
- Derive the pressure correction from the Leray projection rather than assuming it is local.
- Include the curl of \((\partial_s\chi_R)A\) in the time-dependent solenoidal field residual.
- Check the chosen \(a(s)\) against the physical-to-similarity rescaling and all time-uniform localization requirements.

**Evidence label:** exact product-rule identity; all profile-dependent estimates and blow-up implications remain open.
