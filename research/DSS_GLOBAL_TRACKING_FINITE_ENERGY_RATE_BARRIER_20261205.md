# DSS global tracking rate barrier from finite kinetic energy

Date: 2026-12-05. Status: conditional analytic obstruction; algebra regressions
only, not a numerical certificate or a proof of blow-up.

## Inputs and scope

Take a smooth candidate profile W(s,y) on R^3 with the characteristic expansion
from DSS_GLOBAL_CHARACTERISTIC_TAIL_PROFILE.md (baseline 784961766acc):
for r=|y| >= R0 >= 1, theta=y/r,
$$
rW(s,r\theta)=B(\log r-s/2,\theta)+e(s,r,\theta),
\qquad |e|\le K/r^2.
$$
Assume B is bounded and continuous, B is not identically zero, and its
spherical squared moment b(v)=int_{S^2}|B(v,theta)|^2 dtheta is h-periodic
with h=P/2>0. These follow from the nonzero characteristic limit and
rotation-twisted recurrence in the cited conditional theorem. Put
$$
L=\int_0^h b(v)\,dv>0,\quad a=\exp h,\quad
V=\tfrac{4\pi}{3}(a^3-1),\quad M=\sup |B|.
$$
No PDE or solenoidality assumption on the tracking field U is used below.
This is a necessary kinematic consistency check, not a sufficient
criterion for the existence of U or for its evolution.

## 1. Uniform full-log-period annular energy

On the shell A_R={R<|y|<aR}, R>=R0,
$$
\int_{A_R}|W(s,y)|^2dy
\ge\int_R^{aR} b(\log r-s/2)dr-8\pi MK/R
\ge RL-8\pi MK/R.
$$
Indeed |B+e|^2 >= |B|^2-2M|e|; the error integrates to at
most 8*pi*M*K/R. For the second inequality dr>=R dr/r,
and the log-radius interval has length exactly h, so periodicity
makes its integral L for every starting phase s.
Set c=L/2 and R1=max(R0,sqrt(16*pi*M*K/L)).
For every s and every R>=R1 we have
$$
\|W(s)\|_{L^2(A_R)}\ge\sqrt{cR}.
$$
No phase averaging of U, lower bound on a fixed angular sector, or
phase-dependent choice of shell is needed.

## 2. Optimized barrier for a finite L2 budget

For 3<p<=infinity let alpha=1-3/p>0 (1/p=0 at infinity),
beta=1/2-1/p, and let D>0 be an upper bound on ||U||_2.
The reverse triangle inequality and finite-volume Holder imply
$$
\|U-W\|_p \ge
\frac{\sqrt{cR}-D}{V^\beta R^{1/2+\alpha}}.
$$
Take R=lambda^2 D^2/c with lambda>1, provided R>=R1:
$$
\|U-W\|_p\ge
\frac{c^{1/2+\alpha}}{V^\beta D^{2\alpha}}
\frac{\lambda-1}{\lambda^{1+2\alpha}}.
$$
The factor is maximized uniquely at lambda*=(1+2alpha)/(2alpha):
its derivative has the sign of (1+2alpha)-2alpha*lambda.
It vanishes at lambda=1 and tends to zero at infinity.
Thus, when (lambda* D)^2/c>=R1,
$$
\boxed{\|U-W\|_p\ge C_p D^{-2\alpha}},\qquad
C_p=c^{1/2+\alpha}V^{-\beta}
\frac{(2\alpha)^{2\alpha}}{(1+2\alpha)^{1+2\alpha}}.
$$
In particular C_6=c/(4 V^{1/3}), since alpha=1/2 and lambda*=2.
If the actual budget is smaller than the threshold, one may instead
take R=max(R1,4D^2/c) to retain a strictly positive bound.

## 3. Physical scaling and stability-rate implication

With tau=T-t, s=-log(tau), U(s,y)=sqrt(tau) u(t,sqrt(tau)y),
and 0<E_*<infinity satisfying ||u(t)||_2^2<=E_*,
the exact change of variables gives ||U||_2<=D(s)=sqrt(E_*) exp(s/4).
For sufficiently large s,
$$
\|U(s)-W(s)\|_p\ge C_p E_*^{-\alpha} e^{-\alpha s/2}.
$$
Any asserted global Lp tracking ||U-W||_p<=C exp(-kappa*s)
must therefore have kappa<=alpha/2. In particular kappa<=1/4 for p=6.
If a homogeneous H1 tracking norm controls L6 by a fixed Sobolev
constant, the same upper restriction on kappa applies to that estimate.
Equivalently the global physical Lp error to the exact infinite-energy
DSS field is bounded below by C_p E_*^{-alpha}, since the Lp scaling
factor is tau^{-alpha/2}.

This does not contradict weaker/local tracking, tracking to a truncated
profile, or a norm measuring a different perturbation. The exact
hypotheses and norms of any published stability theorem must be audited
before applying the restriction. No violation by a specific theorem
is claimed here.

## 4. Sharpness of the budget exponent in the unconstrained class

Assume also uniform boundedness on the core and |W|<=M1/r for r>=R0.
Then ||W 1_{B_R}||_2^2<=A+4*pi*M1^2 R with fixed finite A>=0.
For large D choose R=(D^2-A)/(4*pi*M1^2)>=R0 and set
U_R=W 1_{B_R}. It is an admissible L2 comparison field with budget D.
For finite p>3,
$$
\|W-U_R\|_p
\le M1(4\pi/(p-3))^{1/p}R^{-\alpha}=O(D^{-2\alpha});
$$
the infinity estimate is M1/R=O(D^{-2}).
Thus the exponent is optimal for arbitrary measurable L2 comparison
fields, up to constants. This cutoff is NOT claimed to be smooth,
divergence-free, or a Navier-Stokes solution. The solenoidal matching
and stability obligations remain separate.

## 5. Reproduction and limitations

Run check_dss_global_tracking_energy_barrier.py using Python 3.
It checks rational exponent identities, the exact maximizer after
raising to a positive integer power, endpoint constants, and the
explicit p=6 energy-budget inequality. The proof above is analytic;
these tests do not instantiate the characteristic tail or the PDE.
The result is a new conditional necessary rate bound, not an
existence proof and not an independently verified blow-up certificate.
