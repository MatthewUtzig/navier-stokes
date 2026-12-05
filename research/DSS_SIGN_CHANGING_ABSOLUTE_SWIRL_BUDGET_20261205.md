# Sign-changing angular momentum: absolute-budget DSS tracking obstruction

Date: 2026-12-05. Evidence: conditional analytic result; algebraic regression only.
Extends DSS_AXISYMMETRIC_SWIRL_L1_TOROIDAL_EXCLUSION.md beyond one-sign swirl.
It is not a profile existence theorem, a numerical blow-up certificate, or a
proof of unforced finite-time singularity.

## 1. Absolute angular-momentum contraction without a sign assumption

Let u be a smooth axisymmetric unforced Navier–Stokes solution on R^3 for
0 <= t < T, viscosity nu > 0, with u bounded on each compact time slab.
Write r for cylindrical radius, u_theta for azimuthal velocity, and
Gamma = r u_theta. Assume M0 = integral_R^3 |Gamma(0,x)| dx < infinity.
No integrability of Gamma at later times and no one-sign assumption are needed.

The scalar equation away from the axis is
    Gamma_t + u.grad Gamma = nu (Delta Gamma - (2/r) Gamma_r).
Axis regularity gives Gamma = O(r^2), Gamma_r = O(r) locally. Kato's inequality
(obtained using convex smooth approximations of absolute value) gives
    d_t |Gamma| + u.grad |Gamma| <= nu (Delta |Gamma| - (2/r) d_r |Gamma|).
When tested against a nonnegative smooth axisymmetric function w with compact
support, integration in the physical measure 2*pi*r dr dz gives
    d_t integral |Gamma| w <= integral |Gamma| [u.grad w
                                 + nu (Delta w + (2/r) w_r)].
Indeed the adjoint radial term follows by integrating -2 d_r |Gamma| in dr;
the boundary term vanishes at r=0 because Gamma=O(r^2). The Laplacian boundary
terms vanish there as well. These integrations can first be made with a
cylindrical axis cutoff and then passed to zero using the stated local bounds.
The inequality holds in time distributions (and in its integrated form).

Use w_R(x) = (1+|x|^2/R^2)^(-3), q=|x|^2/R^2. On a compact time slab,
|Gamma| <= r ||u||_infty, hence |Gamma| w_R is integrable, uniformly there.
Approximate w_R by smooth compact radial cutoffs; terms involving cutoff
derivatives tend to zero by this growth bound and decay of w_R. This makes
the preceding test legitimate before any unweighted L1 propagation is known.

Direct differentiation yields
    |grad w_R| / w_R = (6/R) sqrt(q)/(1+q) <= 3/R,
    (Delta w_R + (2/r) (w_R)_r)/w_R
             = (18q-30)/(R^2 (1+q)^2) <= 27/(16 R^2).
The last bound is exact, since
    (27/16)(1+q)^2 - (18q-30) = (27/16)(q-13/3)^2.
Consequently Gronwall yields for each t<T
    integral |Gamma(t)| w_R
       <= M0 exp[(3/R) integral_0^t ||u(a)||_infty da
                              + 27 nu t/(16 R^2)].
Monotone convergence as R tends to infinity proves

    M(t) = integral_R^3 r |u_theta(t,x)| dx <= M0.

Restarting the argument at any time gives M(t) <= M(a) for 0<=a<=t<T.
Signed angular momentum alone is insufficient for this conclusion: opposite
swirl lobes can have zero signed integral and positive absolute integral.

## 2. Quantitative finite-energy matching obstruction

Let tau=T-t=e^(-s), U(s,y)=sqrt(tau) u(t,sqrt(tau)y), and W(s,y)
be an axisymmetric candidate profile. Define the physical reconstruction
v(t,x)=tau^(-1/2) W(s,x/sqrt(tau)).
For some 1 <= p <= infinity, write p' for the conjugate exponent
(with endpoints p'=infinity or 1). On any fixed physical annulus A, Hölder
and the contraction give the exact necessary bound
    ||u(t)-v(t)||_{Lp(A)}
      >= [ integral_A r |v_theta(t)| dx - M0 ]_+ / ||r||_{Lp'(A)}.
This is a finite-time inequality, independent of a far-field expansion.

Suppose now W has a continuous log-periodic critical toroidal tail:
    W_theta(s,rho,theta)
      = rho^(-1) F(log rho - s/2,theta) + o(rho^(-1)),
uniformly in phase and angle, with F periodic in the first variable with
period L>0, and F not identically zero. Put lambda=exp(L), A_n =
{lambda^n < |x| < lambda^(n+1)}, n a nonnegative integer, and
    B = integral_{1<|x|<lambda} sin(theta) |F(log |x|,theta)| dx > 0,
    C_p = ||r||_{Lp'(A_0)} > 0.
The uniform tail expansion gives, on each fixed A_n, v_theta(t,x) ->
|x|^(-1) F(log |x|,theta) uniformly as t approaches T.
By discrete radial scaling,
    integral_A_n r |v_theta(t)| dx -> lambda^(3n) B,
    ||r||_{Lp'(A_n)} = lambda^(n(1+3/p')) C_p.
Therefore
    liminf_{t -> T} ||u(t)-v(t)||_{Lp(A_n)}
       >= (lambda^(3n) B - M0)_+ / (lambda^(n(1+3/p')) C_p).
Choose n with lambda^(3n) B > M0. This gives a strictly positive gap on
one fixed physical annulus even for sign-changing F. In similarity variables
the same bound reads
    liminf_{s -> infinity} exp[(1-3/p)s/2]
        ||U(s)-W(s)||_{Lp(e^(s/2) A_n)}
       >= (lambda^(3n) B - M0) / (lambda^(n(1+3/p')) C_p).
In particular, for p=6 a global o(exp(-s/4)) tracking error is impossible.
This also rules out distributional convergence of u_theta to the proposed
tail on every fixed physical annulus: the weighted L1 norm is lower
semicontinuous under distributional convergence, using compact smooth test
functions bounded in absolute value by r, and then exhausting the annulus.
For this dual argument one can first avoid the axis and then approach it.

## 3. Scope and proof relevance

The obstruction applies to arbitrary signs of initial swirl and to a
sign-changing log-periodic toroidal trace. It is independent of any assumed
future L1 bound on Gamma. It quantifies a necessary mismatch even on a
specified finite annulus whenever the reconstructed swirl exhausts the
initial absolute budget. A global finite-energy argument can independently
exclude sufficiently strong tracking of a full nonzero critical tail; this
is an additional swirl-specific conserved-budget obstruction, not a claim
that the preceding energy obstruction is weaker.

It does not exclude local core tracking on a smaller matching region,
subleading swirl, or a non-axisymmetric blow-up. No new PDE trajectory or
nonzero DSS profile has been constructed. The companion exact-arithmetic
tests check the weight constants and annular scaling only, not the PDE proof.
