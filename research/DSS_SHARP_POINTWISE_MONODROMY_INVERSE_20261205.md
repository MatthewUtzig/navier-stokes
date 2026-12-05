# Sharp pointwise periodic monodromy inverse and non-skew perturbation gate
Date: 2026-12-05. Status: proved finite-dimensional ODE lemma; conditional DSS application only.
Parents: DSS_PERIODIC_MONODROMY_RESOLVENT_20261205.md; DSS_PERIODIC_MONODROMY_H1_RESOLVENT_BOUND_20261205.md; DSS_ROBUST_NON_SKEW_MONODROMY_GAP_20261205.md.

Let S>0, lambda real, K in L^infty_per with K*= -K, F in L^2_per, and D=d/ds+K. Let U(s,t) solve the skew evolution, and M_s=U(s,s-S). It is unitary and unitarily conjugate to M_0. Set r=exp(-lambda*S), delta=sigma_min(I-r*M_0), and J=int_0^S exp(-2*lambda*t)dt. Thus J=(1-r^2)/(2*lambda) if lambda!=0 and J=S otherwise.

## Exact evaluation inverse
Assume delta>0. For the unique periodic solution of (D+lambda)c=F, variation of constants on [s-S,s] gives
  c(s)=(I-r*M_s)^(-1) T_s F,
  T_s F=int_(s-S)^s exp(-lambda*(s-t)) U(s,t)F(t)dt.
The norm of periodic F over this interval equals its period L2 norm. On that interval T_s^*v(t)=exp(-lambda*(s-t)) U(s,t)^*v. Hence T_s T_s^*=J I, and the Gram matrix of evaluation E_s is
  E_s E_s^*=J (I-r*M_s)^(-1) ((I-r*M_s)^(-1))^*.
Therefore ||E_s||=sqrt(J)/delta at every s, and
  ||(D+lambda)^(-1)||_(L2 -> L-infinity)=sqrt(J)/delta.
Sharpness follows by choosing a unit eigenvector v of E_s E_s^* for its largest eigenvalue and F=E_s^*v/||E_s^*v||, extended periodically as an L2 function. Since c is continuous, evaluation agrees with the essential supremum lower bound. This does not require commuting K or a Fourier truncation. For lambda!=0, delta>=|1-r| gives the universal bound sqrt(coth(|lambda|S/2)/(2|lambda|)), attained for K=0. For lambda=0, a nontrivial unitary phase gap suffices.

## Resonance with the orthogonal-in-L2 gauge
If lambda=0, write E=Fix(M_0) and decompose z=U(s,0)^*c, g=U(s,0)^*F. They obey z'=g and z(S)=M_0^*z(0). On E the compatibility condition is int_0^S P_E g=0. Choose int_0^S P_E z=0, rather than fixing the value at one phase. The periodic mean-zero primitive has evaluation kernel k(t)=t/S-1/2 up to sign and periodic translation, on a period starting at the evaluation phase. Its squared L2 norm is S/12. Indeed z(0)=int_0^S (t/S-1)g(t)dt=int_0^S (t/S-1/2)g(t)dt. This is sharp on mean-zero forcing. On E^perp the preceding Gram proof applies with delta_perp=sigma_min((I-M_0)|E^perp). The input and output sectors are orthogonal in the unitary gauge. The full compatible gauged inverse has exact norm max(sqrt(S/12),sqrt(S)/delta_perp), omitting absent sectors. With a nonempty nonresonant sector the latter dominates (delta_perp<=2).

## Non-skew perturbation
Let B be a periodic matrix with b=|| ||B(s)||_op ||_L2 finite. In the invertible case define C=sqrt(J)/delta. If C*b<1, the periodic equation (D+lambda+B)c=F has a unique H1 solution for every L2 F and
  ||c||_infinity <= C/(1-C*b) ||F||_2.
Proof: on the Banach space of continuous periodic c, the map R(F-Bc), R=(D+lambda)^(-1), has contraction constant C*b. Its fixed point lies in H1 by the equation. This accommodates lambda=0 with nontrivial monodromy phase, unlike a positive-damping-only budget. It does not apply to a resonant sector without separately enforcing compatibility and controlling the perturbed kernel.

## Covariant H1 receipt
Integration by parts and skewness give Re int <Dc,c>=0. Thus for the unperturbed solution
  ||F||_2^2=||Dc||_2^2+lambda^2||c||_2^2.
In particular ||Dc||_2<=||F||_2 and ||c'||_2<=||F||_2+||K||_infty||c||_2. With ||c||_2<=sqrt(S)*C||F||_2 this gives the Euclidean H1 bound sqrt(S*C^2+(1+||K||_infty*sqrt(S)*C)^2)||F||_2. This bound need not itself be sharp.

## Scope and validation
The proof is analytic. The exact-rational companion verifies representative evaluation Gram identities and the mean-zero kernel moment; it does not evaluate arbitrary continuous monodromy or certify a PDE. A DSS application must derive the coefficient equation, certify its actual monodromy and perturbation norm, and close pressure, remainder, nonlinear existence and finite-energy transfer obligations. No profile existence or blow-up is established.
