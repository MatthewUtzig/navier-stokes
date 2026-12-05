# Finite-order rotation pressure-response bound from symmetry defect and Floquet gap

Date: 2026-12-05
Parents: QUANTITATIVE_FINITE_GROUP_PRESSURE_RESONANCE_DEFECT_20261205.md; DSS_RELATIVE_PERIODIC_FLOQUET_RESOLVENT.md
Status: exact conditional composition of two coefficient-level estimates; not a profile-existence or blow-up theorem.

## 1. Setup

Fix radial pressure order q>=0 and the resonant spherical-harmonic degree ell=2q+1. Let the complete quadratic pressure source be

    S_q(eta,theta) = sum_(a+b=q) tr(B_a(eta,theta) B_b(eta,theta)),

with every ordered pair included. On this resonant angular block, the pressure operator is

    L_q^(ell) = D_eta^2 - (3+4q) D_eta
              = D_eta*(D_eta-a_q),       a_q=3+4q.

Let R be a finite-order spatial rotation with R^N=I, and let G=<R> be its cyclic group. The group acts unitarily on the degree-ell harmonic space H_ell. Write P_G for the orthogonal projection onto the R-invariant subspace and P_perp=I-P_G.

The pressure equation and the monodromy decomposition are assumed to commute with this group action. This is automatic for the rotation-invariant pressure operator and the cyclic monodromy representation.

## 2. Source defect inherited from the finite-group estimate

For each coefficient define

    M_a = sup_(eta,theta) ||B_a(eta,theta)||_F,
    epsilon_(a,g) = sup_(eta,theta)
      ||B_a(eta,g*theta)-g*B_a(eta,theta)*g^T||_F.

The same pointwise three-term trace expansion used in the finite-group pressure-resonance estimate gives

    ||P_perp S_q(eta,.)||_(L2(S2))
      <= D_q,

where

    D_q = (1/N) sum_(g in G) sum_(a+b=q)
      [epsilon_(a,g)*M_b + M_a*epsilon_(b,g)
       + epsilon_(a,g)*epsilon_(b,g)].                    (1)

The uniform suprema make this a pointwise-in-eta bound, not merely a bound on the period average. Consequently, with normalized time measure on any full orbit period,

    ||P_perp S_q||_(L2_avg(eta;H_ell)) <= D_q.             (2)

To see the pointwise bound, write B_a(eta,g*theta)=g*B_a(eta,theta)*g^T+E_(a,g). Expand the trace difference into the three terms containing E_(a,g), E_(b,g), and their product. Frobenius Cauchy-Schwarz bounds them by epsilon_(a,g)*M_b, M_a*epsilon_(b,g), and epsilon_(a,g)*epsilon_(b,g). Averaging these differences over g gives (1), before any eta integration.

Equation (1) is a source bound only on the non-invariant component. It says nothing about P_G S_q.

Important frame condition: the epsilon values must be measured in the same coefficient frame in which the group action and pressure operator are represented. Relative periodicity alone, B_a(eta+tau,R theta)=R B_a(eta,theta) R^T, does not imply same-time approximate equivariance and must not be substituted for (1). If only relative periodicity is known, use a separately certified norm for P_perp S_q in (2).

## 3. Floquet gap on the non-invariant subspace

Let tau be the twisted period and omega=2*pi/tau. Since R^N=I, every monodromy eigenphase is alpha_j=j/N modulo one. On a non-invariant eigenmode j=1,...,N-1, the Floquet frequencies are

    xi_(n,j) = omega*(n+j/N),       n in Z.

Thus

    |xi_(n,j)| >= delta_N,       delta_N=omega/N.

If only a subset of phases occurs in H_ell, define the sharper actual gap

    delta_ell = omega*min_(j present, j != 0) dist(j/N,Z),

which satisfies delta_ell>=omega/N whenever the non-invariant subspace is nonempty. If no nontrivial phase occurs in H_ell, then P_perp H_ell={0} and the non-invariant response estimate is trivial.

For a Floquet mode exp(i*xi*eta), the pressure multiplier is

    M_(q,xi) = (i*xi)^2-a_q*i*xi
             = -xi^2-i*a_q*xi,

and

    |M_(q,xi)| = |xi|*sqrt(a_q^2+xi^2).

Therefore the inverse norm on the non-invariant subspace is bounded by

    C_(q,ell) =
      1/(delta_ell*sqrt(a_q^2+delta_ell^2)).               (3)

The coarser order-only bound is obtained by replacing delta_ell with omega/N.

## 4. Combined symmetry-defect / pressure-response theorem

Assume the invariant zero-frequency compatibility condition is treated separately. Then the non-invariant pressure coefficient satisfies

    ||P_perp G_q||_(L2_avg(eta;H_ell))
      <= C_(q,ell) ||P_perp S_q||_(L2_avg(eta;H_ell))
      <= D_q /
         (delta_ell*sqrt((3+4q)^2+delta_ell^2)).            (4)

In particular,

    ||P_perp G_q||_(L2_avg)
      <= N*D_q /
         (omega*sqrt((3+4q)^2+(omega/N)^2)).               (5)

This is a quantitative composition: the symmetry defect bounds the forbidden source component, while the Floquet gap bounds how strongly that component can appear in the pressure coefficient. The sharper delta_ell should be used whenever the actual representation spectrum is certified.

Proof of (4): diagonalize the unitary monodromy on P_perp H_ell and expand in its shifted Fourier modes. On every retained mode, the pressure coefficient equals the source coefficient divided by M_(q,xi), whose modulus is at least delta_ell*sqrt(a_q^2+delta_ell^2). Square, sum over modes, and apply Parseval to obtain the first inequality. Equation (2) gives the second. The estimate is sharp if the smallest phase gap is attained in the representation and the source is supported on that mode.

For a target pressure-response tolerance rho>0, a sufficient certificate condition is

    D_q <= rho*delta_ell*sqrt((3+4q)^2+delta_ell^2).       (6)

The squared form of (4) is entirely rational when the inputs are rational:

    ||P_perp G_q||^2
      <= D_q^2 /
         (delta_ell^2*((3+4q)^2+delta_ell^2)).

## 5. The invariant mode remains a hard solvability gate

On the invariant subspace, alpha=0. The n=0 Floquet mode has xi=0 and M_(q,0)=0. Hence the pressure equation requires

    P_G * (zero-Floquet coefficient of S_q) = 0.          (7)

The pressure coefficient in this kernel is not fixed by the differential operator and must be set by a separate normalization or matching condition.

Neither a small D_q nor the non-invariant estimate (4) proves (7). A small interval around zero is not proof of exact compatibility. The full quadratic source, including every ordered pair a+b=q, must be projected and checked.

For invariant modes with n!=0, |xi|>=omega and the pressure inverse has the ordinary nonzero-frequency bound 1/(omega*sqrt((3+4q)^2+omega^2)).

## 6. Exact relative periodicity versus approximate same-time symmetry

If the profile has exact relative periodicity with R^N=I, the full-orbit average over N*tau is R-invariant. This removes the non-invariant zero-Floquet average exactly. It does not make the time-dependent non-invariant source vanish: those modes can still be present at shifted frequencies and are controlled by (3) using a separately bounded source norm.

If, in addition, the coefficient fields have same-time approximate equivariance in the chosen frame, equation (1) supplies that source norm and yields (4). These are distinct inputs. Do not set D_q=0 merely because a profile is relative-periodic.

## 7. Certificate workflow

1. Identify the exact finite-order rotation R and its order N.
2. Compute the degree-ell representation and the actual nontrivial phase gap delta_ell.
3. Establish the complete source bounds M_a and same-time defects epsilon_(a,g), or provide an independent bound for P_perp S_q.
4. Evaluate D_q using all ordered pairs a+b=q.
5. Apply (4) to the non-invariant pressure response.
6. Independently prove the invariant compatibility condition (7).
7. Include angular/log-time truncation tails and outward-rounded eigenphase enclosures in any computer-assisted certificate.

## Scope

This result composes the finite-group symmetry-defect estimate with the relative-periodic pressure Floquet resolvent. It is conditional on the stated coefficient, frame, monodromy, and source bounds. It does not prove those bounds for a candidate profile, eliminate the invariant pressure mode, construct a DSS solution, or establish finite-time Navier-Stokes blow-up.
