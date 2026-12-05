# Local period-error stability implies BKM divergence for weak DSS profiles

**Date:** 2026-12-05
**Status:** conditional transfer theorem; exact-rational certificate checker supplied.
**Target:** unforced three-dimensional incompressible Navier–Stokes.

This strengthens `DSS_WEAK_PROFILE_TO_BKM_TRANSFER.md`. The earlier result assumes
global homogeneous-\\dot H^1 tracking error tends to zero. The proof only uses the
curl error on one finite ball, integrated over each similarity period.

## 1. Profile mass

Let (P>0), (Q\in O(3)), and let (W(s,y)) be a nonzero relatively
periodic divergence-free profile:
[
W(s+P,y)=QW(s,Q^{-1}y).
]
Assume (W(s)\in L^6(\mathbb R^3)) and its weak gradient (G=\nabla W)
satisfies
[
\int_{\mathbb R^3}\|G(s,y)\|_{op}^2\,dy\le C_G
\quad\text{for a.e. }s,
\qquad C_G>0.
]
The dimension-three matrix inequality
[
|\nabla W|_{HS}^2\le3\|G\|_{op}^2
]
and the homogeneous Hodge identity for divergence-free fields give
[
\int_{\mathbb R^3}|\operatorname{curl}W(s,y)|^2dy\le3C_G.
]
Nontriviality and (L^6)-integrability imply that the curl is not zero almost everywhere on the period cylinder: if it vanished, then for almost every phase the homogeneous Hodge identity and divergence-free condition would force \(\nabla W=0\); spatial constancy together with \(W(s)\in L^6(\mathbb R^3)\) would force \(W=0\), contradicting nontriviality. By monotone convergence, some
finite (R>0) has
[
A_R:=\int_0^P\int_{B_R}|\operatorname{curl}W|^2,dy\,ds>0.
]
Set (e_R(s)=\int_{B_R}|\operatorname{curl}W(s)|^2dy). Relative
periodicity under an orthogonal map preserves the ball and curl magnitude,
so (e_R) is (P)-periodic and (0\le e_R(s)\le3C_G) almost everywhere.

For (F_R(s)=\sqrt{e_R(s)}), the pointwise inequality
[
\sqrt e\ge\frac{e}{\sqrt{3C_G}}
\quad(0\le e\le3C_G)
]
therefore yields, on every complete similarity period
(I_n=[s_0+nP,s_0+(n+1)P]),
[
\int_{I_n}F_R(s)\,ds\ge\frac{A_R}{\sqrt{3C_G}}=:L_R>0.
\tag{1}
]

## 2. Local period-error theorem

Let (U=W+E) be the similarity representation of a classical,
divergence-free solution of the unforced Navier–Stokes equations (f≡0)
up to a finite terminal time. No
global (\dot H^1) bound or convergence of (E) is assumed. It is enough
that (\operatorname{curl}E\in L^1_{loc}(ds;L^2(B_R))) on late periods.

Define the local period error
[
\eta_n:=\int_{I_n}
\|\operatorname{curl}E(s)\|_{L^2(B_R)}\,ds.
\]
Suppose
[
\limsup_{n\to\infty}\eta_n<L_R.
\tag{2}
]
The reverse triangle inequality in (L^2(B_R)) gives almost everywhere
[
\|\operatorname{curl}U(s)\|_{L^2(B_R)}
\ge F_R(s)-\|\operatorname{curl}E(s)\|_{L^2(B_R)}.
]
Also,
[
\|\operatorname{curl}U(s)\|_{L^\infty(\mathbb R^3)}
\ge |B_R|^{-1/2}
\|\operatorname{curl}U(s)\|_{L^2(B_R)}.
]
Integrating over (I_n), using (1), and taking the lower limit proves
[
\boxed{
\liminf_{n\to\infty}\int_{I_n}
\|\operatorname{curl}U(s)\|_\infty ds
\ge
\frac{A_R/\sqrt{3C_G}-\limsup_n\eta_n}
{\sqrt{|B_R|}}>0.
}
\tag{3}
]
Thus every sufficiently late similarity period contributes a uniformly
positive amount to the BKM integral.

## 3. Physical-time consequence

With (\tau=T-t), (s=-\log(\tau/T)), (y=x/\sqrt\tau), and
(u(t,x)=\tau^{-1/2}U(s,y)),
[
\omega(t,x)=\tau^{-1}(\operatorname{curl}U)(s,y),
\qquad dt=\tau\,ds.
]
Consequently,
[
\int_{t_0}^{T}\|\omega(t)\|_\infty dt
=\int_{s_0}^{\infty}\|\operatorname{curl}U(s)\|_\infty ds
=\infty
]
by summing (3). The Beale–Kato–Majda continuation criterion then
precludes a smooth extension through (T).

The new hypothesis (2) is strictly weaker than global
\(\dot H^1\)-tracking convergence: it only controls the local curl error
on the one ball carrying positive profile vorticity mass, and only after
integration over each period. It also permits a nonzero persistent error
budget, provided that budget remains below the profile's positive
phase-average mass.

## 4. Exact-rational certificate interface

The checker accepts:
- (a_R>0), a rational lower bound for (A_R);
- (C_G>0), a rational upper bound for the operator-gradient integral;
- (P>0), the similarity period;
- integer (R\ge1);
- (b_R\ge0), an eventual uniform upper bound for every late-period
  (eta_n), with (b_R<a_R/\sqrt{3C_G}).

It computes outward rational upper bounds (q_G\ge\sqrt{3C_G}) and
(q_V\ge\sqrt{88R^3/21}>\sqrt{|B_R|}), using (\pi<22/7).
The certified per-period lower bound is
[
\frac{a_R/q_G-b_R}{q_V}>0.
]
All arithmetic is exact rational arithmetic. The checker does not verify
the PDE profile, the mass lower bound, or the tracking-error receipt; those
remain independently certified inputs.

## 5. Evidence boundary and remaining gates

This is a conditional transfer theorem, not a profile construction or an
unconditional Navier–Stokes blowup theorem. It does not establish that the
Alpöge–Buckmaster certificate exists, that the profile satisfies every
paper/Lean hypothesis, that a finite-energy smooth initial datum generates
a solution tracking the profile locally, or that the physical equation is
exactly unforced.

The useful next target is now sharper: prove the eventual local period-error
bound (2) on the finite ball (B_R), rather than global homogeneous-(H^1)
convergence. A localized stability theorem or a direct local energy estimate
may be sufficient.
