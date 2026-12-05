# Weak-DSS finite-period integrability: correction to the audit

**Date:** 2026-12-05
**Status:** Independent correction to open PR #654; supplements merged PR #631.
**Scope:** Corrects one mixed-norm claim and identifies the actual remaining formal bridge. This does not construct a profile or prove blow-up.

## 1. The finite-period embedding

Let \(0<P<\infty\), \(a,b\in L^4(0,P)\), and \(a,b\geq0\). Generalized Hölder, applied to \(a,b,b,1\), gives
\[
\int_0^P a(s)b(s)^2\,ds
\leq P^{1/4}\|a\|_{L^4(0,P)}\|b\|_{L^4(0,P)}^2<\infty.
\]
Equivalently, \(ab^2\in L^{4/3}(0,P)\), and the finite-measure embedding
\(L^{4/3}(0,P)\hookrightarrow L^1(0,P)\) supplies the final step.

Thus the statement in PR #654 that time Hölder gives only \(L^{4/3}\), and therefore does not imply \(L^1\) over one DSS period, is false. The factor \(P^{1/4}\) cannot be omitted from the norm estimate, but it is finite.

## 2. Application to strain and vorticity

Write \(G=\nabla W\), \(S=(G+G^T)/2\), and \(\Omega=\nabla\times W\). Pointwise,
\[
|\lambda_{\max}(S)|\leq \|S\|_{\rm op}
\leq |S|_F\leq |G|_F,
\qquad
|\Omega|^2\leq 2|G|_F^2.
\]
Consequently
\[
|\lambda_{\max}(S)|\,|\Omega|^2\leq 2|G|_F^3.
\]
If \(G,\Omega\in L^4_sL^3_y((0,P)\times\mathbb R^3)\), spatial Hölder followed by the finite-period estimate proves
\[
\int_0^P\!\int_{\mathbb R^3}
|\lambda_{\max}(S)|\,|\Omega|^2\,dy\,ds
\leq P^{1/4}
\|G\|_{L^4_sL^3_y}\|\Omega\|_{L^4_sL^3_y}^2<\infty.
\]
In particular, the first strain-excess moment is finite. This validates the integrability assertion in the proof of the conditional estimate in PR #631.

## 3. The mixed norm follows from the stated weak-profile regularity

The current predicate WeakPeriodicSimilarityProfileExists in lean/Challenge.lean (lines 82–99 on the audited main revision) provides:

- a uniform-in-\(s\) \(L^2_y\) bound for \(G=\nabla W\) (line 95);
- a weak spatial gradient \(H=\nabla G\) for almost every \(s\) (lines 91–92);
- finite period-integrated \(L^2_{s,y}\) norm of \(H\) (line 96).

For almost every \(s\), componentwise Sobolev and interpolation in \(\mathbb R^3\) give
\[
\|G(s)\|_3^4
\leq \|G(s)\|_2^2\|G(s)\|_6^2
\leq C_{\rm Sob}^2\|G(s)\|_2^2\|H(s)\|_2^2.
\]
Integrating in \(s\),
\[
\int_0^P\|G(s)\|_3^4\,ds
\leq C_{\rm Sob}^2
\left(\sup_s\|G(s)\|_2^2\right)
\int_0^P\|H(s)\|_2^2\,ds<\infty.
\]
Since curl is a fixed linear contraction of \(G\), the same conclusion holds for \(\Omega\). Therefore the \(L^4_sL^3_y\) ledger used by PR #631 is derivable from the predicate's \(G,H\) clauses; it need not be postulated separately. The Sobolev/interpolation argument still needs to be recorded or formalized in the theorem development.

## 4. What remains genuinely unproved

The preceding interpolation does **not** establish the period-averaged enstrophy identity
\[
A+\tfrac14B
=\frac1P\int_0^P\!\int_{\mathbb R^3}\Omega\cdot S\Omega,
\quad
A=\frac1P\int_0^P\|\nabla\Omega\|_2^2\,ds,\quad
B=\frac1P\int_0^P\|\Omega\|_2^2\,ds.
\]
That identity is not an explicit conjunct of WeakPeriodicSimilarityProfileExists. It must be derived from the weak similarity equation.

The formal bridge must justify an admissible solenoidal approximation to the enstrophy test, time regularization and periodic passage, spatial cutoff errors, the nonlinear pairing, and all limits. The predicate only grants compactly supported divergence-free space-time test fields; one cannot simply substitute a global test such as \(-\Delta W\) without proving approximation and error control.

Accordingly, PR #654 is right that the enstrophy identity/formal bridge remains a separate obligation. Its proposed reason for withdrawing the mixed-norm integrability statement is not correct.

## 5. Conditional second-moment conclusion

Once the enstrophy identity and \(A,B>0\) are established, the existing argument is valid. Rayleigh's inequality and \((x)_+\geq x\) give
\[
M_1:=\frac1P\int_0^P\!\int
(\lambda_{\max}(S)-\tfrac14)_+|\Omega|^2\geq A.
\]
With \(d\mu=P^{-1}|\Omega|^2\,ds\,dy\), the measure has mass \(B\). Cauchy–Schwarz yields
\[
M_1^2\leq B\,M_2,\qquad
M_2:=\frac1P\int_0^P\!\int
(\lambda_{\max}(S)-\tfrac14)_+^2|\Omega|^2.
\]
Hence \(M_2\geq A^2/B\). The finite-period estimate above shows \(M_1<\infty\); if \(M_2=+\infty\), the lower bound is immediate.

## 6. Proof boundary

This correction repairs the integrability audit and derives the required mixed norm from the declared \(G,H\) bounds. It does not prove the enstrophy identity, construct a nonzero weak-DSS profile, verify a numerical certificate, establish a weak-to-smooth upgrade, or produce smooth finite-energy initial data with finite-time breakdown.
