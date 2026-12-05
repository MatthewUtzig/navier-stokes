# Nonzero radial trace via the L3 endpoint Liouville argument

**Date:** 2026-12-05  
**Status:** conditional Liouville lemma; the profile-induced solution must satisfy the standard suitable/Leray hypotheses of the endpoint criterion.  
**Purpose:** close the \(L_0>0\) step after the radial flux identity.

## 1. Hypothesis to rule out

Suppose the radial flux identity gives
\[
S(R)=L_0+O(R^{-2}),
\qquad
S(R)=\left\langle\int_{\mathbb S^2}|RW(s,R\omega)|^2d\omega\right\rangle.
\]
Assume the profile is smooth, DSS (up to rotation), and satisfies the Type-I bound
\[
|W(s,y)|\le C(1+|y|)^{-1}
\]
uniformly in phase.

We show that if \(L_0=0\), then the profile-induced backward DSS solution belongs to the endpoint class \(L^\infty_tL^3_x\). The Escauriaza–Seregin–Šverák endpoint regularity theorem then forces the profile to vanish.

## 2. Zero trace implies uniform-in-phase L2 and L3 integrability

If \(L_0=0\), then the phase-averaged radial trace satisfies
\[
S(R)=O(R^{-2}).
\]

### 2.1 Phasewise transport identity

Define
\[
S(s,R)=R^2\int_{\mathbb S^2}|W(s,R\omega)|^2d\omega.
\]
Differentiating in \(s\) and using the profile equation gives
\[
\partial_sS+\frac12R\partial_RS=\mathcal R(s,R),
\]
where
\[
\mathcal R(s,R)=2R^2\int_{\mathbb S^2}
\left(W\cdot\Delta W-W\cdot(W\cdot\nabla W)-W\cdot\nabla q\right)d\omega.
\]
The uniform tail and decaying pressure bounds imply
\[
|\mathcal R(s,R)|\le CR^{-2}
\]
uniformly in phase.

Let \(\lambda=e^{P/2}\). Integrate the transport identity along the characteristic from \((s,R)\) to \((s+P,\lambda R)\). DSS recurrence gives \(S(s+P,\lambda R)=S(s,\lambda R)\), hence
\[
S(s,\lambda R)=S(s,R)+O(R^{-2})
\]
uniformly in \(s\).

Iterating on geometric radii \(\lambda^m r\), with \(r\) in a fixed fundamental interval \([R_0,\lambda R_0]\), gives a continuous nonnegative limit \(\mathcal L(s,r)\) such that
\[
S(s,\lambda^m r)=\mathcal L(s,r)+O((\lambda^m r)^{-2}).
\]
The phase average of the left side is the radial trace from the flux identity:
\[
\frac1P\int_0^P S(s,\lambda^m r)ds
=L_0+O((\lambda^m r)^{-2}).
\]
Taking \(m\to\infty\) yields
\[
\frac1P\int_0^P\mathcal L(s,r)ds=L_0
\]
for every base radius \(r\) in the fundamental interval.

If \(L_0=0\), nonnegativity and continuity force \(\mathcal L(s,r)=0\) for every phase and base radius. Consequently,
\[
\boxed{S(s,R)=O(R^{-2})\quad\text{uniformly in }s.}
\tag{2.1}
\]

### 2.2 Uniform integrability

Since
\[
\int_{\mathbb S^2}|W(s,R\omega)|^2d\omega
=R^{-2}S(s,R)=O(R^{-4}),
\]
we obtain
\[
\sup_s\|W(s)\|_2^2
\lesssim 1+\int_1^\infty R^{-2}dR<\infty.
\]
The Type-I bound gives
\[
\int_{\mathbb S^2}|W(s,R\omega)|^3d\omega
\le \frac{C}{1+R}
\int_{\mathbb S^2}|W(s,R\omega)|^2d\omega
=O(R^{-5})
\]
uniformly in phase. Hence
\[
\sup_s\|W(s)\|_3^3
\lesssim 1+\int_1^\infty R^2R^{-5}dR<\infty.
\tag{2.2}
\]

## 3. Profile-induced physical solution

For \(t<T\), define
\[
u(t,x)=(T-t)^{-1/2}
W\left(\log\frac1{T-t},\frac{x}{\sqrt{T-t}}\right).
\]
The profile equation makes \(u\) an exact smooth unforced Navier–Stokes solution on \(t<T\).

The scale-invariant norm satisfies
\[
\|u(t)\|_3=\|W(s)\|_3,
\]
and the energy norm scales as
\[
\|u(t)\|_2^2=(T-t)^{1/2}\|W(s)\|_2^2\longrightarrow0.
\]
The profile's \(\dot H^1\) tail bound gives
\[
\int_{t_0}^T\|\nabla u(t)\|_2^2dt
\lesssim\int_{t_0}^T(T-t)^{-1/2}dt<\infty.
\]
Thus the profile-induced solution has finite energy and finite dissipation up to \(T\). Extending it by zero for \(t\ge T\) is compatible with the weak formulation because its L2 trace at \(T\) is zero. The local energy inequality must be checked by passing to the limit in the smooth identity on \(t<T\). The pressure is the decaying Leray pressure, so the usual Riesz-transform estimates apply to \(u\otimes u\).

## 4. Endpoint regularity forces the profile to vanish

Under the preceding suitable/Leray hypotheses, the Escauriaza–Seregin–Šverák endpoint criterion says that a suitable solution with
\[
u\in L^\infty_tL^3_x
\]
cannot develop a singularity at \(T\). Therefore \(u\) extends smoothly through \(T\).

For every fixed compact set in similarity coordinates,
\[
W(s,y)=\sqrt{T-t}\,u(t,\sqrt{T-t}\,y)\longrightarrow0
\qquad(t\uparrow T).
\]
In particular, for every fixed \(R\),
\[
\int_{B_R}|W(s,y)|^2dy\longrightarrow0.
\]
But this ball integral is periodic in \(s\), because the DSS recurrence is a rotation and rotations preserve balls. A periodic nonnegative function that tends to zero must be identically zero. Hence \(W\equiv0\).

Thus every nonzero profile in this class must satisfy
\[
\boxed{L_0>0.}
\]

## 5. Verification boundary

The argument requires:

1. The radial flux identity gives \(S(R)=L_0+O(R^{-2})\).
2. The profile derivative and decaying pressure bounds make the phasewise transport residual \(O(R^{-2})\).
3. The DSS recurrence is exact up to a fixed orthogonal rotation.
4. The profile-induced solution extends as a suitable Leray solution through its zero L2 trace at \(T\).
5. The endpoint regularity theorem applies to that solution.

The phasewise transport recurrence in Section 2.1 is important: a phase-averaged trace limit alone does not automatically give uniform-in-phase L2/L3 bounds.

## Reference

L. Escauriaza, G. Seregin and V. Šverák, “L_{3,\infty}-solutions of the Navier–Stokes equations and backward uniqueness,” *Russian Mathematical Surveys* **58** (2003), no. 2, 211–250. The endpoint criterion is applied only after the suitable/Leray hypotheses above have been verified.
