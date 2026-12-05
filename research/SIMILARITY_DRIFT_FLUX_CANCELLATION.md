# Similarity-drift cancellation in the critical cutoff energy identity

**Date:** 2026-12-05
**Status:** Exact leading-order cancellation under a uniform critical far-field asymptotic; not an existence theorem.
**Purpose:** Correct the interpretation of the localized energy identity in \`CUTOFF_PROFILE_ENERGY_IDENTITY.md\`.

## 1. Setup

Use the backward similarity profile equation

\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W=-\nabla q+\Delta W,
\qquad \nabla\cdot W=0.
\]

For a radial cutoff \(\chi_R(y)=\chi(|y|/R)\), with \(\chi=1\) on \([0,1]\) and \(\chi=0\) on \([2,\infty)\), define

\[
E_R(s)=\int_{\mathbb R^3}\chi_R^2|W|^2\,dy,
\qquad
D_R(s)=\int_{\mathbb R^3}|W|^2\,y\cdot\nabla(\chi_R^2)\,dy.
\]

The exact localized identity contains the pair

\[
-\frac14E_R(s)-\frac14D_R(s).
\]

The first term comes from combining the explicit \(+W/2\) term with the divergence contribution of \((y\cdot\nabla)W/2\). It must be retained when assessing the dilation flux.

## 2. Critical-tail asymptotics

Assume, uniformly in \(s\) over the period under consideration and in \(\theta\in\mathbb S^2\), that

\[
W(s,r\theta)=r^{-1}A(s,\theta)+o(r^{-1})
\quad (r\to\infty),
\]

with a uniform \(O(r^{-1})\) bound sufficient for dominated convergence after rescaling. Let

\[
I_\chi=\int_0^\infty\chi(\rho)^2\,d\rho,
\qquad
M(s)=\int_{\mathbb S^2}|A(s,\theta)|^2\,d\theta.
\]

The inner bounded-radius region contributes only \(O(1)\) to \(E_R\). On setting \(r=R\rho\), the leading tail gives

\[
E_R(s)=R I_\chi M(s)+o(R).
\]

For the dilation flux, the cutoff derivative is supported on \(1\leq\rho\leq2\), and

\[
D_R(s)=R M(s)\int_0^\infty
\rho(\chi^2)'(\rho)\,d\rho+o(R).
\]

Integration by parts gives

\[
\int_0^\infty\rho(\chi^2)'\,d\rho
=[\rho\chi^2]_0^\infty-\int_0^\infty\chi^2\,d\rho
=-I_\chi.
\]

Therefore

\[
D_R(s)=-R I_\chi M(s)+o(R)
\]

and, crucially,

\[
\boxed{E_R(s)+D_R(s)=o(R).}
\]

This cancellation is pointwise in \(s\) at leading order; it does not require \(M(s)\) to be constant.

## 3. Consequence in the localized energy identity

The order-\(R\) part of the two similarity terms is

\[
-\frac14 E_R-\frac14D_R
=-\frac14(E_R+D_R)=o(R).
\]

Thus the strictly negative leading coefficient of \(D_R\), considered by itself, cannot yield a contradiction. The similarity-drift volume term has the equal and opposite leading coefficient.

If \(W\) is periodic in \(s\), or periodic up to a spatial isometry preserving the radial cutoff integrals, then

\[
\frac1S\int_0^S E_R'(s)\,ds=0.
\]

After period averaging, the derivative term also contributes no net energy change. Under the additional bounds \(|W|=O(r^{-1})\), \(|q|=O(r^{-2})\), and \(|\nabla W|=O(r^{-2})\), the convection, pressure, and diffusion-cross annular terms are \(O(R^{-1})\), while the gradient-energy tail is integrable. The remaining identity is consequently governed by finite and subleading terms, not an uncancelled order-\(R\) dilation term.

No contradiction or profile existence follows from this calculation. A valid next step must determine the subleading far-field expansion and its contribution to \(E_R+D_R\), together with all pressure and diffusion terms.

## 4. Exact quintic-cutoff check

For

\[
\chi(\rho)=
\begin{cases}
1,&0\leq\rho\leq1,\\
1-10z^3+15z^4-6z^5,&z=\rho-1\in[0,1],\\
0,&\rho\geq2,
\end{cases}
\]

exact polynomial integration gives

\[
I_\chi=\frac{643}{462},
\qquad
\int_0^\infty\rho(\chi^2)'\,d\rho=-\frac{643}{462}.
\]

The coefficient of \(R M(s)\) in \(-E_R/4-D_R/4\) is exactly zero. The accompanying script \`check_similarity_drift_flux_cancellation.py\` verifies both integrals using rational arithmetic.

## 5. Correction to the preceding audit

The final paragraph of Section 7 in \`CUTOFF_PROFILE_ENERGY_IDENTITY.md\` previously inferred that the nonzero order-\(R\) dilation coefficient could not be canceled under the stated pointwise bounds. That inference omitted the order-\(R\) term \(-E_R/4\) already present in the exact localized identity and is incorrect.

The corrected conclusion is:

- The dilation flux alone is negative and order \(R\) for a nonzero critical angular tail.
- The volume term \(-E_R/4\) has the opposite leading coefficient.
- Their order-\(R\) contributions cancel.
- The cutoff argument therefore does not establish a no-go theorem for the critical profile class.
- The next meaningful audit is the subleading asymptotic and the finite remainder of the full identity.

This is a correction to a proof diagnostic, not evidence that the claimed blow-up construction is correct or that the Millennium problem has been solved.

## 6. Next research obligations

1. Transcribe the exact far-field expansion and uniformity hypotheses from the pinned paper.
2. Determine whether the actual profile has a power, logarithmic, or oscillatory subleading term.
3. Compute the induced asymptotic of \(E_R+D_R\), retaining angular cross terms.
4. Reconcile that remainder with the pressure flux and the finite gradient-dissipation contribution.
5. Add the finite-radius identity and the asymptotic cancellation to an independently checked symbolic/formal derivation.
