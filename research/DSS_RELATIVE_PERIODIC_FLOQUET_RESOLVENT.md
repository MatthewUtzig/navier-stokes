# Relative-periodic DSS Floquet resolvent and rotational small divisors

Date: 2026-12-05
Parent: DSS_PROFILE_RECURRENCE_AND_PRESSURE_RESONANCE_SOLVABILITY_20261205.md
Status: exact finite-dimensional Floquet multiplier lemma; conditional on a relative-periodic coefficient equation and its unitary monodromy representation. Not a profile-existence or blow-up theorem.

## 1. Setup

Let V be a finite-dimensional complex Hilbert space, let R:V→V be unitary, let S>0, and set omega=2*pi/S. Suppose c and F solve

    partial_s c + lambda*c = F

and obey the same relative-periodic boundary condition

    c(s+S)=R c(s),        F(s+S)=R F(s).

Because R is unitary, choose an orthonormal eigenbasis v_j with

    R v_j = exp(2*pi*i*alpha_j) v_j,
    alpha_j in [-1/2,1/2).

The scalar coefficient along v_j is quasi-periodic, not ordinarily periodic.

## 2. Floquet Fourier representation

For each j, the quasi-periodic coefficient has the Floquet expansion

    c_j(s) = sum_{k in Z} c_{k,j} exp(i*omega*(k+alpha_j)*s),

and F_j has the same shifted frequencies. Substitution gives the exact mode equation

    (lambda + i*omega*(k+alpha_j))*c_{k,j} = F_{k,j}.       (1)

Thus, whenever the denominator is nonzero,

    |c_{k,j}|^2
      = |F_{k,j}|^2 / (lambda^2 + omega^2*(k+alpha_j)^2).

Define the twisted Sobolev norm by

    ||c||_(H^r_twisted)^2 = sum_(j,k) (1+omega^2*(k+alpha_j)^2)^r |c_(k,j)|^2.

The same definition applies to F. The shifted Sobolev weight cancels modewise in the resolvent estimate.

## 3. Sharp finite-dimensional resolvent bound

Write d(alpha)=dist(alpha,Z). On the full twisted-periodic space, if the denominator is nonzero for every j,k,

    ||c||_(H^r_twisted)
      <= C_(lambda,R) ||F||_(H^r_twisted),

where

    C_(lambda,R)
      = [ min_j { lambda^2 + omega^2*d(alpha_j)^2 } ]^(-1/2).       (2)

The constant is sharp: choose an eigenvector attaining the minimum and a temporal mode k nearest to -alpha_j.

Proof: diagonalize the unitary R. For each eigencomponent, multiplication by exp(-i*alpha_j*omega*s) converts the quasi-periodic coefficient into an S-periodic function. Its ordinary Fourier series gives (1). Taking absolute values, multiplying by the shifted Sobolev weight, and summing proves (2). A single minimizing mode gives equality.

The same mode identity also gives the derivative estimate

    ||partial_s c||_(H^r_twisted) <= ||F||_(H^r_twisted),

because |omega*(k+alpha_j)| / sqrt(lambda^2+omega^2*(k+alpha_j)^2) <= 1. Resonant zero modes have zero forcing and contribute no derivative.

If lambda is nonzero, C_(lambda,R) <= 1/|lambda|. If lambda=0, the bound is controlled entirely by the Floquet phase gap. In particular, an eigenphase close to 1 can produce a large response even though the coefficient is relative-periodic.

For R=I, every alpha_j is zero. On the full space, k=0 is the ordinary mean and the bound is 1/|lambda| when lambda is nonzero. After removing the stationary k=0 mode, the first nonzero frequency is omega and the familiar mean-zero constant (lambda^2+omega^2)^(-1/2) is recovered.

## 4. Resonant invariant subspace

A zero Floquet frequency occurs exactly when alpha_j is an integer modulo one and k=0. If lambda=0, equation (1) then requires

    F_(0,j)=0,

while c_(0,j) is free until a separate normalization, pressure condition, or matching constraint fixes it.

If lambda=0 and R has no eigenvalue 1, every Floquet frequency is nonzero and the finite-dimensional twisted-periodic equation has a unique inverse. Its norm is the reciprocal of the smallest phase gap times omega.

For estimates on the complement of the zero-frequency invariant modes, define the minimum over all remaining pairs (j,k). For an invariant eigenvector (alpha_j=0), the first retained frequencies are k=+/-1; for a non-invariant eigenvector, the nearest shifted frequency is omega*d(alpha_j).

## 5. Spatial rotations and angular small divisors

For a rotation through angle theta about a fixed axis, the degree-ell scalar spherical-harmonic block has weights m=-ell,...,ell and monodromy eigenvalues exp(i*m*theta). Thus

    alpha_m = m*theta/(2*pi) modulo Z,
    frequency_(k,m) = omega*(k + m*theta/(2*pi)).

The same representation-theoretic phase rule applies to each finite-dimensional irreducible angular block of vector or tensor coefficients, with its own integer weights.

Two consequences follow at the resonant similarity-drift degree:

- If theta/(2*pi)=p/q is rational in lowest terms and ell>=q, the weight m=q has trivial monodromy. At lambda=0 it contributes a resonant k=0 mode, whose forcing must satisfy the compatibility condition above.
- If theta/(2*pi) is irrational, Dirichlet approximation gives arbitrarily large |m| and integers k with |k + m*theta/(2*pi)| < 1/|m|. Hence the phase gap tends to zero as the angular cutoff grows. There is no uniform L2 angular resolvent bound at lambda=0 across all angular degrees.

For nonzero angular weights m, a Diophantine lower bound

    dist(m*theta/(2*pi), Z) >= gamma*|m|^(-tau)

implies a loss of at most tau angular derivatives in the lambda=0 estimate:

    ||c||_(H^r_s H^(sigma-tau)_angular)
      <= (gamma*omega)^(-1) ||F||_(H^r_s H^sigma_angular),

using the equivalent angular Fourier weight (1+|m|)^sigma. The m=0 block is handled separately: k=0 is the invariant resonance and k!=0 has gap omega. Liouville rotation angles need not satisfy any finite such loss. For lambda nonzero, the drift term supplies the uniform lower bound |lambda| and removes this small-divisor obstruction.

## 6. Pressure-resonance specialization

The current DSS coefficient-recurrence audit identifies a pressure resonance at radial order q and spherical-harmonic degree ell=2q+1. On that angular block, the constant angular eigenvalue cancels and the pressure operator reduces to

    L_q^(ell) = D_eta^2 - (3+4q)*D_eta
              = D_eta*(D_eta-(3+4q)).

If the relative-periodic monodromy on this block has eigenphase alpha_(ell,j), the Floquet frequencies are

    xi_(n,j) = omega_eta*(n+alpha_(ell,j)),
    omega_eta = 2*pi/tau.

The exact pressure multiplier is

    M_(q,n,j) = (i*xi)^2 - (3+4q)*i*xi
              = -xi^2 - i*(3+4q)*xi,

so for xi != 0,

    |M_(q,n,j)|^(-1)
      = 1 / ( |xi|*sqrt((3+4q)^2+xi^2) ).                 (3)

At xi=0 the operator has an exact kernel: the full pressure source must have zero projection onto that invariant angular mode, and the pressure coefficient is left for a separate normalization or matching condition. This is precisely the fixed-subspace compatibility condition in the full coefficient recurrence.

For a finite angular block, let delta_ell be the smallest nonzero shifted frequency. It is the minimum of omega_eta for invariant modes after deleting their n=0 mean, and omega_eta*d(alpha_(ell,j)) for non-invariant modes. Then the nonresonant pressure inverse is bounded sharply by

    ||L_q^(-1)|| <=
      1 / ( delta_ell*sqrt((3+4q)^2+delta_ell^2) ).

The first factor is the rotational small divisor; the second factor is the nonzero pressure-drift factor. As angular degree grows, delta_ell need not stay positive uniformly for irrational rotation angles. Therefore a finite-band pressure certificate does not automatically give an all-angular-mode estimate.

This connects the Floquet lemma directly to the coefficient recurrence and pressure-solvability audit: first certify the invariant-mode source projection is zero, then certify a positive phase gap for the retained modes. The complete quadratic source, not an isolated interaction, must be used.

## 7. Consequence for the DSS coefficient hierarchy

For homogeneous degree d, the similarity-drift eigenvalue is lambda_d=(d+1)/2. Therefore every nonresonant degree d != -1 has the robust bound 2/|d+1|, independent of the angular monodromy phase. The leading degree d=-1 is exactly the resonant case where rotational Floquet phases matter.

The ordinary periodic Fourier estimate corresponds to R=I. It must not be transferred unchanged to a relative-periodic coefficient in a rotating/co-moving representation. At degree -1, the invariant angular modes require compatibility and matching; non-invariant modes require a phase-gap or angular-regularity estimate.

This does not contradict the fixed-frame leading-tail rigidity argument: that argument uses its own differentiated asymptotics and pressure-harmonicity hypotheses. The present lemma identifies the additional spectral bookkeeping required when the relative-periodic return map is represented through Floquet phases. Whether pressure reconstruction and the divergence-free constraint eliminate the resonant angular modes is a separate PDE obligation.

## 8. Reproducibility and certificate recipe

Run:

    python3 -B research/check_dss_relative_periodic_floquet_resolvent.py

For a candidate profile, record the rotation matrix, its action on the chosen angular coefficient space, the certified eigenphase enclosures, the angular cutoff, and the smallest shifted frequency. Check resonant forcing compatibility before applying any inverse estimate. An interval certificate must bound the phase gap away from zero; floating-point eigenphases alone are not sufficient.

## Scope

This is an exact coefficient-level Floquet result. It does not establish a DSS profile, pressure matching, convergence of an angular expansion, a small-divisor bound for a particular candidate rotation, or finite-time Navier–Stokes blow-up.
