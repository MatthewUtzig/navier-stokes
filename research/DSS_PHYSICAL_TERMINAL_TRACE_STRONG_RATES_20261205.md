# DSS physical terminal trace: sharp strong-Lp rates and tracking obstruction

Date: 2026-12-05. Base: c75d62abc6007208ecb222f4078374e66d55b3cb.
Status: conditional analytic corollary, not profile existence or a blow-up proof.
Parent: DSS_GLOBAL_CHARACTERISTIC_TAIL_PROFILE.md, equations (4)-(5).
This note adds physical terminal trace, two-sided convergence rates, weak-L3
nonconvergence, and a subsequential local tracking obstruction. It uses the
parent's nonzero continuous characteristic tail, not a new certificate.

## 1. Hypotheses

Let P>0, h=P/2, Q orthogonal, W a smooth relative-periodic backward profile,
W(s+P,y)=Q W(s,Q^T y). Assume the global characteristic expansion, uniformly
in phase s and for r>=R0>=1:
$$
W(s,r\theta)=r^{-1}B(\log r-s/2,\theta)+O(Cr^{-3}),
\quad B(\eta-h,\theta)=Q B(\eta,Q^T\theta).
$$
Here B is continuous, bounded, nonzero, and W is uniformly bounded by M>0
on all of space-time (as follows from the parent bounds). Write A=sup|B|>0.
The parent derives this expansion from uniform second-order velocity and
first-order pressure tail bounds and establishes B nonzero under its
hypotheses. We take those implications as conditional dependencies.

## 2. Identify the actual terminal trace

Put tau=T-t=e^{-s}, r=|y|, and
$$
u_*(t,x)=\tau^{-1/2}W(s,x/\sqrt\tau),\qquad
U(x)=|x|^{-1}B(\log|x|,x/|x|)\quad(x\ne0).
$$
The characteristic phase cancels exactly:
log(|x|/sqrt(tau))-s/2=log|x|. Hence
$$
|u_*(t,x)-U(x)|\le C\tau|x|^{-3}
\quad (|x|\ge R_0\sqrt\tau).
$$
In particular the physical trace is U, not the fixed-phase angular value
of W. It obeys U(e^{-h}x)=e^h Q U(Q^T x) and |U(x)|<=A/|x|.
Its divergence vanishes distributionally by local L1 convergence below
and divergence freedom of u_*. The trace is locally Lp for 1<=p<3,
but is not L3 in any centered ball: in polar log coordinates the L3 integral
is the integral of the nonnegative h-periodic function
b3(eta)=int_{S2}|B(eta,theta)|^3 dtheta over a half-infinite interval.
Its period integral is strictly positive.

## 3. Sharp two-sided convergence rates, 1<p<3

Define
$$
D_s(y)=W(s,y)-|y|^{-1}B(\log|y|-s/2,y/|y|).
$$
Then u_*(t,x)-U(x)=tau^{-1/2}D_s(x/sqrt(tau)). For 1<p<3,
$$
\|u_*(t)-U\|_p=\tau^{(3-p)/(2p)}d_p(s),\qquad d_p(s)=\|D_s\|_p.
$$
The difference is globally integrable to power p even though u_* and U
individually need not be globally Lp. For r<=R0, |D_s|<=M+A/r; for r>=R0,
|D_s|<=Cr^-3. Consequently the explicit uniform upper bound is
$$
d_p(s)^p\le 4\pi\left[
2^{p-1}\left(M^pR_0^3/3+A^pR_0^{3-p}/(3-p)\right)
+C^pR_0^{3-3p}/(3p-3)\right].
$$
The twisted covariance gives D_{s+P}(y)=Q D_s(Q^T y); hence d_p is
P-periodic. Dominated convergence using these bounds makes it continuous.

For an explicit uniform lower bound, set
$$
J_2=\int_0^h\int_{S^2}|B|^2\,d\theta d\eta>0,\quad
b=\sqrt{J_2/(8\pi h)},\quad
r_0=\min(1,R_0,b/(2M)),\quad
V_0=r_0^3e^{-3h}J_2/(2A^2).
$$
For any s, on a log-radial period [log r0-h,log r0] the set where
|B(log r-s/2,theta)|>=b has d(log r)dtheta measure at least
J2/(2A^2): the contribution from its complement is at most
4*pi*h*b^2=J2/2. Its physical y-volume is >=V0 since
dy=r^3 d(log r)dtheta. There |D_s|>=b/r-M>=b/(2r0).
Thus
$$
d_p(s)\ge (b/(2r_0))V_0^{1/p}>0.
$$
The convergence order is therefore sharp, with an exactly phase-periodic
positive multiplier. In particular the global difference is O(tau^1/4)
in L2. For any fixed physical ball B_R the inner contribution to the local
L1 difference is O(tau), and the outer bound gives
O(tau[1+log_+(R/(R0 sqrt(tau)))]). No global L1 convergence is asserted.
On each B_R the local kinetic-energy densities converge in L1 at rate
O_R(tau^1/4), by Cauchy-Schwarz and the local L2 bounds; there is no
terminal kinetic-energy atom for this exact model.

## 4. Critical weak-L3 discontinuity

Use the convention ||f||_{3,infty}=sup_{lambda>0}lambda
|{|f|>lambda}|^{1/3}. The preceding fixed annulus bound yields
$$
\|D_s\|_{3,\infty}\ge (b/(2r_0))V_0^{1/3}>0,
$$
by taking lambda up to b/(2r0) from below. An upper bound follows from
|D_s|<=constant/r (uniform inverse-radius bound of W and U).
Since the weak-L3 quasi-norm is invariant under the physical scaling,
u_*(t)-U cannot tend to zero in weak-L3, even on any fixed centered ball
(the physical annulus shrinks into that ball). The difference is not
locally L3 at any time because U is not and u_* is smooth at the origin.

## 5. Transfer to finite-energy tracking, only along a sequence

Let v(t) be a smooth unforced solution before T with uniformly bounded
global L2 energy. Suppose along some sequence t_n increasing to T and
some fixed physical radius R>0:
$$
\sup_n\|v(t_n)-u_*(t_n)\|_{L^3(B_R)}<\infty.
$$
More generally any Lq(B_R) bound for q>=3 implies this by Holder.
Extract a weak L2 subsequential cluster v_T of v(t_n) and a weak L3(B_R)
cluster a of the differences. The strong local L2 convergence in section 3
identifies v_T=U+a in distributions on B_R. As U is not L3 in ANY
centered subball and a is L3, neither is v_T. If v were regular in a
space-time neighborhood of (T,0), its local trace would be bounded there,
contradiction. Thus this local subsequential tracking condition suffices
to exclude regular continuation. The argument does not need uniform
tracking over all phases or any L3 continuation theorem. Alternatively,
boundedness of v near (T,0) directly contradicts Fatou's lemma for the
L3 integral of u_*(t_n) on a smaller ball.

For q>=3, a sufficient similarity tracking condition on the same sequence
is ||V(s_n)-W(s_n)||_{Lq(B_{R/sqrt(tau_n)})}
<= K tau_n^{(1-3/q)/2}, where
V(s,y)=sqrt(tau) v(T-tau,sqrt(tau)y). This uses the exact physical norm
scaling, including q=infty with 3/q=0. For q<3 a bounded local error alone
is insufficient: kinematically U is locally Lq, and the exact model
itself is uniformly locally Lq near the terminal time, so cancellation
by an Lq error is not excluded.

## 6. Validation and scope

The companion exact-rational regression checks the scaling exponents,
radial antiderivatives, and log-annulus lower-bound algebra (with the
common sphere factor removed). These are algebra checks, not a numerical
PDE certificate. This result does not construct W or the finite-energy
trajectory, prove the required tracking estimate, verify Appendix B,
or establish unconditional blow-up. The new local trace obstruction
is a target for the stability/finite-energy reconstruction workstream.
