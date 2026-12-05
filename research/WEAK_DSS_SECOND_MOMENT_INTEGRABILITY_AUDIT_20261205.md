# Weak-DSS second-moment estimate: integrability audit and minimal proof

**Date:** 2026-12-05  
**Status:** Proof audit / corrected justification for the conditional estimate in `WEAK_DSS_STRAIN_EXCESS_SECOND_MOMENT_20261205.md`.  
**Scope:** This note does not construct a profile or prove blow-up.

## 1. The integrability point that needs correction

The cited weak-class ledger states
`\nabla W,\Omega\in L^4_s L^3_y`.
This statement alone does **not** imply
`|\nabla W| |\Omega|^2\in L^1_{s,y}`.
Spatial Hölder gives an (L^1_y) product, but time Hölder gives only (L^{4/3}_s) for three (L^4_s) factors. Thus the sentence claiming that `\lambda|\Omega|^2` is integrable solely from those two mixed-norm bounds is unsupported unless an additional time-integrability hypothesis is supplied.

Fortunately, that finiteness claim is unnecessary for the second-moment conclusion. The estimate has a short extended-integral proof.

## 2. Correct conditional statement

Assume (P>0), (A>0), (B>0), and that the weak-DSS profile satisfies the enstrophy identity with a well-defined integrable right-hand side:
[
 A+\frac14 B
 =\frac1P\int_0^P\!\int_{\mathbb R^3}
 \Omega\cdot S\Omega\,dy\,ds,
 quad
 A=\frac1P\int_0^P\|\nabla\Omega\|_2^2ds,
 quad
 B=\frac1P\int_0^P\|\Omega\|_2^2ds.
]
Let (lambda(s,y)=\lambda_{\max}(S(s,y))). Then
[
 \frac1P\int_0^P\!\int_{\mathbb R^3}
 (\lambda-\tfrac14)_+^2|\Omega|^2\,dy\,ds
 \geq \frac{A^2}{B},
]
where the left side is an extended nonnegative integral and may equal (+\infty).

## 3. Proof without an unsupported (L^1) claim

The Rayleigh quotient gives
[
 \Omega\cdot S\Omega\leq\lambda|\Omega|^2
 \quad\text{a.e.}
]
Since ((z)_+\geq z),
[
 (\lambda-\tfrac14)_+|\Omega|^2
 \geq \Omega\cdot S\Omega-\tfrac14|\Omega|^2
 \quad\text{a.e.}
]
Integrating the nonnegative left side and using the assumed identity yields
[
 M_1:=\frac1P\int_0^P\!\int
 (\lambda-\tfrac14)_+|\Omega|^2\,dy\,ds\geq A.
]
This conclusion is valid in the extended sense; no prior finiteness of (M_1) is needed.

Define the finite measure
[
 d\mu=P^{-1}|\Omega|^2\,dy\,ds,
 \qquad \mu((0,P)\times\mathbb R^3)=B,
]
and (f=(\lambda-\tfrac14)_+\geq0). If
(int f^2\,d\mu=+\infty), the desired inequality is immediate. Otherwise (f\in L^2(\mu)), and because (\mu) is finite, Cauchy--Schwarz applies:
[
 A\leq\int f\,d\mu
 \leq B^{1/2}\left(\int f^2\,d\mu\right)^{1/2}.
]
Squaring proves the claim.

## 4. Exact proof boundary

The result is a necessary conditional constraint only. It assumes the stated enstrophy identity, positivity and finiteness of (A,B), and the profile's weak-DSS hypotheses. It does not establish those hypotheses for a nonzero profile, certify a numerical profile, prove a weak-to-smooth upgrade, or produce smooth finite-energy initial data with blow-up.

The companion original checker verifies finite-dimensional rational Cauchy--Schwarz algebra; it does not verify the PDE identity or function-space assumptions. The corrected argument above removes the unnecessary mixed-norm integrability assertion but does not close those larger proof obligations.

## 5. Follow-up obligation

Audit the exact weak-profile predicate and the proof of the period-averaged enstrophy identity in the formalization. In particular, establish that the right-hand side is a legitimate integrable pairing under the declared spaces and that all cutoff/limit passages preserve the identity. Record any extra hypotheses explicitly rather than inferring them from (L^4_sL^3_y) alone.


## 6. Formal-predicate gap found in the current repository statement

The repository's `lean/Challenge.lean` defines `WeakPeriodicSimilarityProfileExists` using, among other conditions, uniform-in-`s` (L^6_y) control of (W), uniform-in-`s` (L^2_y) control of (G=\nabla W), and period-integrated (L^2_{s,y}) control of the weak second derivative (H). Its distributional equation is tested against compactly supported divergence-free space-time fields.

That predicate does not explicitly include the enstrophy quantities (A,B), nor the period-averaged enstrophy identity used in the second-moment argument. Therefore the new estimate cannot presently be invoked as a theorem about every object satisfying `WeakPeriodicSimilarityProfileExists` merely by citing that predicate. A separate derivation is required.

In particular, the formalization must justify the nonlinear pairing (\Omega\cdot S\Omega), the global-in-space integration, and the time-periodic/cutoff limits from the stated weak regularity. The formal weak equation alone is not a license to test against ( -\Delta W): that test is not compactly supported and its admissibility at the declared regularity must be proved by approximation and uniform error bounds.

This is the decisive formal bridge for applying the strain-excess estimate to the certificate-derived weak profile. Until that bridge is established, the estimate remains a conditional auxiliary lemma, not a necessary constraint on all certificate profiles.
