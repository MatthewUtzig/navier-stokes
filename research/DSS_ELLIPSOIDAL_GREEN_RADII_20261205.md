# Ellipsoidal periodic Green radii gate for directional nonlinear coupling
Date: 2026-12-05. Status: finite-dimensional conditional certificate lemma; no Navier-Stokes profile certified.
Parent: DSS_PHASE_WEIGHTED_GREEN_RADII_GATE_20261205.md. Independent extension to a matrix weight. Observed base 8abab811509e6cebd3b87c5a131b38339021ac07.

## 1. Matrix-valued evaluation envelope
Let L=d/ds+A(s) with periodic A in L^2 on a period S>0, with monodromy having no fixed vector. Let K_s denote the bounded evaluation map F -> (L^{-1} F)(s) from periodic L^2 to C^n. For H_s=I-Phi(s,s-S) and Phi the fundamental evolution of y'=-Ay, variation of constants gives
  K_s K_s^*=H_s^{-1}(integral_(s-S)^s Phi(s,t)Phi(s,t)^* dt)H_s^{-*}.
Let T(s) be a pointwise specified, measurable periodic invertible matrix with uniformly bounded T and T^{-1}. Suppose the certified Loewner bound K_s K_s^* <= T(s) T(s)^* holds for every s. Then
  ||L^{-1}F||_T := sup_s ||T(s)^{-1}(L^{-1}F)(s)|| <= ||F||_2.
This norm on continuous periodic functions is complete by its equivalence to the ordinary sup norm. A piecewise constant T is allowed if the envelope holds also at the specified node values. An a.e. variant can use essential sup, but a pointwise nonzero test then needs separate pointwise bounds or continuity of the envelope.

## 2. Directional nonlinear radii gate
Suppose an approximate solution c0 in periodic H^1 has exact residual expansion
  N(c0+h)=e+Lh+B(s)h+Q_s(h,h),
with e in L^2, B a measurable matrix, Q a measurable bilinear map. Define
  E=||e||_2,
  beta=|| ||B(s)T(s)||_op ||_2,
  gamma=|| sup_(|x|,|y|<=1) |Q_s(T(s)x,T(s)y)| ||_2.
Assume all three finite. For ||h||_T<=R,
  ||B h||_2<=beta R,  ||Q(h,h)||_2<=gamma R^2.
For h,k in the same ball the bilinear difference gives Lipschitz bound 2 gamma R ||h-k||_T. Therefore if
  E+beta R+gamma R^2<=R,  beta+2 gamma R<1,
the map -L^{-1}(e+Bh+Q(h,h)) preserves the complete ball and contracts there, proving a unique zero in the ball. Its H^1 regularity follows from the ODE. If at one phase ||T^{-1} c0||>R then the exact zero c0+h is nonzero there. These estimates respect directional coupling, unlike replacing T by ||T|| I.

For rational T, B and a rational outward b>=0, the condition (BT)(BT)^* <= b^2 I is a rational PSD test. For a bilinear coefficient matrix Qflat acting on the tensor x tensor y, gamma's integrand is bounded by ||Qflat (T tensor T)||_op because ||x tensor y||=||x|| ||y||. This is a sufficient, not necessarily exact, bound on the bilinear norm. Use outward interval bounds for actual time-varying coefficients. Piecewise constant outward b_i,q_i give beta^2<=sum h_i b_i^2 and gamma^2<=sum h_i q_i^2.

## 3. Exact separating fixture
Take S=1 and constant A=diag(1/4,4), B=diag(0,1), Q(x,y)=(0,x_2 y_2). The scalar periodic evaluation gain squared for a>0 is g(a)=(1+exp(-a))/(2a(1-exp(-a))). This follows by integrating the squared scalar kernel. Since exp(a)>=1+a,
  g(1/4)<=18<25,   g(4)<=3/16<1/4.
Thus T=diag(5,1/2) encloses the exact Green Gram at all phases, beta=1/2 and gamma=1/4. Any scalar envelope for the first direction must be at least 4 (take F=(1,0) constant); hence the scalar sufficient beta is at least 4 and cannot certify contraction. In contrast, for E<=1/16 and R=1/4 the ellipsoidal gate gives
  E+beta R+gamma R^2 <=13/64<1/4,
  beta+2 gamma R=5/8<1.
For instance, an abstract coefficient equation with this expansion about c0=(0,1) is certified nonzero by ||T^-1 c0||=2>R. It is only a synthetic radii-polynomial example, not a PDE coefficient construction.

## 4. Interface with kernel residual verification
A directional envelope can itself be certified without square roots of matrices: to bound ||T^{-1}K_s|| directly, precondition the boundary equation H_s T x=integral Phi F with a matrix C approximating (H_s T)^(-1). For P approximating C Phi with endpoint op error E0 and L2 op error E2, let
  q=||I-CT+P(s-S)T||+E0||T||.
When q<1, the Neumann series and the Gram bound b^2>=lambda_max(integral PP^*) imply ||T^{-1} K_s|| <=(b+E2)/(1-q). The condition b+E2<=1-q supplies the required envelope. The signs follow from I-C H_s T=I-CT+C Phi(s,s-S)T. This is independent of unitarity and can use exact-rational kernel residual bounds. The test needs coverage of every phase; anchor data alone do not establish a full-period envelope.
The companion exact-rational checks validate the scalar majorants, directional separating example and strict gate arithmetic. No actual PDE residual, pressure coupling, tail, Floquet spectrum or finite-energy reconstruction is certified.
