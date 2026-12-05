# Sharpness of the borderline critical-tail remainder

**Date:** 2026-12-05
**Status:** rigorous asymptotic counterexample to an inference in the preceding note; not a Navier–Stokes profile or blow-up construction.

## Finding

The borderline-tail note assumes
\[
W(r\theta)=r^{-1}A(\theta)+r^{-2}B(\theta)+o(r^{-2})
\]
and concludes
\[
E_R+D_R=2a\log R+O(1),\qquad
a=\int_{S^2}A\cdot B.
\]
The stated little-o remainder does **not** imply the bounded remainder. It implies only
\[
E_R+D_R=2a\log R+o(\log R)
\]
under the stated uniformity and dominated-convergence controls.

## Explicit counterexample to the stronger remainder claim

Take a further tail term
\[
W(r\theta)=r^{-1}A(\theta)+r^{-2}B(\theta)
 +\frac{r^{-2}}{\log r}C(\theta),\qquad r\ge r_0>1,
\]
with bounded angular fields and nonzero
\[
c=\int_{S^2}A(\theta)\cdot C(\theta)\,d\theta.
\]
The last term is indeed \(o(r^{-2})\). Expanding the squared magnitude, its cross term with the leading \(r^{-1}A\) contributes, after the radial volume factor,
\[
2c\int_{r_0}^{R}\frac{dr}{r\log r}
=2c\bigl(\log\log R-\log\log r_0\bigr).
\]
The cutoff transition on \([R,2R]\) contributes only \(O(1/\log R)\) to this term for a fixed smooth cutoff. Thus, generically,
\[
E_R+D_R
=2a\log R+2c\log\log R+O(1),
\]
up to the other lower-order cross terms. The residual after subtracting \(2a\log R\) is unbounded when \(c\ne0\), despite the required little-o expansion.

This is a counterexample to the **asymptotic implication**, not to existence of a Navier–Stokes profile. The angular fields here are not asserted to satisfy the profile PDE or divergence constraint.

## Correct theorem statement

Under the two-term expansion with a uniform little-o remainder sufficient for rescaled dominated convergence, the justified conclusion at \(\alpha=1\) is
\[
\boxed{E_R+D_R=2a(s)\log R+o(\log R).}
\]
To upgrade this to \(2a(s)\log R+O(1)\), one needs an additional integrable remainder condition, for example an angularly uniform bound
\[
\left|W-r^{-1}A-r^{-2}B\right|
\le C r^{-2-\varepsilon}
\]
for some \(\varepsilon>0\), or a directly stated integrability condition on the induced radial energy remainder. The exact weakest condition should be formulated in terms of the angularly integrated cross term, not assumed from pointwise little-o alone.

## Research consequence

The profile audit must establish a quantitative remainder rate or directly prove integrability of the renormalized energy density. A bare little-o expansion cannot close the finite renormalized-energy step. This matters before comparing the cutoff energy with pressure flux or enstrophy terms.

## Verification scope

The accompanying test evaluates the elementary logarithmic primitives at increasing radii and verifies that the residual grows without bound while the added profile coefficient is little-o of \(r^{-2}\). It is an analytic sharpness demonstration only; it does not solve or numerically integrate Navier–Stokes.
