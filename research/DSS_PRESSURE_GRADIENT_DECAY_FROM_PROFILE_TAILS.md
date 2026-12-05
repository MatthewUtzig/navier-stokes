# Pressure-gradient decay from DSS profile tails

**Date:** 2026-12-05  
**Status:** conditional elliptic lemma; the decaying Leray-pressure normalization must be matched to the profile theorem.  
**Purpose:** justify the pressure input needed for annular phase equicontinuity.

## 1. Statement

Let \(W:\mathbb R^3\to\mathbb R^3\) be smooth, divergence-free, and satisfy
\[
|W(y)|\le C_0(1+|y|)^{-1},\qquad
|\nabla W(y)|\le C_1(1+|y|)^{-2},
\]
\[
|\nabla^2W(y)|\le C_2(1+|y|)^{-3}.
\tag{1.1}
\]
Let the pressure be the decaying Leray pressure determined by
\[
-\Delta q=\partial_i\partial_j(W_iW_j)
\tag{1.2}
\]
with no additional non-decaying harmonic-gradient component.

Then
\[
\boxed{
|\nabla q(y)|\le C_q(1+|y|)^{-3}.
}
\tag{1.3}
\]
The constant depends on the bounds in (1.1) and the chosen pressure normalization.

The same estimate holds uniformly in a DSS phase \(s\in[0,P]\) if the constants in (1.1) are uniform in that phase.

## 2. Kernel representation and cancellation

Put \(F_{ij}=W_iW_j\). The assumptions imply
\[
|F(y)|\le C(1+|y|)^{-2},\quad
|\nabla F(y)|\le C(1+|y|)^{-3},\quad
|\nabla^2F(y)|\le C(1+|y|)^{-4}.
\tag{2.1}
\]
Let \(G(y)=(4\pi|y|)^{-1}\) be the Newtonian kernel. For the decaying solution of (1.2),
\[
\partial_kq=\partial_k\partial_i\partial_jG*F_{ij},
\]
understood as a principal-value singular integral together with the standard local distribution terms.

The kernel
\[
K_{kij}(z)=\partial_k\partial_i\partial_jG(z)
\]
is homogeneous of degree \(-4\), satisfies
\[
|K_{kij}(z)|\le C|z|^{-4},
\]
and its angular part is a spherical harmonic of degree three. Consequently its spherical moments against constants and linear functions vanish:
\[
\int_{\mathbb S^2}K_{kij}(\omega)\,d\omega=0,
\qquad
\int_{\mathbb S^2}K_{kij}(\omega)\omega_\ell\,d\omega=0.
\tag{2.2}
\]
These cancellations permit subtraction of the first-order Taylor polynomial in the near field.

## 3. Three-region estimate

Fix \(x\) with \(R=|x|\ge2\), and write \(z=x-y\). Split the principal-value integral into
\[
|z|<R/2,\qquad R/2\le|z|\le2R,\qquad |z|>2R.
\]

### Near field

For \(|z|<R/2\), the segment from \(x\) to \(x-z\) stays at distance at least \(R/2\) from the origin. Taylor expansion and (2.1) give
\[
F(x-z)=F(x)-\nabla F(x)z+\mathcal R(x,z),
\qquad
|\mathcal R(x,z)|\le CR^{-4}|z|^2.
\]
The constant and linear terms vanish under the angular cancellations (2.2). Thus
\[
\begin{aligned}
|I_{\rm near}|
&\le CR^{-4}\int_{|z|<R/2}|z|^{-4}|z|^2\,dz\\
&\le CR^{-4}\int_0^{R/2}d\rho
\le CR^{-3}.
\end{aligned}
\tag{3.1}
\]

### Middle field

When \(R/2\le|z|\le2R\), the kernel is bounded by \(CR^{-4}\). Also \(|y|=|x-z|\le3R\), so
\[
\int_{|y|\le3R}|F(y)|\,dy
\le C\int_0^{3R}\frac{r^2}{(1+r)^2}\,dr
\le CR.
\]
Therefore
\[
|I_{\rm middle}|\le CR^{-4}\cdot CR=CR^{-3}.
\tag{3.2}
\]

### Far field

For \(|z|>2R\), one has \(|y|=|x-z|\ge|z|/2\), and hence
\[
|F(y)|\le C|z|^{-2}.
\]
It follows that
\[
|I_{\rm far}|
\le C\int_{2R}^{\infty}\rho^{-4}\,d\rho
\le CR^{-3}.
\tag{3.3}
\]

The local distribution terms are controlled by \(|\nabla F(x)|\le CR^{-3}\). Combining (3.1)–(3.3) proves (1.3) for \(R\ge2\). Smoothness controls the bounded region \(R<2\).

## 4. Consequence for the DSS phase averages

For the backward DSS profile equation
\[
\partial_sW+\frac12W+\frac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0,
\]
the decay assumptions and (1.3) imply
\[
|\partial_sW(s,y)|\le C(1+|y|)^{-1}
\]
uniformly over a period, provided the profile estimates in (1.1) are uniform in phase.

Consequently, for
\[
g_n(s)=\frac1n\int_{R_*<|y|<R_*e^n}|W(s,y)|^3\,dy,
\]
one obtains
\[
|g_n'(s)|
\le\frac{C}{n}\int_{R_*}^{R_*e^n}
\frac{r^2}{(1+r)^3}\,dr
\le C_*,
\]
with \(C_*\) independent of \(n\). This supplies the pressure estimate used in
`DSS_PROFILE_TO_LOCALIZED_L3_POSITIVE_MEASURE_RATE_BY_EQUICONTINUITY.md`.

## 5. Verification boundary

The kernel estimate is conditional on the pressure being the decaying Leray solution of (1.2). Before applying it to Alpöge–Buckmaster, verify from the exact profile theorem:

1. The pressure is normalized by the decaying Newtonian/Leray representation.
2. No harmonic-gradient component is permitted by the stated pressure class.
3. The bounds (1.1) hold uniformly over a full DSS period.
4. The pressure Poisson equation is valid distributionally with the required regularity.

If the paper's pressure normalization differs, the harmonic component must be estimated separately. This note does not verify the numerical profile or the blowup construction itself.
