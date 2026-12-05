# Anisotropic Hölder trace interpolation for DSS profiles

**Date:** 2026-12-05
**Status:** conditional geometric lemma with an exact-rational exponent regression.
**Purpose:** weaken the regularity modulus needed to turn a zero spherical-trace limit into an integrable L3 velocity tail.

## 1. Setting

Fix P>0, 0<alpha,beta<=1, and let
\[
Z:[0,P]\times\mathbb S^2\longrightarrow\mathbb R^m
\]
be continuous. Assume separate, uniform Hölder controls
\[
|Z(s,\theta)-Z(s',\theta')|
\leq H|s-s'|^\alpha+L\,d_{\mathbb S^2}(\theta,\theta')^\beta
\tag{1}
\]
for finite H,L>=0. Define
\[
A=\|Z\|_{L^\infty([0,P]\times\mathbb S^2)},\qquad
Q^2=\int_0^P\int_{\mathbb S^2}|Z|^2\,d\theta\,ds.
\]

No endpoint matching in s is needed: the estimate is local on the compact cylinder and uses a one-sided interval if the maximum occurs at an endpoint.

## 2. Two-scale maximum-to-mass inequality

There is c=c(P,alpha,beta)>0 such that
\[
\boxed{
Q^2\geq c A^2
\min\!\left\{P,\left(\frac A H\right)^{1/\alpha}\right\}
\min\!\left\{1,\left(\frac A L\right)^{2/\beta}\right\}.
}
\tag{2}
\]
When H=0, the first minimum is interpreted as P; when L=0, the second is interpreted as 1.

**Proof.** Choose (s0,theta0) where |Z|=A. For a sufficiently small c0=c0(alpha,beta)>0, put
\[
\delta_s=c_0\min\!\left\{P,(A/H)^{1/\alpha}\right\},\qquad
\delta_\theta=c_0\min\!\left\{1,(A/L)^{1/\beta}\right\}.
\]
Choose c0<=1/2 and c0^alpha+c0^beta<=1/2. The time interval of length delta_s can be taken on at least one side of s0; the spherical cap of radius delta_theta has area comparable to delta_theta^2. On their product, (1) gives
\[
|Z(s,\theta)-Z(s_0,\theta_0)|
\leq H\delta_s^\alpha+L\delta_\theta^\beta
\leq A/2.
\]
Thus |Z|>=A/2 on a set of measure at least c(P,alpha,beta) delta_s delta_theta^2. Integrating |Z|^2 proves (2). \(\square\)

## 3. Small-scale interpolation

If both geometric caps in (2) are inactive (in particular H,L>0), then
\[
Q^2\geq c H^{-1/\alpha}L^{-2/\beta}
A^{\,2+1/\alpha+2/\beta}.
\]
Let
\[
D=2+\frac1\alpha+\frac2\beta,\qquad
\delta=\frac2D
=\frac{2\alpha\beta}{2\alpha\beta+\beta+2\alpha}.
\]
Rearranging gives
\[
\boxed{
A\leq C
H^{1/(\alpha D)}
L^{2/(\beta D)}
Q^{2/D}.
}
\tag{3}
\]
The constant may depend on P, alpha and beta, but not on Z.

For a family Z_r with uniform H,L and Q_r^2<=C_1 r^{-2}, the small-scale regime is automatic for sufficiently large r. Indeed, uniform Hölder continuity on a fixed compact cylinder and Q_r->0 first force ||Z_r||_infinity->0; hence both maximizing neighborhoods eventually lie below their fixed geometric caps. Therefore
\[
\|Z_r\|_\infty\leq C_2r^{-2/D}.
\tag{4}
\]

## 4. Consequence for a DSS profile

For
\[
Z_r(s,\theta)=rW(s,r\theta),
\]
suppose (1) holds with constants independent of r, and suppose the zero-limit spherical trace estimate is
\[
\int_0^P\int_{\mathbb S^2}|Z_r(s,\theta)|^2\,d\theta\,ds
\leq Cr^{-2}.
\tag{5}
\]
Then (4) yields
\[
\boxed{
|W(s,r\theta)|\leq Cr^{-1-\delta},
\qquad
\delta=\frac{2}{2+1/\alpha+2/\beta}>0.
}
\tag{6}
\]
Consequently,
\[
\sup_s\int_{|y|\geq R_0}|W(s,y)|^3\,dy
\leq C\int_{R_0}^{\infty}r^{-1-3\delta}\,dr
=\frac{C}{3\delta}R_0^{-3\delta}<\infty.
\]
The compact spatial region is controlled by smoothness, so sup_s ||W(s)||_L3(R3)<infinity.

Examples:
- alpha=beta=1: D=5, delta=2/5.
- alpha=1/5, beta=1: D=9, delta=2/9.
- alpha=1/2, beta=1/3: D=10, delta=1/5.

Every strictly positive pair (alpha,beta) gives a positive tail gain. The gain degenerates as either exponent tends to zero.

## 5. Scope and dependencies

This is a geometric interpolation lemma, not a Navier–Stokes profile-existence theorem or a blow-up theorem. Its application requires independent proofs of:

1. the all-radii spherical trace law and, in the zero-limit case, (5);
2. uniform phase-time and angular Hölder bounds for Z_r;
3. the profile recurrence and the smoothness needed to define the trace;
4. a separate continuation/regularity argument if the resulting L3 bound is to exclude a singularity.

In particular, the weak profile predicate W in L-infinity_s L6_y, grad W in L-infinity_s L2_y, D2 W in L2_s,y does not by itself supply the uniform Hölder bounds in (1). Deriving those bounds from the weak profile equation remains a separate regularity task.

The result only weakens the modulus required for the zero-trace-to-L3-tail implication. It does not validate the numerical certificate, prove a nonzero profile exists, or establish unforced blow-up.

## 6. Reproduction

Run python3 -B research/check_anisotropic_holder_trace_interpolation.py.

The companion uses only fractions.Fraction. It checks the exponent algebra, equivalent closed form for delta, representative cases, monotonicity on a rational grid, and the strict L3-tail integrability exponent. It does not prove the geometric cap estimate or any PDE hypothesis.
