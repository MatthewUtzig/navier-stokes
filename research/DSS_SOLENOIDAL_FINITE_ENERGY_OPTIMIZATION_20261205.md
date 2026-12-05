# Solenoidal DSS finite-energy approximation: exact constrained optimizer and projected dual equation

Date: 2026-12-05. Base: 6efd5f48ec2d95f97f8aeb40e9b008dadaca936e.
Parents: DSS_PHYSICAL_TERMINAL_TRACE_STRONG_RATES_20261205.md (PR 563);
DSS_EXACT_RELAXED_FINITE_ENERGY_APPROXIMATION_20261205.md (PR 574).
Status: conditional kinematic variational theorem, no stable-manifold or
PDE existence claim.

## 1. The solenoidal matching problem

Let U(x)=|x|^-1 B(log|x|,x/|x|) be the nonzero distributionally
divergence-free terminal trace from the first parent. Its bounded
continuous coefficient is rotation-twisted periodic with log period
h>0: with a=exp(h), U(x/a)=a Q U(Q^T x), Q orthogonal.
For 3<q<infinity and E>0 define
$$
D_q(E)=\inf_{\substack{v\in L^2_\sigma(\mathbb R^3)\\
\|v\|_2\le E}}\|U-v\|_q,
$$
where L2_sigma denotes distributionally divergence-free L2 fields.
The relaxed infimum d_q(E) from the second parent drops the divergence
condition. The distinction matters for matching an incompressible fluid.

## 2. Nonempty feasible set and sharp budget scaling

Let P be the whole-space Leray projection, bounded on Lp for 1<p<infinity
by the classical Riesz-transform theorem, with operator norm C_q on Lq
and norm 1 on L2. Its definitions on L2 and Lq agree on their intersection
(by simultaneous approximation by smooth compactly supported functions),
so it acts consistently on L2+Lq.

U belongs to L2+Lq: use U restricted to the unit ball for its L2 component
and its complement for its Lq component. In this sum space P U=U.
To see this, U-PU is divergence-free and curl-free in distributions
(the projection preserves curl and removes divergence). It is therefore
a harmonic tempered distribution, hence a harmonic polynomial by Fourier
support at the origin. Every L2+Lq field has finite measure of its
superlevel sets at every positive level, excluding any nonzero polynomial.
This proves the identity without applying a singular integral to an
uncontrolled harmonic pressure gauge.

Take the relaxed optimizer w from the second parent and set v=P w.
Then ||v||2<=E and U-v=P(U-w) belongs to Lq. In particular
$$
0<d_q(E)\le D_q(E)\le C_q d_q(E)<\infty.
$$
The exact twisted dilation T_a v(x)=a^-1 Q^-1 v(Qx/a) fixes U, preserves
distributional divergence freedom, and maps the L2 ball of radius E
bijectively to the ball of radius sqrt(a)E. Consequently
$$
D_q(\sqrt a E)=a^{3/q-1}D_q(E),
\qquad D_q(E)\asymp E^{-2+6/q}.
$$
Thus the parent's sharp budget exponent remains valid even with the
divergence constraint; no explicit nonlocal solenoidal cutoff is needed
for this variational comparison. The upper constant C_q need not be sharp.
No L-infinity Leray projection bound is asserted.

## 3. Existence, uniqueness and active budget

Fix E>0. A minimizing sequence v_n is bounded in L2_sigma, while
a_n=U-v_n is bounded in Lq. Both spaces are reflexive. Along a subsequence
v_n converges weakly in L2 and a_n weakly in Lq. Testing against compact
smooth functions gives a=U-v in distributions; divergence freedom and
the energy bound pass to the limit. Lower semicontinuity proves existence.
Strict convexity of the Lq integral and convexity of the feasible set
prove uniqueness up to a.e. equality: distinct minimizing fields would
have distinct residuals, so their midpoint would improve the objective.

The energy constraint is active. If a minimizer had ||v||2<E, select a
solenoidal comparator w with strictly smaller error by allowing a larger
energy budget (D_q(F)->0 as F->infinity). For sufficiently small positive
theta, (1-theta)v+theta w has norm at most E, and by convexity has
strictly smaller error. This contradicts optimality.

## 4. Exact projected Euler equation and multiplier

Write e=E^2 and J(e)=D_q(sqrt(e))^q. It is finite, positive, strictly
decreasing and convex for e>0. Convexity follows by mixing minimizers
and using convexity of the squared energy and the Lq objective.
For strict decrease from e1 to e2>e1, mix the minimizer at e1 with
a comparator of smaller error at a sufficiently large budget;
a small positive mixture fits inside e2 and improves the error.

At each interior e the finite convex function has a supporting slope
-lambda, with lambda>0 (a nonnegative supporting slope would contradict
J(e)>0 and J(F)->0 as F->infinity). For a solenoidal comparator w with
U-w in Lq, set f=||w||2^2. Necessarily f>0 because U is not globally
Lq at the origin, by the positive log-periodic tail. Supporting convexity
then gives
$$
\|U-w\|_q^q+\lambda\|w\|_2^2\ge J(e)+\lambda e.
$$
Hence the active-budget minimizer v_E uniquely minimizes the penalized
functional on all solenoidal L2 fields with Lq residual. Its first variation
along any compact smooth divergence-free test field k yields
$$
q\int |U-v_E|^{q-2}(U-v_E)\cdot k
=2\lambda\int v_E\cdot k .
$$
Set F=q|U-v_E|^{q-2}(U-v_E)-2lambda v_E in L^{q'}+L2,
where q'=q/(q-1). Testing against curls of arbitrary compact smooth
vector fields shows curl F=0 in distributions. Therefore P F is both
divergence-free and curl-free. The same harmonic-polynomial exclusion
on L^{q'}+L2 gives P F=0. Thus the exact constrained equation is
$$
\boxed{2\lambda v_E=qP\big(|U-v_E|^{q-2}(U-v_E)\big).}
$$
This is the nonlocal correction of the parent's pointwise magnitude
equation. In particular the projected nonlinear residual lies in L2,
although its unprojected natural space is L^{q'}.

Any positive multiplier satisfying this equation for the minimizer
must be unique: subtract two equations and use ||v_E||2=E>0.
It follows that J has a unique subgradient, is differentiable with
J'(e)=-lambda(e), and is locally Lipschitz. Its derivative is continuous
because a differentiable convex function has a monotone derivative
with the intermediate value property. Consequently D_q is locally
Lipschitz on positive energy budgets. The value of lambda cannot be
identified with the relaxed pointwise multiplier without further work.

## 5. Direct certificate lower bounds from test fields

For every compact smooth vector field phi (not necessarily solenoidal),
every feasible v obeys
$$
\int U\cdot\phi
=\int(U-v)\cdot\phi+\int v\cdot P\phi
\le \|U-v\|_q\|\phi\|_{q'}+E\|P\phi\|_2.
$$
Thus
$$
D_q(E)\ge
\frac{(\int U\cdot\phi-E\|P\phi\|_2)_+}{\|\phi\|_{q'}}
$$
for every nonzero test phi. This is a sound lower-certificate interface
requiring only a linear trace pairing and two norm enclosures; it does
not assert the displayed test class attains the optimal dual value.
In particular using non-solenoidal tests is legitimate because only
their projected L2 component pairs with the comparison velocity.

## 6. Finite-time convergence of the solenoidal floor

Let u_*(t) be the exact physical model of the first parent, and
epsilon(t)=||u_*(t)-U||2=O((T-t)^1/4). This L2 difference is
distributionally solenoidal. Define D_q^t(E) as the infimum with target
u_*(t) and the same L2_sigma budget. Translating comparison fields by
the L2_sigma difference proves, whenever epsilon(t)<E,
$$
D_q(E+\epsilon(t))\le D_q^t(E)\le D_q(E-\epsilon(t)).
$$
Local Lipschitz continuity now gives
D_q^t(E)=D_q(E)+O_E((T-t)^1/4) for finite q>3.
This is a strictly positive exact kinematic matching floor within the
solenoidal class. For q=6 it has order E^-1. It supplies a necessary
constraint on global tracking and an attainable (at a single time)
comparison problem, but not a smooth cutoff, stable-manifold trajectory,
or proof that a finite-energy solution blows up.

## 7. Validation limits

The companion checker verifies finite-dimensional projection analogues,
scaling identities, the supporting-slope sign, and a toy constrained
q=4 optimizer by exact rational arithmetic. It is not a discretization
of the infinite-dimensional Navier-Stokes PDE or a verified profile.
