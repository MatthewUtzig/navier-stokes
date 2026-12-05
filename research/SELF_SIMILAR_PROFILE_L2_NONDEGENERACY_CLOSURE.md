# Self-similar profile \(L^2\) nondegeneracy: closure update

**Date:** 2026-12-05  
**Status:** the local \(L^2\)-tracking-to-breakdown implication is now proved; the construction-specific tracking estimate remains to be audited.

## 1. Profile nondegeneracy

For a smooth, nonzero, spatially decaying DSS profile, \(\nabla W\) cannot vanish identically. If
\[
W(s+S,y)=QW(s,Q^{-1}y)
\]
with \(Q\) orthogonal, the Frobenius norm of the gradient is preserved. On a rotation-invariant ball \(K=B_R(0)\), a phase \(s_0\) with nonzero gradient therefore gives
\[
\|\nabla W(s_0+nS)\|_{L^2(K)}
=\|\nabla W(s_0)\|_{L^2(K)}
=:c_W>0.
\]

## 2. The previous \(L^\infty\) requirement was too strong

The pointwise tracking lemma used \(L^\infty\) control to obtain pointwise gradient blow-up. That is sufficient, but it is not necessary to rule out a smooth extension. The local \(L^p\)-tracking criterion in LP_TRACKING_TO_SMOOTH_BREAKDOWN.md shows that it is enough to have
\[
\limsup_{n\to\infty}\|\nabla E(s_0+nS)\|_{L^2(K)}<c_W.
\]
The reverse triangle inequality then supplies a positive local \(L^2\) lower bound for the rescaled exact solution. Under the physical similarity scaling,
\[
\|\nabla_xu(t_n)\|_{L^2(B_{R\sqrt{\tau_n}})}
\ge c\,\tau_n^{-1/4}\to\infty.
\]
This contradicts smooth continuation and gives the claimed \(L^2\)-gradient blow-up rate. No \(C^1\) tracking, pointwise lower bound, or global \(L^2\) norm for the rescaled exact solution is needed.

## 3. Remaining construction-specific obligation

The profile nondegeneracy is automatic for a nonzero smooth decaying DSS profile. The remaining task is to check the Alpöge–Buckmaster perturbation theorem and its exact function-space norms: does it guarantee a local gradient \(L^2\) tracking error strictly smaller than \(c_W\) along the DSS phase sequence? Convergence of that error to zero is sufficient, but a uniform strict smallness bound also works.

Do not claim the unforced blow-up construction is independently verified until this estimate, the profile certificate, and the other localization/tracking hypotheses have been checked against the actual paper and data.
