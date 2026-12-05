# Rational cellwise Green weights without a mean-damping denominator
Date: 2026-12-05. Status: exact analytical enclosure construction; no Navier-Stokes coefficient data certified.
Parents: DSS_PHASE_WEIGHTED_GREEN_RADII_GATE_20261205.md; DSS_RESIDUAL_CERTIFIED_MONODROMY_GAP_20261205.md.

## 1. Rigorous damping enclosures
Let a be a real periodic L2 coefficient of period S>0. On a complete partition [t_i,t_(i+1)] of a period, assume certified rational a_i^- <= a(s) <= a_i^+ a.e. Let h_i=t_(i+1)-t_i>0 and S=sum h_i. Extend these step functions periodically. Define
  J_a(s)=int_(s-S)^s exp(-2 int_t^s a(v)dv)dt.
Pointwise J_a <= J_{a^-}, since every scalar integral in the exponent has the corresponding lower bound. Let x_i=-2 a_i^- h_i. Choose an integer m_i>=1 with m_i>x_i and set
  q_i=1/(1-x_i/m_i),
  P_i=q_i^m_i,
  H_i=h_i/(2*m_i) * sum_(k=0)^(m_i-1) (q_i^k+q_i^(k+1)).
These are positive exact rationals. Convexity of exp gives exp(x_i/m_i)>=1+x_i/m_i and exp(-x_i/m_i)>=1-x_i/m_i. In particular exp(x_i/m_i)<=q_i, so P_i>=exp(x_i). The trapezoid upper bound for a convex function on each of the m_i subintervals proves H_i>=int_0^h_i exp(x_i t/h_i)dt. This holds for either sign of x_i, and is exact at x_i=0. No subtraction of nearly equal transcendental values is required.

## 2. Positive O(N) cyclic endpoint enclosure
At a partition endpoint i, the exact integral over the preceding period is a sum over cells of their exact local exponential integral multiplied by the exact exponential factors from subsequent cells to i. Replacing each factor by the positive bounds P_j,H_j gives an upper bound. It can be evaluated for every endpoint in linear many rational operations:
  F_0=0, A_0=1,
  F_(i+1)=P_i F_i+H_i, A_(i+1)=P_i A_i,
  T_N=0, C_N=1,
  T_i=T_(i+1)+H_i C_(i+1), C_i=P_i C_(i+1).
Then the endpoint bound is
  Jbar_i=F_i+A_i T_i, 0<=i<=N.
Indeed F_i is the contribution of the current-period prefix 0,...,i-1 and A_i T_i is the preceding-period suffix i,...,N-1 transported through that prefix. This identity uses only nonnegative sums and products. Jbar_N=Jbar_0 exactly. It never divides by 1-exp(-2 int a), so it remains valid at zero mean damping.

For the periodic step lower envelope, J'=1-exp(-2 int a^-)-2a_i^- J in cell i. The derivative has constant sign in that cell (or is identically zero), since it solves y'=-2a_i^- y in the interior, including the constant-a=0 case. Thus J_{a^-} attains its maximum on the closed cell at an endpoint. Consequently
  J_a(s) <= J_i^+ := max(Jbar_i,Jbar_(i+1))
for all phases in cell i. With any separately certified delta_lower>0, the Green weight in the nonlinear radii gate satisfies w(s)^2<=J_i^+/delta_lower^2.

## 3. Rational damping interval for the phase gap
Set A_l=sum h_i a_i^- and A_u=sum h_i a_i^+. For rational y and positive integer m>|y|, elementary exp convexity gives
  (1+y/m)^m <= exp(y) <= (1-y/m)^(-m).
Therefore choose m>|A_l|,|A_u| and set
  r_l=(1-A_u/m)^m,
  r_u=(1+A_l/m)^(-m).
Then 0<r_l<=exp(-int a)<=r_u. If the damping integral is exactly zero, the enclosure is exactly [1,1]. These are suitable inputs to the residual-certified monodromy phase gap. When the bounds do not certify delta>0 the inverse remains unverified; this construction does not bypass the phase-gap condition.

## 4. Implementation and scope
The companion Python reference implements the rational exponential brackets, subdivided trapezoid and positive prefix/suffix endpoint sums. Its checks compare the O(N) algorithm against a direct cyclic sum, including mixed and zero damping. Its bounds are conditional on actual outward cell bounds for a. Exact arithmetic can grow with the input size; the reference caps cell count and subdivision count and is intended for small verified certificates, not high-throughput unprofiled computation. The script's fixtures are not actual Navier-Stokes phase data.
This fills an arithmetic construction for two inputs (r interval and J upper cells) required by the nonlinear periodic coefficient gate. It does not certify the coefficient equation, monodromy residual, pressure reconstruction, nonzero solution, nonlinear PDE profile, or finite-energy blow-up.
