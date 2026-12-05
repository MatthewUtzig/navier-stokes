# Physical low-frequency persistence and one-band spectral debt

Date: 2026-12-05. Classification: conditional physical PDE estimate and
exact rational receipt arithmetic. Extends the physical BKM and
multiband spectral-debt results in PRs #556 and #566. This is not a
construction of a singular trajectory.

## 1. A Fourier-projected nonlinear forcing estimate on R^3

Let u be a smooth, sufficiently decaying, finite-energy divergence-free
solution of the unforced Navier-Stokes equations on R^3 with viscosity
nu>0. Write E(t)=||u(t)||_2^2 and use the unitary Fourier convention
(2*pi)^(-3/2) for angular frequency xi. Let P_K be the orthogonal
projection to |xi|<=K and let Leray denote the divergence-free
orthogonal projection. Put r(t)=||P_K u(t)||_2 and L=K^2>0.

The projected nonlinear force satisfies

    ||P_K Leray div(u tensor u)||_2 <= C_K E(t),
    C_K=K^(5/2)/(5*pi*sqrt(3)).

Proof: for xi nonzero the Leray multiplier is the orthogonal projection
onto xi-perp. The Fourier transform of the projected force is the
integral in x of

    i*(2*pi)^(-3/2) * 1_{|xi|<=K} * exp(-i xi dot x)
       * (xi dot u(x)) * P_{xi-perp}u(x).

Apply Minkowski in L^2_xi. For fixed x, rotate the polar axis to u(x).
The squared magnitude inside the ball, excluding the Fourier
normalization, integrates to

    |u(x)|^4 * (K^5/5) * integral_{S^2} cos^2(theta)sin^2(theta)
    = |u(x)|^4 * 8*pi*K^5/75.

Multiplication by (2*pi)^(-3) gives |u(x)|^4*K^5/(75*pi^2).
Taking the square root and integrating x proves the claimed constant.
This uses the Leray projection rather than discarding its angular
cancellation. The bound is not asserted to be sharp over all
divergence-free u. It is specific to R^3 with this Fourier convention.

## 2. A physical uniform low-band persistence bound

The low-band energy differential inequality implies

    r' >= -nu*L*r-C_K*E

where r>0. One may justify it globally by replacing r with
r_epsilon=(r^2+epsilon^2)^(1/2): the projected energy identity implies
r_epsilon' >= -nu*L*r_epsilon-C_K*E. Integrate and send epsilon to zero.
Thus on [a,a+d],

    r(t) >= exp(-nu*L*(t-a))*r(a)
            - C_K*integral_a^t exp(-nu*L*(t-s))*E(s) ds.

If E<=E_* and r(a)>=r_*, and c>=C_K is certified, then every t in the
interval satisfies

    r(t) >= R_* := max(0, exp(-nu*L*d)*r_*
                      - c*E_*(1-exp(-nu*L*d))/(nu*L)).

The right-hand pre-clipping expression is decreasing in d. Whenever
E(t)>0 this yields a uniform low-band probability fraction
alpha=||P_K u||_2^2/E(t)>=R_*^2/E_*.

For exact rational computation, 5*pi*sqrt(3)>27 follows from the
elementary bounds pi>157/50 and sqrt(3)>173/100. It is sufficient
to check (27*c)^4>=L^5. Use the lower endpoint of an outward rational
enclosure for exp(-nu*L*d), since the expression defining R_* increases
with that exponential. The implementation rounds norm and fraction
downward on a dyadic grid.

This is a nonlinear PDE estimate, not a presumed persistence of a
similarity ansatz. It requires only the actual initial low-frequency
norm lower bound, the physical kinetic energy upper bound, viscosity
and elapsed time. For long windows the bound may become zero.

## 3. One low band and a lower mean: no high-band receipt needed

Let q=Z/E>0 be the mean of the Laplace spectral probability. Suppose
a lower probability alpha in [0,L] has been independently established
and q>L. If alpha>0, select a submeasure of mass alpha from [0,L],
with conditional mean m<=L. The remaining mass 1-alpha has conditional
mean n=(q-alpha*m)/(1-alpha). By Jensen,

    Var(lambda) >= alpha*(m-q)^2+(1-alpha)*(n-q)^2
                 = alpha/(1-alpha)*(q-m)^2
                 >= alpha/(1-alpha)*(q-L)^2.

The formula is sharp in the abstract probability class, with mass
alpha at L and remaining mass at (q-alpha*L)/(1-alpha). For alpha=0
the trivial bound applies, and alpha=1 is inconsistent with q>L.

Since (q-L)^2/q increases for q>L, if q>=Q>L on a time interval of
length d, the physical dissipative frequency debt has the lower bound

    integral (P/Z-Z/E) dt >= d*alpha/(1-alpha)*(Q-L)^2/Q.

No upper bound on q, explicit high-band fraction, or palinstrophy
upper bound is required. If the certified mean lower bound is not
above L, return zero. This gives a source of integrated debt for
the physical BKM receipt in PR #556. Separate lower bounds on the
same debt may be combined by maximum, not addition.

## 4. Example and checker

For nu=1/10, L=1, d=1, E_*=1, r_*=1/2 and c=1/27, the certified
low-band norm exceeds 0.41 and its energy fraction exceeds 0.17.
If an independent uniform mean lower bound Q=2 is also supplied,
the integrated debt exceeds 0.1. This is a conditional rational
fixture, not a computed singular trajectory.

Run from research/:

    python3 -B -m unittest -v test_low_band_persistence_receipt

The checker tests the force constant algebraically, uses the outward
exponential helper from PR #577, and verifies the one-band special
case against the exact multiband optimizer. The remaining essential
obligation is obtaining actual persistent high-frequency growth and
enclosures along a smooth-data unforced trajectory approaching a
finite terminal time. Nothing here establishes that such a trajectory
exists. No worker, runtime, admission policy or routing is changed.
