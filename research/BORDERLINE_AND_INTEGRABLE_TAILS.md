# Borderline and integrable two-term cutoff tails

**Date:** 2026-12-05

**Depends on:** `CUTOFF_PROFILE_ENERGY_IDENTITY.md`,
`TWO_TERM_RENORMALIZED_CUTOFF_ASYMPTOTICS.md`.

**Status:** conditional asymptotic classification; no profile existence or
blow-up conclusion.

Let
\[
h(\rho)=\chi(\rho)^2+\rho(\chi^2)'(\rho)
        =\frac{d}{d\rho}\bigl(\rho\chi(\rho)^2\bigr),
\]
where \(\chi=1\) on \([0,1]\), is supported in \([0,2]\), and is smooth.
Suppose for \(r\ge r_0>0\),
\[
W(r,\theta)=r^{-1}A(\theta)+r^{-1-\delta}B(\theta)
             +o(r^{-1-\delta}),
\]
uniformly in angle, with enough quantitative remainder control to justify
the stated asymptotics. The cross term in \(r^2|W|^2\) is
\(2r^{-\delta}A\cdot B\). Write
\[
a=\int_{S^2}A(\theta)\cdot B(\theta)\,d\theta.
\]

The radial coefficient is
\[
I_\delta(R;r_0)
=\int_{r_0}^{2R}r^{-\delta}h(r/R)\,dr
=R^{1-\delta}\int_{r_0/R}^{2}
  \rho^{-\delta}h(\rho)\,d\rho.
\]

## Case 1: \(0<\delta<1\)

As derived in the companion note, integration by parts gives
\[
\int_0^2\rho^{-\delta}h(\rho)\,d\rho
=\delta\int_0^2\rho^{-\delta}\chi(\rho)^2\,d\rho.
\]
The lower-end boundary term at \(r_0/R\) contributes only \(O(1)\).
Consequently,
\[
I_\delta(R;r_0)
=\delta R^{1-\delta}
  \int_0^2\rho^{-\delta}\chi(\rho)^2\,d\rho
  +o(R^{1-\delta}).
\]
The first renormalized correction grows sublinearly. Its sign is set by the
angular correlation \(a\), since the cutoff coefficient is positive.

## Case 2: the borderline \(\delta=1\)

The radial coefficient has the exact identity, for \(R>r_0\),
\[
I_1(R;r_0)
=-1+\int_{r_0/R}^{2}\frac{\chi(\rho)^2}{\rho}\,d\rho
=\log(R/r_0)+C_\chi,
\]
where
\[
C_\chi=-1+\int_1^2\frac{\chi(\rho)^2}{\rho}\,d\rho.
\]
Thus the displayed two-term cross contribution is
\[
2a\log R+O(1).
\]

However, a bare uniform little-o remainder in
\(W=r^{-1}A+r^{-2}B+o(r^{-2})\) need not contribute only \(O(1)\).
Under that assumption alone, the justified conclusion is generally
\[
\boxed{E_R+D_R=2a\log R+o(\log R),}
\]
provided the remainder is controlled sufficiently to pass the rescaled
asymptotic limit. A smaller remainder can still generate a divergent
subleading term, such as \(\log\log R\).

To obtain \(2a\log R+O(1)\), impose an additional integrable remainder
condition. A sufficient example is
\[
W=r^{-1}A+r^{-2}B+V,
\qquad |V(r,\theta)|\le C r^{-2-\varepsilon}
\]
for some \(\varepsilon>0\), uniformly in angle, together with the
corresponding derivative and period-uniform bounds needed by the full
localized identity.

If \(a=0\), the displayed logarithm cancels, but the next asymptotic term
must still be controlled; its integrability does not follow from
\(a=0\) alone.

## Case 3: \(\delta>1\)

The radial integral is dominated by finite radii rather than the far-field
scale. Since \(h(r/R)=1\) for \(r\le R\), while the transition annulus
contributes \(O(R^{1-\delta})\),
\[
I_\delta(R;r_0)\longrightarrow
\int_{r_0}^{\infty}r^{-\delta}\,dr
=\frac{r_0^{1-\delta}}{\delta-1}.
\]
Hence the cross term is \(O(1)\), and its limiting value is not determined
by the far-field coefficient alone: the interior profile and the matching
radius matter.

## Consequence

The asymptotic regimes are distinct:

- \(0<\delta<1\): a growing \(R^{1-\delta}\) correction with an explicit
  cutoff coefficient;
- \(\delta=1\): a logarithmic correction, with weaker remainders capable
  of producing further unbounded sublogarithmic terms;
- \(\delta>1\): a finite-radius-dominated \(O(1)\) correction.

One cannot extrapolate the \(0<\delta<1\) formula through \(\delta=1\),
nor infer a finite remainder from little-o notation alone. A candidate
profile must supply the actual decay exponent, angular cross-correlation,
and quantitative remainder estimates before this diagnostic can be used.

## Verification note

The accompanying exact-algebra script checks the integration-by-parts
identity for the borderline coefficient and the finite-radius asymptotic in
the integrable regime. It checks only one-dimensional cutoff algebra, not a
Navier--Stokes profile.
