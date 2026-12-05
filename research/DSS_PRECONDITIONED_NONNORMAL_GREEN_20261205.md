# Preconditioned nonnormal periodic Green certificate by kernel residual
Date: 2026-12-05. Status: finite-dimensional analytic reduction; synthetic rational checks only, no PDE/profile certificate.
Parents: DSS_PHASE_WEIGHTED_GREEN_RADII_GATE_20261205.md; DSS_RESIDUAL_CERTIFIED_MONODROMY_GAP_20261205.md; DSS_RATIONAL_GREEN_CELL_WEIGHTS_20261205.md. Baseline observed 8edd0983db3cc818bbb30a4016fbfb48dd2e7c4b.

## 1. Exact evaluation norm (without unitarity)
Let S>0 and A in periodic L^2(0,S; C^{n x n}). Let Phi(u,t) denote the evolution of y'=-A y, and let H_s=I-Phi(s,s-S). If H_s is invertible at one phase, it is invertible at every phase by periodic conjugacy. For F in periodic L^2 there is a unique periodic H^1 solution c'+A c=F. Variation of constants gives
  c(s)=H_s^{-1} integral_(s-S)^s Phi(s,t) F(t) dt.
With W_s=integral Phi(s,t)Phi(s,t)^* dt, the square of the exact evaluation norm is lambda_max(H_s^{-1} W_s H_s^{-*}), by composing the evaluation map with its adjoint. In particular, the scalar product of separate worst-case inverse and propagation norms need not be sharp.

## 2. A posteriori preconditioned kernel test
At a fixed s let C be any n x n matrix and P(t) a piecewise absolutely continuous approximate kernel on [s-S,s]. Put D=P'-P A, and let eps=||C-P(s-)||_op. The jump at an interior node t_j is J_j=P(t_j+)-P(t_j-). Choose rigorous bounds g(u,t)>=||Phi(u,t)|| for t<=u. For a.e. t in the window,
  ||C Phi(s,t)-P(t)|| <= e(t)
  e(t)=eps*g(s,t)+ integral_t^s ||D(u)|| g(u,t) du
        + sum_(t<t_j<s) ||J_j|| g(t_j,t).
Use the right trace at the initial endpoint. Indeed d/du [P(u)Phi(u,t)]=D(u)Phi(u,t); telescoping with jumps proves the estimate. The sign convention is important: the derivative in the second argument of Phi(s,t) is Phi(s,t) A(t), not -A(t)Phi(s,t).

Let E0 bound the endpoint error e(s-S), E2 bound ||e||_2, b^2 bound lambda_max(integral P P^*), and q0 bound ||I-C+P(s-S+)||. Set q=q0+E0. If q<1 then
  ||I-C H_s||<=q,   ||(C H_s)^{-1}||<=1/(1-q).
Since the matrices are square, C and H_s are invertible. Using H_s^{-1}=(C H_s)^{-1}C and Cauchy-Schwarz for the kernel error,
  ||F -> c(s)||_(L2->C^n) <= (b+E2)/(1-q).
No assumption of contraction of Phi(s,s-S), normality, or sign of scalar mean damping is used. A failed sufficient test is not a proof of singularity.

## 3. Rational outward bounds for a fixed anchor phase
Take N cells of rational lengths h_i>0, outward rational m_i>=0 bounding lambda_max(-Herm A) on cell i, with m_i h_i<1, and certified d_i>=||D||, j_i>=||J_i|| at the interior node before cell i (i=1,...,N-1, zero-based cells). Set
  G_i=product_(k=i)^(N-1) (1-m_k h_k)^(-1),
  B_i=eps+sum_(k=i)^(N-1) h_k d_k+sum_(k=i+1)^(N-1) j_k.
For t in cell i, e(t)<=G_i B_i by the logarithmic norm inequality and exp(x)<=1/(1-x) for 0<=x<1. Thus E0=G_0 B_0 and ||e||_2^2<=sum_i h_i(G_i B_i)^2. The endpoint bound and squared L2 bound are rational; choose an outward rational E2 whose square is at least the latter sum. Subdivide cells if necessary, with unchanged certified bounds. A nonnegative upper bound on the logarithmic norm is sufficient, e.g. ||A||; it may be pessimistic. With piecewise rational polynomial P the Gram matrix integral is exact. Bounds b and q0 can be checked by PSD tests b^2 I-integral PP^* and q0^2 I-R^*R, R=I-C+P(s-S+). These tests require genuine certified coefficients and residual bounds, not sampling.

## 4. From finite phase anchors to a full periodic weight
Suppose anchors s_i cover a period, w_i>0 bound the evaluation norms there, and on cell i both forward and backward evolutions over any subinterval of that cell have bounds L_i^+, L_i^- respectively. These follow from bounds on the logarithmic norms of -A and +A; use rational exponential majorants as above. Variation of constants in both directions gives, for s in the cell,
  ||c(s)|| <= min(L_i^+(w_i+sqrt(s-s_i)),
                   L_i^-(w_(i+1)+sqrt(s_(i+1)-s))) ||F||_2.
For a rational r_i>=sqrt(h_i), a conservative uniform positive cell weight is the minimum of L_i^+(w_i+r_i) and L_i^-(w_(i+1)+r_i). At shared endpoints use either valid bound, and repeat periodically. A finite positive step weight bounded away from zero defines an equivalent complete weighted sup norm on continuous periodic functions. The parent quadratic radii gate therefore extends verbatim: beta=|| ||B|| w ||_2, gamma=|| ||Q|| w^2 ||_2, and E+beta R+gamma R^2<=R, beta+2 gamma R<1 imply a unique zero in the ball for the stated exact residual expansion. The fixed point is H^1 since the forcing is L^2. A nonzero candidate is certified if |c0(s)|>R w(s) at some phase. This requires actual full-phase outward bounds; one anchor alone is not an entire nonlinear certificate.

## 5. Exact nonnormal separating fixture
On [0,1] set M=[[2,1],[0,1/2]], V(t)=I+(1-t)(M-I), A=V^{-1} V', extended periodically. V is invertible on the closed cell, V(1)=I, so Phi(1,t)=V(t). M is nonnormal with eigenvalue 2; no full-period norm contraction can hold. Set C=(I-M)^(-1)=[[-1,-2],[0,2]]. Then P(t)=C V(t)=C-(1-t)I=[[t-2,-2],[0,t+1]] is exact, D=0, terminal error and endpoint defect are zero. The Gram integral is [[19/3,-3],[-3,7/3]]. Its largest eigenvalue is 13/3+sqrt(13)<8; the matrix 8 I-Gram has positive diagonal and determinant 4/9. Thus a rational b=17/6 certifies ||F->c(1)||<=17/6 (b^2>8). This example also explains why the combined preconditioned Gram is preferable to separate worst-case scalar bounds.
The companion rational check verifies the fixture, endpoint defect and Gram arithmetic, suffix error arithmetic, and strict Neumann threshold rejection. It does not verify actual PDE coefficient data, pressure, infinite tails, nonzero profile, or finite-energy reconstruction.
