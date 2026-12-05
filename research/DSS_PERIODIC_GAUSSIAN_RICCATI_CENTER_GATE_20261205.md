# Periodic Gaussian Riccati width and center-defect DSS gate

Date: 2026-12-05. Status: conditional mathematical exclusion / residual bound, not a construction of a profile or blow-up. Extends PR #557, DSS_GAUSSIAN_VORTICITY_MATRIX_GATE_20261205.md. Branch base 85b5f82c7339f4df9cfc797596dfa188d9bef1bb, observed via GraphQL. A targeted main-tree filename and recent open-PR check found no competing Gaussian center-defect/Riccati-width result; no exhaustive overlap audit.

## Setup: arbitrary periodic center

Use the backward similarity conventions of PR #557. Let U be a smooth divergence-free L-periodic profile, Omega=curl U, with polynomial growth of the needed fields and derivatives (or sufficient weighted integrability). Let c(s) be ANY C1 periodic center, not necessarily a characteristic. Set r=y-c(s), V(r,s)=Omega(c+r,s), W=U(c+r,s)-U(c,s), h(s)=c/2+U(c,s)-c'. Then the moving transport drift is r/2+W+h. Let R denote the vorticity equation residual in these coordinates, with sign as in PR #557. Let sigma(s) bound the largest eigenvalue of sym grad U, and assume the radial bound
r dot W >= -kappa(s)|r|^2,
with kappa>=0 continuous periodic. Write d(s)=1/2-kappa(s). Only mean d>0 is required, not pointwise d>0.

For a positive C1 periodic width a(s), put rho=exp(-a(s)|r|^2), E=int rho |V|^2, D=int rho |grad V|^2, F=||R||_{L2(rho)} and beta=|int rho V|^2/(E int rho) when E>0. Assume E>0 for the phase-log argument. All period means below are uniform in s. Gaussian integration by parts as in PR #557 gives exactly
(1/2)E'+(1/4+3nu a)E+nu D+int rho |V|^2 delta = int rho V dot S V + int rho V dot R,
delta=a(r dot W+kappa |r|^2)+[a'/2+a d-2nu a^2]|r|^2+a r dot h.
The extra linear term a r dot h is essential; simply selecting a periodic center does not make it zero.

## Positive periodic Riccati width

Let D0=int_0^L d(s)ds>0. Define
b(s)=4nu int_0^infinity exp(-2 int_0^t d(s+r)dr)dt
=4nu [int_0^L exp(-2 int_0^t d(s+r)dr)dt]/[1-exp(-2D0)].
The series decomposition gives convergence, positivity, periodicity, and the differential equation b'=2d b-4nu (differentiate the future integral written with lower limit s). Uniqueness among periodic solutions follows because the homogeneous multiplier exp(2D0)>1. Thus a_*=1/b is the unique positive periodic solution of a_*'=4nu a_*^2-2d a_*. Integrating its logarithmic derivative gives mean a_*=mean d/(2nu). This remains valid when d(s) changes sign. If mean d<=0, the integrated log equation excludes a positive periodic solution of this exact Riccati equation.

For example take a_*=2+cos(s), nu=1/100 and d=2nu a_*-a_*'/(2a_*). The mean d=1/25, but d(3pi/2)=-21/100. This is an abstract width example, not a claimed velocity profile.

## Exact center-defect penalty

For 0<theta<1 choose a=theta a_*. The quadratic coefficient becomes
q=a'/2+a d-2nu a^2=2nu theta(1-theta)a_*^2>0.
The radial hypothesis and completion of the square give
delta >= q|r|^2+a r dot h >= -a^2 |h|^2/(4q)=-theta |h|^2/[8nu(1-theta)].
The final penalty is independent of the phase-dependent width and sharp for the unconstrained quadratic at r=-a h/(2q). With nu D>=2nu a(1-beta)E, dividing the energy inequality by E gives
(1/2)(log E)' + 1/4+nu a(5-2beta) <= sigma + theta |h|^2/[8nu(1-theta)] + F/sqrt(E).
Integrate over a period. In particular, let H=mean |h|^2, and let B be a bound on the a_*-weighted phase mean of beta for the widths being considered: int a_* beta / int a_* <= B. The uniform choice B=1 is unconditional; B=0 can follow from an independently verified vanishing Gaussian mean. If R=0, then
mean sigma >= 1/4+K theta-L0 theta/(1-theta),
K=(5-2B)mean d/2, L0=H/(8nu).
For approximate profiles retain mean F/sqrt(E) on the right of the pre-integration inequality, or add it to mean sigma in the last bound for the fixed theta.

## Sharp optimization

Suppose B is uniform for all theta in (0,1), or use B=1. Then for K>0, L0>=0,
sup_{0<theta<1} [K theta-L0 theta/(1-theta)]=[max(sqrt(K)-sqrt(L0),0)]^2.
When 0<L0<K, theta*=1-sqrt(L0/K) attains it; set x=1-theta and observe that the gap equals (sqrt(K)*x-sqrt(L0))^2/x. If L0>=K the supremum is 0 as theta tends to zero. For L0=0 the supremum is K as theta tends to 1; with h identically zero theta=1 is directly allowed. Therefore every exact nonzero profile under the hypotheses obeys
mean sigma >= 1/4+[max(sqrt((5-2B)mean d/2)-sqrt(H/(8nu)),0)]^2.
For a nonuniform beta bound, use the unoptimized fixed-width inequality instead. A strict failure of the necessary bound rules out the specified exact candidate, but not profiles outside its assumptions. It does not prove existence, stability, or physical finite-energy reconstruction.

## Matrix form for future interval verification

For a general symmetric SPD A(s), if r^T A W>=-r^T Bmat(s)r for symmetric Bmat and Q=A'/2+A/2-2nu A^2-Bmat is positive definite, the extra center term is r^T A h. The exact global quadratic lower bound is -h^T A Q^(-1) A h/4, by completing the square with Q. This can be evaluated with a verified interval SPD solve. In the semidefinite case use the pseudoinverse only if A h belongs to range(Q); otherwise the unconstrained quadratic is unbounded below. No claim of solvability of a general matrix Riccati equation is made.

## Validation and scope

Exact-rational algebra checks: 108 scaled Riccati margin parameter choices, 1296 square-completion checks, 45 optimizer-gap checks and 36 boundary cases. The exact checker runs in local analysis, not a fleet job. These tests verify algebra, not the analytic hypotheses or a PDE certificate. Do not use a point sample to certify a global radial bound. For an executable candidate test, enclose d, h, sigma, weighted moments and residual/tail integrals over the full phase period with outward rounding. No worker dispatch, no Lean build, no claim of blow-up.
