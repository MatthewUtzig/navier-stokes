# Subleading critical-tail asymptotics after similarity-drift cancellation

**Date:** 2026-12-05
**Status:** conditional asymptotic calculation; exact radial algebra plus a far-field expansion hypothesis. Not a profile-existence or blow-up theorem.

## 1. Setup

For the backward similarity profile, let
\[
K(\rho)=\chi(\rho)^2+\rho(\chi^2)'(\rho)
       =\frac{d}{d\rho}\bigl(\rho\chi(\rho)^2\bigr),
\]
where \(\chi=1\) on \([0,1]\), is supported in \([0,2]\), and is radial in the spatial cutoff \(\chi_R(y)=\chi(|y|/R)\).

The pair of similarity terms in the exact localized energy identity is
\[
-\frac14(E_R+D_R)
=-\frac14\int_{\mathbb R^3}|W(s,y)|^2 K(|y|/R)\,dy.
\]
The leading \(r^{-1}A(s,\theta)\) tail cancels at order \(R\), as shown in SIMILARITY_DRIFT_FLUX_CANCELLATION.md.

This note computes what the next homogeneous tail term does.

## 2. Two-term far-field expansion

Assume uniformly over one profile period and in angle that
\[
W(s,r\theta)
=r^{-1}A(s,\theta)+r^{-1-\alpha}B(s,\theta)
+o(r^{-1-\alpha}),\qquad \alpha>0,
\]
with a uniform bound strong enough to justify the rescaled dominated-convergence arguments below. Define
\[
a(s)=\int_{\mathbb S^2}A(s,\theta)\cdot B(s,\theta)\,d\theta.
\]
Then
\[
|W|^2-r^{-2}|A|^2
=2r^{-2-\alpha}A\cdot B+o(r^{-2-\alpha}),
\]
provided the remainder is uniform and the angular coefficients are bounded. The \(B\)-square term is lower order, \(O(r^{-2-2\alpha})\).

The leading homogeneous \(r^{-2}|A|^2\) contribution to \(E_R+D_R\) cancels. The cross term contributes
\[
2a(s)\int_{r_0}^{\infty}r^{-\alpha}K(r/R)\,dr
\]
up to lower-order/core terms, where \(r_0\) is any fixed radius beyond which the expansion is valid.

## 3. Three asymptotic regimes

### 3.1 Slow correction: \(0<\alpha<1\)

Set \(r=R\rho\). The leading term is
\[
2a(s)R^{1-\alpha}
\int_0^2\rho^{-\alpha}K(\rho)\,d\rho
+o(R^{1-\alpha}).
\]
Since \(K=(\rho\chi^2)'\), integration by parts gives
\[
\int_0^2\rho^{-\alpha}K(\rho)\,d\rho
=\alpha\int_0^2\rho^{-\alpha}\chi(\rho)^2\,d\rho.
\]
The boundary terms vanish because \(0<\alpha<1\), \(\rho^{1-\alpha}\to0\) at the origin, and \(\chi\) vanishes at the outer endpoint. Hence
\[
\boxed{
E_R+D_R
=2\alpha a(s)R^{1-\alpha}
\int_0^2\rho^{-\alpha}\chi(\rho)^2\,d\rho
+o(R^{1-\alpha}).
}
\]
Thus a nonzero angular cross moment \(a(s)\) produces a sublinear power divergence. Its coefficient is not sign-definite because \(a(s)\) may have either sign.

### 3.2 Borderline correction: \(\alpha=1\)

Now the cross term is \(2a(s)r^{-3}\) in \(|W|^2\), so after the radial volume factor it is \(2a(s)r^{-1}\,dr\). On the uncut core-to-\(R\) interval, \(K(r/R)=1\). Therefore
\[
\boxed{
E_R+D_R=2a(s)\log R+o(\log R).
}
\]
where changing the fixed reference length inside the logarithm changes only the \(O(1)\) term. The coefficient \(2a(s)\) is independent of the detailed transition shape of \(\chi\).

If \(a(s)=0\), this logarithmic obstruction disappears and the next asymptotic term must be examined.

### 3.3 Integrable correction: \(\alpha>1\)

The cross-term radial integral \(\int_{r_0}^{\infty}r^{-\alpha}\,dr\) converges. Under a uniform integrable majorant for the full remainder,
\[
E_R+D_R
\longrightarrow
\int_{\mathbb R^3}
\left(|W|^2-r^{-2}|A(s,\theta)|^2\right)\,dy.
\]
This is the regime in which a finite renormalized energy is available directly.

## 4. What the expansion does and does not establish

- The \(r^{-1}\) leading tail alone has exact order-\(R\) cancellation.
- A correction \(r^{-1-\alpha}B\) with \(0<\alpha<1\) generally leaves an \(R^{1-\alpha}\) term.
- The borderline \(r^{-2}B\) correction generally leaves a logarithm.
- A correction decaying strictly faster than \(r^{-2}\) is integrable at the cross-term level.
- Vanishing of \(a(s)\) removes the displayed cross-term obstruction, but does not prove the next term is integrable.
- If the period average of \(a(s)\) vanishes, the averaged logarithmic term cancels, but pointwise-in-\(s\) cancellation and control of the remaining oscillatory terms still need proof.
- The expansion is an additional hypothesis. A pointwise upper bound \(W=O(r^{-1})\) does not imply the existence of \(A\) or \(B\).

No contradiction, nonexistence result, or blow-up theorem follows without deriving these asymptotics from the profile equation and controlling pressure, convection, and diffusion terms at the same order.

## 5. Research consequences

The next profile audit should extract, or rule out, a two-term expansion from the exact hypotheses in the Alpöge–Buckmaster construction. In particular:

1. Determine whether the stated far-field estimates imply any \(\alpha>0\) expansion.
2. Compute the angular cross moment \(a(s)\) from the profile symmetries and equations, if \(A,B\) exist.
3. Check whether \(a(s)\) vanishes pointwise, only after period averaging, or not at all.
4. If \(a(s)=0\), retain the \(B\)-square term and the next profile coefficient.
5. Compare the resulting remainder with the pressure flux and finite enstrophy term before taking \(R\to\infty\).

The accompanying exact-rational script checks the cutoff identity \(K=(\rho\chi^2)'\) for the quintic transition polynomial. It does not numerically approximate the PDE or certify the assumed far-field expansion.
