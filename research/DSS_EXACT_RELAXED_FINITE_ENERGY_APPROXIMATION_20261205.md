# Exact relaxed finite-energy approximation of a DSS terminal trace

Date: 2026-12-05. Base: 89d1987cdeb227bdb8200fa390fafe49f80604d4.
Parents: DSS_PHYSICAL_TERMINAL_TRACE_STRONG_RATES_20261205.md (PR 563);
DSS_GLOBAL_TRACKING_FINITE_ENERGY_RATE_BARRIER_20261205.md.
Status: conditional variational theorem; no PDE or stable-manifold existence.

The latter parent proves an annular lower bound and sharp budget exponent.
This note gives the exact relaxed minimizer, dual formula, discrete
energy-scaling law and convergence of the optimal finite-time error.

## 1. Terminal field and approximation problem

Use the terminal trace U(x)=|x|^-1 B(log|x|,x/|x|), with B continuous,
bounded, nonzero and rotation-twisted periodic with log period h>0.
Set a=exp(h)>1 and m(x)=|U(x)|. Then m<=A/|x| and
U(x/a)=a Q U(Q^T x) for an orthogonal Q. The nonzero periodic spherical
second moment implies U is not globally L2 (infinitely many outer
log-annuli have energy at least a positive constant times their radius).
U is locally L2. Define, for E>0 and 3<q<=infinity,
$$
d_q(E)=\inf_{\|v\|_2\le E}\|U-v\|_q.
$$
No divergence, smoothness, or evolution constraint is imposed; a lower
bound for this relaxed infimum is also a lower bound for constrained
finite-energy tracking. A cutoff matching U near the origin and
discarding its outer tail makes d_q(E) finite for every E>0.

## 2. Exact minimizer for finite q>3

For lambda>0 minimize pointwise over z in R^3
$$
|U(x)-z|^q+\lambda |z|^2 .
$$
For a given |z|=c, alignment with U minimizes the first term by
Cauchy-Schwarz. If c>m, replacing c by m strictly improves the expression.
For m>0 the strictly convex scalar minimization over 0<=c<=m has a unique
interior solution c_lambda(m) given by
$$
q(m-c)^{q-1}=2\lambda c .
$$
For m=0 set c=0. Define v_lambda=(c_lambda(m)/m)U with value 0 at m=0.
The residual magnitude b=m-c satisfies
$$
c\le\min(m,qm^{q-1}/(2\lambda)),\qquad
b\le\min(m,(2\lambda m/q)^{1/(q-1)}).
$$
These bounds imply v_lambda in L2: near the origin integrate m^2<=A^2/r^2,
and at infinity integrate m^{2(q-1)}, which is integrable for q>3.
The residual is in Lq: at infinity integrate m^q, and at the origin
integrate m^{q/(q-1)}, whose exponent is less than 3. All these integrals
are finite with no assumption of an exact homogeneous angular tail.

Let H(lambda)=integral c_lambda(m)^2 dx. For every m>0, c_lambda(m)
is continuous and strictly decreasing in lambda, tends to m as lambda
decreases to 0, and tends to 0 as lambda increases to infinity.
H is continuous on (0,infinity) by dominated convergence using a fixed
positive lower lambda bound on each compact interval. It is strictly
decreasing since m>0 on a positive-measure set. Monotone convergence
gives H(0+)=infinity, and dominated convergence gives H(infinity)=0.
Hence a unique lambda_E>0 solves H(lambda_E)=E^2.

Pointwise optimality integrated against any feasible v gives
$$
\|U-v\|_q^q+\lambda_E\|v\|_2^2
\ge \|U-v_{\lambda_E}\|_q^q+\lambda_E E^2.
$$
Therefore v_lambda_E is the unique minimizer up to a.e. equality and
$$
d_q(E)^q=\int (m-c_{\lambda_E}(m))^q dx>0 .
$$
Strict positivity follows from the positive residual on m>0. In
particular this is an exact certificate interface for an arbitrary
nonzero twisted-log-periodic tail, not just an optimized annular bound.

## 3. Dual formula and budget sensitivity

Define J(e)=d_q(sqrt(e))^q for e>0. The pointwise scalar minimizer gives
the exact dual formula
$$
J(e)=\sup_{\lambda>0}
\left[\int \min_{0\le c\le m}
((m-c)^q+\lambda c^2)\,dx-\lambda e\right],
$$
with supremum attained at lambda_sqrt(e). Integrability of the minimized
integrand was proved above. Weak duality holds for every feasible v,
and equality at lambda_sqrt(e) proves strong duality without invoking
a functional-analytic constraint qualification.
In particular for e1<e2 and lambda_i=lambda_sqrt(e_i),
$$
-\lambda_1(e_2-e_1)\le J(e_2)-J(e_1)
\le-\lambda_2(e_2-e_1).
$$
Indeed use the optimizer at either budget as the feasible comparison in
the other pointwise penalized problem. The continuous strictly monotone
inverse of H makes lambda_sqrt(e) continuous. Consequently J is C1,
J'(e)=-lambda_sqrt(e), and J is locally Lipschitz; d_q is locally
Lipschitz as a positive root of J. These statements are for the relaxed
class only.

## 4. Exact L-infinity optimizer

For desired residual sup norm <=delta, the smallest possible |v(x)|
is (m(x)-delta)_+, by the triangle inequality; the aligned choice
v_delta=((m-delta)_+/m)U attains it. Define
$$
H_\infty(\delta)=\int (m-\delta)_+^2 dx .
$$
For every delta>0 this is finite: the integrand vanishes for r>A/delta,
and m^2 is locally integrable. It is continuous, strictly decreasing,
tends to infinity at zero and to zero at infinity. Strictness uses
the positive-measure unbounded superlevels of m, which follow from
nonzero B and the exact small-scale recurrence. Thus the unique delta_E
satisfying H_infinity(delta_E)=E^2 is exactly d_infinity(E).
The aligned clipping is a relaxed minimizer. The inverse is continuous.

## 5. Exact discrete scaling and rate barrier

The operator T_a v(x)=a^-1 Q^-1 v(Qx/a) preserves U, maps the L2 ball
of radius E bijectively onto the ball of radius sqrt(a)E, and rescales
Lq by a^(3/q-1), with 3/q=0 at infinity. Thus
$$
d_q(\sqrt a E)=a^{3/q-1}d_q(E),\qquad
E^{2-6/q}d_q(E)\ \text{is periodic in log E with period }h/2 .
$$
Its continuity and positivity yield two-sided bounds by strictly positive
finite constants on all E>0, recovering the parent's optimal budget
exponent but identifying the exact log-periodic modulation. No claim
that the modulation is nonconstant is made; a continuously homogeneous
tail gives a constant modulation.

## 6. Actual finite-time relaxed floor

Let u_*(t) be the exact physical model from the first parent, with
epsilon(t)=||u_*(t)-U||_2=O((T-t)^1/4). Define
d_q^t(E)=inf_{||v||_2<=E} ||u_*(t)-v||_q.
For epsilon(t)<E, translating comparison fields by the globally L2
difference gives
$$
d_q(E+\epsilon(t))\le d_q^t(E)\le d_q(E-\epsilon(t)).
$$
For the lower inequality replace v by v+U-u_*; for the upper inequality
replace a terminal comparator by v+u_*-U. Both substitutions preserve
the residual exactly, and the L2 norm increases by at most epsilon.
Thus d_q^t(E) tends to the strictly positive exact floor d_q(E);
for finite q>3 the convergence error is O_E((T-t)^1/4) by local
Lipschitz continuity. At q=infinity continuity alone is used here.
An actual finite-energy solution with ||v(t)||_2<=E must satisfy
||u_*(t)-v(t)||_q >= d_q^t(E). This independently verifies the necessary
global tracking exponent restriction from the second parent and gives
a sharp relaxed floor in physical variables. The minimizers need not
be divergence-free; solving the constrained solenoidal approximation
and PDE stable-manifold problem remains open.

## 7. Reproduction and limits

The companion rational checker verifies scalar first-order optimality
and convexity for polynomial q=4,6, scaling exponents and the budget
sensitivity sign on exact finite-cell toy data. It is not a proof of
any numerical tail certificate. No value of B or lambda_E from the
Alpoge-Buckmaster construction has been supplied. This is a conditional
matching-obstruction / certificate-interface theorem, not blow-up.
