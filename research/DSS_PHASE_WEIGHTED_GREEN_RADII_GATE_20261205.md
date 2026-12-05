# Phase-weighted monodromy Green inverse and quadratic residual gate
Date: 2026-12-05. Status: analytic finite-dimensional periodic coefficient existence lemma; not a profile or blow-up certificate.
Parents: DSS_SHARP_POINTWISE_MONODROMY_INVERSE_20261205.md; QUADRATIC_BLOCK_RADII_BOX_20261205.md.

## 1. Time-dependent scalar damping
Let S>0, a real periodic L2 coefficient, K periodic bounded skew-Hermitian, F periodic L2, and L0=d/ds+a(s)I+K(s). Let U(s,t) be the skew evolution and M_s=U(s,s-S). Put
  A=int_0^S a(t)dt, r=exp(-A), delta=sigma_min(I-r*M_0).
The M_s are unitarily conjugate, so delta is phase independent. Assume delta>0. Set
  J(s)=int_(s-S)^s exp(-2 int_t^s a(v)dv)dt,
  w(s)=sqrt(J(s))/delta.
The periodic scalar J is continuous and strictly positive; it obeys
  J'(s)=1-exp(-2A)-2a(s)J(s) a.e.
By variation of constants, for the unique periodic H1 solution c,
  c(s)=(I-r*M_s)^(-1) int_(s-S)^s exp(-int_t^s a) U(s,t)F(t)dt.
The integral operator times its adjoint is J(s)I, by unitarity. Thus the exact norm of evaluation at s is w(s). Equip continuous periodic functions with ||c||_w=sup_s |c(s)|/w(s). Then ||L0^(-1)||_(L2->C_w)=1, including sharpness. Boundedness of c and a in L2 ensure H1 regularity from the ODE. No pointwise diagonalization or commuting K hypothesis is needed.

## 2. Phase-aware linear gate
Let B(s) be measurable periodic with operator norm in L2. Define
  beta=(int_0^S ||B(s)||_op^2 w(s)^2 ds)^(1/2).
If beta<1, L0+B is bijective H1_per -> L2_per and its solution obeys
  |c(s)| <= w(s)/(1-beta) * ||F||_2.
Indeed the map L0^(-1)(F-Bc) contracts in C_w since ||Bc||_2<=beta||c||_w. This improves the sufficient test ||w||_infty || ||B|| ||_2<1 when the variation of w matters.

## 3. Nonlinear local certificate
Suppose a proposed finite-dimensional periodic coefficient c0 in H1 has an exact residual expansion
  F(c0+h)=e+(L0+B)h+Q_s(h,h),
where e in L2, and measurable periodic bilinear maps Q_s have L2 operator norm q(s) (symmetry not required). Define
  E=||e||_2, gamma=||q(s)w(s)^2||_2.
If there exists R>0 with
  E+beta*R+gamma*R^2 <= R,
  beta+2*gamma*R < 1,
then F has exactly one zero in ||h||_w<=R. Proof: the map -L0^(-1)(e+Bh+Q(h,h)) preserves this closed ball and contracts there, since
  Q(h,h)-Q(k,k)=Q(h-k,h)+Q(k,h-k).
The solution belongs to H1 from the differential equation. For gamma>0, beta<1 and 4 gamma E < (1-beta)^2, the smaller quadratic root is a valid radius when E>0 (if E=0, any sufficiently small positive radius works). For gamma=0 use any R>=E/(1-beta) with R>0. A nontriviality check at a fixed phase is |c0(s0)|>R w(s0). All certified upper bounds on E,beta,gamma may replace the exact norms. This is a concrete specialization of a radii argument with an exact phase-weighted Green inverse; it does not assert that the PDE is already reduced to these finite-dimensional equations.

## 4. Exact example where the unweighted gate fails
Use S=2, h(s)=1+s for 0<=s<=1 and h(s)=3-s for 1<=s<=2, extended periodically. Take a=h'/h and a constant skew generator giving M=-I. The mean damping vanishes. Then delta=2 and int_0^2 h^2=14/3, so w^2=7/(6 h^2).
Let ||B(s)||_op=h(s)/2 (e.g. B(s)=h(s)I/2). The phase-weighted beta^2=7/12<1, but the unweighted bound ||w||_infty^2 int ||B||^2 =49/36>1. Thus the old sufficient test fails although the new one certifies the inverse. If q(s)=h(s)^2/10, gamma^2=49/1800<1/36; beta<=4/5, gamma<=1/6. With E<=1/50 and R=1/8, both rational inequalities in section 3 hold. This is a synthetic coefficient example, not a Navier-Stokes residual or profile.

## 5. Reproducibility and scope
The companion exact-rational script checks the piecewise-linear integral and gate arithmetic, including strict contraction versus equality. It does not compute any Navier-Stokes monodromy or interval certificate. To apply the theorem to blow-up, supply the actual nonzero finite/infinite profile system with pressure, nonlinear residual, rigorous tail/remainder control, and the finite-energy stability/reconstruction theorem. This note only closes a conditional local periodic coefficient gate.
