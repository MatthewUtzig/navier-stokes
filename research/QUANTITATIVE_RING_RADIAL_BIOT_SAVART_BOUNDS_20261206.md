# Quantitative bounds for the radial Biot–Savart velocity of a coaxial ring

**Date:** 2026-12-06  
**Status:** rigorous kernel estimate for ideal thin filaments; not a Navier–Stokes blow-up result.

## Statement

Let a source circular filament have radius $R_s>0$, signed circulation $\Gamma_s$, and axial displacement $h\ne0$ from a target point at radius $R_t>0$. Set
\[
 A=R_s^2+R_t^2+h^2,\qquad B=2R_sR_t.
\]
The radial velocity is
\[
 u_r=\frac{\Gamma_s R_s h}{4\pi}I(A,B),\qquad
 I(A,B)=\int_0^{2\pi}\frac{\cos\phi}{(A-B\cos\phi)^{3/2}}\,d\phi.
\]
Since $A-B=(R_s-R_t)^2+h^2>0$, the integral is well-defined.

The angular-pairing argument in `ARBITRARY_RADIUS_RING_RADIAL_KERNEL_SIGN_LEMMA_20261206.md` proves $I(A,B)>0$. The same representation gives the quantitative two-sided estimate
\[
 \boxed{\frac{3\pi B}{2(A+B)^{5/2}}
 \le I(A,B)\le
 \frac{3\pi B}{2(A-B)^{5/2}}.}
 \tag{1}
\]
Consequently,
\[
\boxed{
\frac{3|\Gamma_s|R_s^2R_t|h|}
 {4\big((R_s+R_t)^2+h^2\big)^{5/2}}
\le |u_r|\le
\frac{3|\Gamma_s|R_s^2R_t|h|}
 {4\big((R_s-R_t)^2+h^2\big)^{5/2}}.}
\tag{2}
\]
Both constants are explicit and no equal-radius assumption is used.

## Proof

Pair the angle $\phi$ with $\phi+\pi$ and use symmetry:
\[
I(A,B)=\int_{-\pi/2}^{\pi/2}\!
x\big[(A-Bx)^{-3/2}-(A+Bx)^{-3/2}\big]d\theta,
\qquad x=\cos\theta\in[0,1].
\]
For $x\in[0,1]$, the fundamental theorem of calculus gives
\[
(A-Bx)^{-3/2}-(A+Bx)^{-3/2}
=\frac32\int_{A-Bx}^{A+Bx}s^{-5/2}\,ds.
\]
Throughout this integration interval,
$A-Bx\le s\le A+Bx$. Therefore
\[
\frac{3Bx}{(A+Bx)^{5/2}}
\le (A-Bx)^{-3/2}-(A+Bx)^{-3/2}
\le \frac{3Bx}{(A-Bx)^{5/2}}.
\]
Multiplying by $x\ge0$, and using
$A-B\le A-Bx\le A+Bx\le A+B$, yields
\[
\frac{3B x^2}{(A+B)^{5/2}}
\le x\big[(A-Bx)^{-3/2}-(A+Bx)^{-3/2}\big]
\le \frac{3B x^2}{(A-B)^{5/2}}.
\]
Integrate over $[-\pi/2,\pi/2]$ and use
$\int_{-\pi/2}^{\pi/2}\cos^2\theta\,d\theta=\pi/2$.
This proves (1). Substituting $A\pm B=(R_s\pm R_t)^2+h^2$ into the Biot–Savart formula proves (2).

## Consequences and scope

1. The sign is still $\operatorname{sgn}(u_r)=\operatorname{sgn}(\Gamma_s h)$.
2. For $|h|\gg R_s+R_t$, both bounds have the same $|h|^{-4}$ order. Thus the mutual radial interaction has a rigorously controlled far-separation scale.
3. The upper bound becomes large as $R_s\to R_t$ and $h\to0$, reflecting the thin-filament singularity. It is not a uniform finite-core estimate.
4. For a finite array, summing (2) term-by-term gives absolute upper bounds on the thin-filament radial velocity contributions. A lower bound on the magnitude of the signed sum does **not** follow because different source circulations can cancel.
5. These estimates do not include viscosity, finite-core regularization, self-induction, curvature evolution, or reconnection. They prove neither a ring-collapse ODE nor a Navier–Stokes singularity.

## Verification note

The proof is analytic and reduces to the fundamental theorem of calculus plus the exact integral of $\cos^2\theta$. No numerical quadrature or floating-point certificate is used. The estimate is an auxiliary kernel lemma intended to make later ring-array estimates quantitative; all PDE and finite-energy matching obligations remain separate.
