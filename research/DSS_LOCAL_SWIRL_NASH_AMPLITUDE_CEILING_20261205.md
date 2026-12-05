# Drift-independent angular-momentum smoothing and local DSS amplitude ceiling

Date: 2026-12-05. Conditional analytic result and exact algebraic tests.
Depends on DSS_SIGN_CHANGING_ABSOLUTE_SWIRL_BUDGET_20261205.md (PR #502).
Unlike its global-tail obstruction, the following supplies a test for the
amplitude of a candidate profile on a fixed similarity core. No profile or
blow-up solution is constructed.

## 1. Hypotheses and angular-momentum energy identity

Let u be a smooth axisymmetric unforced Navier–Stokes solution on R^3 with
viscosity nu>0, bounded on each compact time slab [0,b], b<T.
Let Gamma=r u_theta, M0=||Gamma(0)||_1<infinity,
G0=||Gamma(0)||_infinity<infinity. No fixed sign is required.
By the weighted Kato argument of PR #502, ||Gamma(t)||_1 <= M0.

Also ||Gamma(t)||_infinity <= G0. For completeness, on any compact time
slab with ||u||_infinity <= B, the functions
G0+epsilon exp(ct)(1+|x|^2) are supersolutions of
Gamma_t+u.grad Gamma=nu(Delta Gamma-(2/r)Gamma_r) for c>B+2nu.
Indeed (Delta-2/r d_r)|x|^2=2 and 2u.x >= -B(1+|x|^2).
They dominate both Gamma and -Gamma initially, at the axis and on a
sufficiently large outer sphere, since |Gamma|<=r B. Apply the scalar
maximum principle away from the axis (then let the inner cylinder radius
decrease to zero, using smooth axis regularity), and send epsilon to zero.

For every even integer q>=2 we have
    Z_q(t)=integral |Gamma|^q,
    Z_q(b)+[4 nu(q-1)/q] integral_a^b ||grad |Gamma|^(q/2)||_2^2 dt
       = Z_q(a),     0<=a<=b<T.
Proof: multiply the scalar equation by q Gamma^(q-1) w_R with the radial
weight from PR #502, first using compact cutoffs and integrating by parts.
The exact weighted identity has the right side
integral |Gamma|^q [u.grad w_R+nu(Delta w_R+(2/r)(w_R)_r)].
The axis boundary terms vanish by Gamma=O(r^2). The absolute values of
the weight derivative ratios are bounded by O(1/R) and O(1/R^2).
Because ||Gamma||_1 and ||Gamma||_infinity are uniformly bounded,
Z_q is uniformly integrable in time on the slab; the right side integrated
in time tends to zero. Monotone convergence on the nonnegative dissipation
and the endpoints yields the stated identity. In particular every even
q norm is nonincreasing. The case q=1 is the previous Kato inequality.

## 2. Explicit Nash inequality (elementary Fourier proof)

Use Fourier convention hat f(xi)=integral exp(-i x.xi) f(x) dx.
For f in L1 intersect H1 on R^3 set M=||f||_1, Z=||f||_2^2,
D=||grad f||_2^2. Plancherel and |hat f|<=M give, for rho>0,
    Z <= M^2 rho^3/(6 pi^2) + D/rho^2.
For nonzero f choose rho^3=12 pi^2 Z/(5 M^2); the low-frequency term
is exactly 2Z/5. It follows that
    D >= K Z^(5/3)/M^(4/3),
    K=(3/5)(12 pi^2/5)^(2/3).
The 2/5 split maximizes the lower bound over a single cutoff radius
(differentiate a^(2/3)(1-a), 0<a<1). This is the optimized elementary
Fourier-split constant, not a claim to the sharp Nash constant.

## 3. Time-dependent L2 and Linfinity budgets

Let p=2^j, j>=0, so p=1 or an even integer. For f=|Gamma|^p,
M=Z_p, Z=Z_(2p). Use the energy identity at q=2p, the Nash inequality
at almost every time, and Z_p(t)<=Z_p(a) (Kato when p=1). This gives
    Z_(2p)' <= -2 nu (2-1/p) K Z_(2p)^(5/3)/Z_p(a)^(4/3).
When Z_p(a)=0, Gamma vanishes at later times by contraction. Otherwise
integrate the scalar differential inequality on the positive set, noting
that hitting zero forces all later norms to vanish. Dropping the nonnegative
initial inverse-power term gives
    ||Gamma(b)||_(2p)
       <= [A nu (b-a) (2-1/p)]^(-3/(4p)) ||Gamma(a)||_p,
    A=4K/3=(4/5)(12 pi^2/5)^(2/3).

In particular,
    ||Gamma(t)||_2^2 <= [25 sqrt(5)/(96 pi^2)] M0^2/(nu t)^(3/2).

To obtain Linfinity, take t_j=t(1-2^(-j)), j>=0. The j-th step uses
p=2^j and delta_j=t/2^(j+1). Dropping the improvement factor (2-1/p)>=1,
iterate the displayed estimate and use L^(2^n) contraction from t_n to t.
The sums of exponents are
    sum_(j>=0) 3/(4*2^j) = 3/2,
    sum_(j>=0) 3(j+1)/(4*2^j) = 3.
Since Gamma(t) is bounded and integrable, its L^(2^n) norm tends to its
Linfinity norm. Hence
    ||Gamma(t)||_infinity <= C M0/(nu t)^(3/2),
    C=8 A^(-3/2)=25 sqrt(5)/(12 pi^2).

One may improve C by the exact convergent factor
    product_(j>=0) (2-2^(-j))^(-3/(4*2^j)).
For example this factor is at most (3/2)^(-3/4), since j>=1 factors
have bases >=3/2 and their exponents sum to 3/4. We retain the simpler
explicit C for the necessary bounds below.

## 4. A localized tracking obstruction, without a far-field assumption

In backward similarity variables U(s,y)=sqrt(tau)u(T-tau,sqrt(tau)y),
tau=exp(-s), write r_y for the cylindrical radius in y.
The angular momentum is scale invariant: Gamma(t,sqrt(tau)y)=r_y U_theta(s,y).
Define
    H(t)=min(G0, C M0/(nu t)^(3/2)), t>0.
For ANY candidate axisymmetric profile W and any bounded similarity region
K, any 1<=p<=infinity, the pointwise amplitude ceiling implies
    ||r_y(U_theta-W_theta)||_(Lp(K))
       >= || [r_y |W_theta|-H(t)]_+ ||_(Lp(K)).
This is a local inequality and does not require a global tail or a positive
far-field trace. If along some sequence t_n approaching T the weighted
tracking error tends to zero on K and W(s_n) tends to W_* in the same
weighted Lp norm, the right side converges by the Lipschitz property of
positive part to ||[r_y|W_*theta|-H(T)]_+||_(Lp(K)).
Thus ||r_y W_*theta||_(Linfinity(K)) <= H(T).
The phase limit is automatic, for example, for exact periodic W sampled
at one fixed phase. For a nonzero profile core amplitude h>0, this imposes
    h <= G0,
    T <= nu^(-1) (C M0/h)^(2/3).
These are necessary, not sufficient, conditions. They can reject a
proposed localized swirl-profile matching with inadequate initial angular
momentum or excessive proposed blow-up time. The bounds do not establish
a favorable strain sign, a nonzero profile, its attraction, or a singularity.

## 5. Validation boundary

The companion standard-library Fraction tests check the optimized
Fourier split, algebraic constant identities, dyadic sums, and the extra
product-factor exponent. They are not a numerical or formal PDE proof.
