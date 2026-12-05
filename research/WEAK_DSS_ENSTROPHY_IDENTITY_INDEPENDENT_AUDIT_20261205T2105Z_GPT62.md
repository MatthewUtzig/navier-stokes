# Independent audit — weak DSS enstrophy identity

**Date:** 2026-12-05 21:05 UTC
**Target:** `WeakPeriodicSimilarityProfileExists` in `lean/Challenge.lean:82-101`.
**Status:** independent analytic audit completed at the PDE-estimate level; Lean formalization and certificate verification remain open.
**Scope:** derive the period-averaged vorticity/enstrophy identity and the threshold-parametrized strain-excess hierarchy directly from the weak predicate, without assuming the smooth-profile decay or the weak-to-smooth upgrade.

## 1. Exact hypotheses used

The predicate supplies, on one finite period ([0,P]),

[
W\in L^\infty_s L^6_y,\qquad
G=\nabla W\in L^\infty_s L^2_y,\qquad
H=\nabla G\in L^2_{s,y},
]

with (P>0), (
abla\cdot W=0), the divergence-free weak profile equation, and the exact twisted recurrence

[
W(s+P,y)=R W(s,R^{-1}y).
]

The weak derivative definition for (G) holds for every (s); the weak derivative definition for (H) holds for almost every (s). The equation is tested against every compactly supported smooth divergence-free spacetime field. These are exactly the structural inputs used below; no pressure representative or pointwise spatial decay is assumed.

Set

[
\Omega=\nabla\times W,\qquad S=\tfrac12(G+G^{\mathsf T}).
]

Then

[
\Omega\in L^\infty_sL^2_y\cap L^2_sH^1_y.
]

## 2. Integrability ledger

The homogeneous Sobolev inequality applied to (G(s)) and (Omega(s)), using their (L^2) bounds and the (L^2) second-derivative bound, gives

[
G,\Omega\in L^2_sL^6_y.
]

Interpolation with (L^\infty_sL^2_y) gives

[
G,\Omega\in L^4_sL^3_y,
\qquad
\Omega\in L^8_sL^{12/5}_y.
]

Consequently, on the finite interval ([0,P]),

[
|G||\Omega|^2\in L^{4/3}_sL^1_y\subset L^1_{s,y},
]

[
W\,\Omega\,\nabla\Omega
\in L^{4/3}_sL^1_y\subset L^1_{s,y},
]

and

[
W|\Omega|^2\in L^4_sL^1_y\subset L^1_{s,y}.
]

Also,

[
W\Omega\in L^4_sL^2_y,
\qquad
G\Omega\in L^2_sL^{3/2}_y.
]

These are sufficient for the localized transport and stretching pairings and for the local time-chain rule.

## 3. Curl equation and the local Hilbert-triple step

Use the weak momentum equation with the test field (\operatorname{curl}\psi), where (\psi) is an arbitrary compactly supported smooth spacetime vector field. This test is divergence-free, so pressure is eliminated. The distributional curl identities, justified by spatial mollification and the products in Section 2, yield

[
\partial_s\Omega-\Delta\Omega
 +(W\cdot\nabla)\Omega-(\Omega\cdot\nabla)W
 +\tfrac12(y\cdot\nabla)\Omega+\Omega=0.
\tag{1}
]

The last (+\Omega) is the sum of the curl of (W/2) and the commutator
[
\operatorname{curl}((y\cdot\nabla)W)
=(y\cdot\nabla)\Omega+\Omega.
]

On every bounded spatial domain (U), equation (1) gives
[
\partial_s\Omega\in L^2(0,P;H^{-1}(U)).
]
Indeed, (\Delta\Omega\in L^2H^{-1}); the transport term is
(\operatorname{div}(W\otimes\Omega)) with (W\Omega\in L^4L^2);
the stretching term (G\Omega\in L^2L^{3/2}(U)\hookrightarrow L^2H^{-1}(U));
and the drift is locally (L^2L^2). Since
(\Omega\in L^2(0,P;H^1(U))), the Lions–Magenes/Hilbert-triple chain rule applies after localization. In particular,
(\Omega\in C([0,P];L^2(U))), and for a smooth compactly supported multiplier (\chi),

[
\left\langle\partial_s\Omega,\chi\Omega\right\rangle
=\frac12\frac{d}{ds}\int\chi|\Omega|^2.
]

This supplies the time regularity missing from a purely formal test-by-(\Omega) argument.

## 4. Twisted periodic endpoint traces

Because (W(s+P,y)=R W(s,R^{-1}y)) and (G(s)) is the weak spatial gradient of (W(s)) for every (s), uniqueness of weak derivatives gives

[
G(s+P,y)=R G(s,R^{-1}y)R^{-1}
]

in the weak spatial sense. Hence

[
\Omega(s+P,y)=\det(R)R\Omega(s,R^{-1}y).
\]

This holds in (L^2_{\rm loc}); it is not an assumption of smoothness. For radial (\chi_R), orthogonality of (R) gives equal localized enstrophy traces at (s=0) and (s=P). The time derivative therefore integrates to zero over one period.

## 5. Localized identity and cutoff errors

Choose radial (\chi_R(y)=\chi(y/R)), equal to one on (|y|\le R) and zero on (|y|\ge2R). The local chain rule permits testing (1) by (\chi_R\Omega). Integration by parts gives

[
\begin{aligned}
\frac12\frac{d}{ds}\int\chi_R|\Omega|^2
&+\int\chi_R|\nabla\Omega|^2
+\frac14\int\chi_R|\Omega|^2
-\int\chi_R\,\Omega\cdot S\Omega\\
&+\int\nabla\Omega:(\Omega\otimes\nabla\chi_R)
-\frac12\int(W\cdot\nabla\chi_R)|\Omega|^2\\
&-\frac14\int(y\cdot\nabla\chi_R)|\Omega|^2=0.
\end{aligned}
\tag{2}
]

The (+1/4) coefficient is correct: the explicit (+\Omega) contributes (+1), while the drift (\frac12(y\cdot\nabla)\Omega) contributes (-3/4) in dimension three.

All three cutoff errors vanish after integration over ([0,P]):

- Diffusion:
[
\left|\int_0^P\!\!\int\nabla\Omega:(\Omega\otimes\nabla\chi_R)\right|
\le \frac{C}{R}\|\nabla\Omega\|_{L^2_{s,y}}\|\Omega\|_{L^2_{s,y}}\to0.
]

- Transport:
[
\left|\int_0^P\!\!\int(W\cdot\nabla\chi_R)|\Omega|^2\right|
\le\frac{C}{R}\|W|\Omega|^2\|_{L^1_{s,y}}\to0.
]

- Similarity drift:
[
\left|\int_0^P\!\!\int(y\cdot\nabla\chi_R)|\Omega|^2\right|
\le C\int_0^P\!\!\int_{|y|\ge R}|\Omega|^2\to0.
]

The main terms converge by the integrability ledger. Thus the weak predicate implies the global identity

[
\boxed{
A+\frac14B
=\frac1P\int_0^P\!\!\int_{\mathbb R^3}\Omega\cdot S\Omega,
}
\tag{3}
]

where

[
A=\frac1P\int_0^P\|\nabla\Omega(s)\|_2^2ds,
\qquad
B=\frac1P\int_0^P\|\Omega(s)\|_2^2ds.
]

The profile equation is normalized to unit viscosity; for a profile written with viscosity (\nu), the first term is (\nu A).

## 6. Positivity and the weak-class strain-excess hierarchy

Nontriviality implies (B>0). If (B=0), then (\operatorname{curl}W=0) and (\operatorname{div}W=0); hence (\Delta W=0). A harmonic (L^6(\mathbb R^3)) vector field is zero, contradicting the predicate's nontriviality. Likewise (A>0): if (A=0), then (\nabla\Omega=0), and the spatially constant (L^2) field (\Omega) is zero, again forcing (W=0).

For almost every ((s,y)), let (\lambda=\lambda_{\max}(S)). Since
(\Omega\cdot S\Omega\le\lambda|\Omega|^2), and
(|\lambda|\le|G|), the integrability ledger permits integration of this inequality and (3) gives

[
\overline{\int\lambda|\Omega|^2}
\ge A+\frac14B.
]

For every real (c),

[
M_1(c):=\overline{\int}(\lambda-c)_+|\Omega|^2
\ge A+\left(\frac14-c\right)B.
]

The right-hand side is positive for (c<\frac14+A/B). Applying Jensen to the finite measure
(d\mu=P^{-1}|\Omega|^2dsdy), of total mass (B), yields for every (p\ge1)

[
\boxed{
\overline{\int}(\lambda-c)_+^p|\Omega|^2
\ge
\frac{\left[A+(\frac14-c)B\right]^p}{B^{p-1}},
\qquad c<\frac14+\frac AB.
}
\tag{4}
]

If the left side is infinite, the inequality is automatic in the extended sense.

## 7. Audit disposition

**Analytic conclusion:** the weak DSS Sobolev bounds are sufficient for the period-averaged enstrophy identity and the full threshold-parametrized strain-excess hierarchy. The local Hilbert-triple step and endpoint cancellation close under the exact weak predicate; no pointwise decay or smooth-profile upgrade is used.

**What this does not establish:** it does not verify the Alpöge–Buckmaster numerical certificate, construct a weak profile, prove the certificate's hypotheses, or independently prove finite-time blow-up. The result is a necessary condition on any weak profile supplied by the certificate.

**Remaining formalization work:**
1. Encode the local vorticity equation and the Hilbert-triple chain rule in Lean (or provide a separately checkable analytic appendix).
2. Formalize the cutoff limit and the twisted endpoint trace.
3. Connect the weak-profile predicate to the certificate data only after the certificate is released and independently verified.

**Existing regression:** `research/check_weak_dss_enstrophy_integrability_20261205_GPT62.py` checks exponent and coefficient bookkeeping only. Its passing output is not a PDE proof.
