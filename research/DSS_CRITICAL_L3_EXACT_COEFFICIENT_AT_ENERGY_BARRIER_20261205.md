# Two-sided physical critical L3 law at the DSS finite-energy tracking barrier

Date: 2026-12-05. Status: conditional quantitative transfer theorem.
Depends on DSS_GLOBAL_CHARACTERISTIC_TAIL_PROFILE.md and
DSS_GLOBAL_TRACKING_FINITE_ENERGY_RATE_BARRIER_20261205.md (PR #567).
This does not verify the missing profile certificate or construct blow-up.

## 1. Hypotheses and exact profile coefficient

Use the nonzero characteristic expansion and twist from the parent results:
r W(s,r theta)=B(log r-s/2,theta)+O(r^-2), uniformly in phase and direction.
The angular moments of B have log-radius period h=P/2>0. Assume
|W(s,y)|<=M/(1+|y|) on the whole space, uniformly in phase.
Set
$$
\mu=\frac1h\int_0^h\int_{S^2}|B(v,\theta)|^3d\theta\,dv>0.
$$
The bounded tail and its uniform O(r^-2) error give
$$
\int_{B_R}|W(s,y)|^3dy=\mu\log R+O(1),\qquad R\ge1,
$$
with a phase-independent remainder: integrate the bounded cubic
moment error O(r^-2) against dr/r; the integral of a bounded
h-periodic function over a log-radius interval differs from its
mean times the interval length by a uniformly bounded amount.
The core has uniformly bounded cubic mass.

Take any U in L2(R^3) with ||U||_2<=D, D>0.
Fix 3<p<=infinity, alpha=1-3/p (1/p=0 for infinity).
Write E=U-W and assume 0<delta=||E||_p<=1.
Delta=0 is impossible for a finite-energy field because the
nonzero characteristic tail has infinite L2 norm.

## 2. Uniform bounded cubic transfer error on the tracking radius

Let R=delta^(-1/alpha)>=1. For vectors, the reverse triangle
inequality and the scalar cubic expansion imply
$$
\big||U|^3-|W|^3\big|
\le 3|W|^2|E|+3|W||E|^2+|E|^3.
$$
For j=1,2,3, Holder with exponents p/j and p/(p-j) gives
$$
\int_{B_R}|W|^{3-j}|E|^j
\le \delta^j
\left(\int_{B_R}|W|^{(3-j)p/(p-j)}\right)^{1-j/p}
\le C_{p,M}\delta^j R^{j\alpha}.
$$
For infinity, take the second exponent to be 1 and the first
to be infinity. For j=3 the W weight is simply 1. The radial
integral bound follows because 3-(3-j)p/(p-j)=j(p-3)/(p-j)>0;
raising the integral to 1-j/p produces the power j alpha.
Since delta R^alpha=1, all three terms are bounded uniformly.
In particular
$$
\boxed{\int_{B_R}|U|^3=\mu\log R+O(1).}
$$
This sharper cubic difference estimate avoids the O((log R)^(2/3))
remainder obtained by cubing a bound on the difference of norms.

## 3. Outer tail and the exact two-sided bound

The profile tail has ||W||_{L^p(R^3\setminus B_R)}<=K_p R^-alpha.
This follows by integrating the 1/r bound (or taking a supremum
for infinity). Thus ||U||_{L^p(R^3\setminus B_R)}<=(K_p+1)delta.
Interpolate L2 and Lp on the exterior with
$$
\vartheta=\frac{2\alpha}{1+2\alpha},\quad
1/3=\vartheta/2+(1-\vartheta)/p.
$$
Putting F=D^(2 alpha) delta and q=3/(1+2 alpha) gives
$$
\int_{|y|>R}|U|^3
\le D^{3\vartheta}((K_p+1)\delta)^{3(1-\vartheta)}
=C_p F^q.
$$
The interpolation is valid at infinity as well. In particular U
is in L3 under these hypotheses, without assuming this separately.
Combining the inner and outer estimates,
$$
\boxed{
\frac{\mu}{\alpha}\log(1/\delta)-C
\le \|U\|_3^3
\le \frac{\mu}{\alpha}\log(1/\delta)+C(1+F^q).}
$$
All constants are phase-independent; the lower bound does not
use D. The exponent q in the outer interpolation cannot be
improved using only the two exterior norm budgets: constant
amplitude fields on sets of finite measure saturate the
Holder interpolation inequality. This is not a sharpness
claim about actual solutions or the entire comparison problem.

## 4. Physical implications

Let tau=T-t=e^-s, U(s,y)=sqrt(tau) u(t,sqrt(tau)y), and
sup_t ||u(t)||_2^2<=E_* with 0<E_*<infinity. Then
D(s)=sqrt(E_*)e^(s/4), ||u(t)||_3=||U(s)||_3.
By PR #567, F(s)=D(s)^(2 alpha)delta(s)>=c>0 for sufficiently
large s. Therefore:

(a) Exponential tracking delta<=C exp(-kappa s), kappa>0,
forces the all-late-time lower bound
||u(t)||_3^3 >= (mu kappa/alpha) s-O(1).

(b) At the maximal admissible exponential rate
delta<=C exp(-alpha s/2), F is bounded above and below.
The two-sided estimate then yields the exact coefficient
$$
\boxed{\|u(t)\|_3^3=\frac{\mu}{2}|\log(T-t)|+O(1).}
$$
This is a conditional exact coefficient, not just a divergence
statement. For p=6, the rate hypothesis is delta=O(e^-s/4).

(c) More generally, if F(s)=o(s^((1+2 alpha)/3)), then
F^q=o(s) and log F=O(log s) because F has a positive lower bound.
Using log(1/delta)/alpha=2 log D-(log F)/alpha
gives ||u(t)||_3^3/s -> mu/2. Thus some polynomial slack
in the maximal rate still permits the exact asymptotic coefficient.

These implications do not establish a stability estimate at the
maximal rate, nor assert that the paper proves such a rate.
They supply a target for the profile-to-finite-energy matching
and stability workstreams. The proof requires a uniform actual
characteristic tail, not merely a weak subsequential tangent.

## 5. Validation

Run check_dss_critical_l3_exact_coefficient.py for exact rational
checks of the Holder radial powers, interpolation cancellation,
physical scaling and saturation. The analytical assumptions and
the nonlinear PDE are not checked by this script.
