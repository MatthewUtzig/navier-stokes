# Betchov–H1 strain-cap compatibility for a periodic DSS profile

**Date:** 2026-12-05
**Status:** conditional necessary condition combining the Betchov peak floor with the strain-only H1 dissipation closure and the sharp positive-part periodic envelope.

## 1. Quantities

Let \(W(s,y)\) be a smooth whole-space backward similarity profile, periodic
in \(s\) up to an orthogonal spatial isometry, with sufficient decay for the
integrations by parts in the existing H1 and Betchov estimates. Write
\[
\Omega=\nabla\times W,\qquad
S=\frac{\nabla W+\nabla W^T}{2},
\]
and define
\[
M_S=\sup_{s,y}\|S(s,y)\|_{\rm op},\quad
B_*=\sup_s\|\Omega(s)\|_2^2,\quad
D_*=\sup_s\|\nabla\Omega(s)\|_2^2,\quad
\bar D=\frac1T\int_0^T\|\nabla\Omega(s)\|_2^2\,ds.
\]
All norms are over \(\mathbb R^3\). Relative periodicity by an orthogonal
isometry preserves these norms.

The existing Betchov double-half-norm estimate gives
\[
X_*Y_*\geq c_B\nu,\qquad
c_B=\frac{81\sqrt3\,\pi^2}{4},
\]
where \(X_*=\sup_s\|\nabla W(s)\|_2\) and
\(Y_*=\sup_s\|\nabla\Omega(s)\|_2\).
For divergence-free decaying fields,
\(\|\nabla W(s)\|_2=\|\Omega(s)\|_2\). Thus
\[
X_*^2=B_*,\qquad Y_*^2=D_*,
\]
and consequently
\[
\boxed{B_*D_*\geq c_B^2\nu^2.}
\tag{1}
\]

## 2. H1 upper bound for the same peak

The strain-only H1 estimate gives
\[
D'(s)\leq \alpha D(s)+\beta,\qquad D(s)\geq0,
\]
with
\[
\alpha=\max\{2M_S-\tfrac32,0\},\qquad
\beta=\frac{M_S^2B_*}{\nu}.
\]
The sharp positive-part periodic lemma from
NONNEGATIVE_PERIODIC_SUP_BOUND.md gives
\[
D_*\leq
\mathcal P(\alpha,\beta,T,\bar D),
\]
where \(\mathcal P\) is the exact inverse of the positive-part envelope
\(\Phi_{\alpha,\beta,T}\), including its Lambert-\(W_{-1}\) branch.

Combining with (1) yields the central necessary condition
\[
\boxed{
B_*\,
\mathcal P\!\left(
\max\{2M_S-\tfrac32,0\},
\frac{M_S^2B_*}{\nu},
T,\bar D
\right)
\geq c_B^2\nu^2.}
\tag{2}
\]
This is a profile-certificate compatibility test. If certified upper bounds
on \(M_S,B_*,\bar D\) make (2) fail, no profile satisfying all the
hypotheses can exist.

For fixed \(B_*,\nu,T,\bar D\), the left side of (2) is nondecreasing in
\(M_S\): increasing \(M_S\) increases both \(\alpha\) and \(\beta\), which
decreases the backward positive-part envelope and increases its inverse.
Thus (2) defines an implicit minimum admissible strain cap
\(M_S^{\min}(B_*,\nu,T,\bar D)\). A certified strain cap below this
threshold excludes the profile.

## 3. Explicit low-strain consequences

When \(M_S\leq3/4\), one has \(\alpha=0\). Then
\(\beta=M_S^2B_*/\nu\), and the sharp peak estimate is
\[
D_*\leq
\begin{cases}
\sqrt{2\beta T\bar D},&
\bar D\leq\beta T/2,\\
\bar D+\beta T/2,&
\bar D\geq\beta T/2.
\end{cases}
\]

### Low-mean branch

If \(\bar D\leq M_S^2B_*T/(2\nu)\), condition (2) becomes
\[
M_SB_*^{3/2}\sqrt{\frac{2T\bar D}{\nu}}
\geq c_B^2\nu^2.
\]
Hence
\[
\boxed{
M_S\geq
\frac{c_B^2\nu^{5/2}}
{B_*^{3/2}\sqrt{2T\bar D}}.}
\tag{3}
\]
Since \(M_S\leq3/4\), this implies
\[
\boxed{
B_*^3T\bar D\geq\frac89c_B^4\nu^5.}
\tag{4}
\]
The branch condition itself and \(M_S\leq3/4\) give
\[
\bar D\leq\frac9{32}\frac{B_*T}{\nu}.
\tag{5}
\]
Combining (4) and (5) yields the additional enstrophy-peak floor
\[
\boxed{
B_*\geq\frac43c_B\frac{\nu^{3/2}}{\sqrt T}
=27\sqrt3\,\pi^2\frac{\nu^{3/2}}{\sqrt T}.}
\tag{6}
\]

### High-mean branch

If \(\bar D\geq M_S^2B_*T/(2\nu)\), condition (2) gives
\[
B_*\bar D+\frac{M_S^2B_*^2T}{2\nu}
\geq c_B^2\nu^2.
\]
Since the branch condition implies
\(M_S^2B_*T/(2\nu)\leq\bar D\), necessarily
\[
\boxed{B_*\bar D\geq\frac12c_B^2\nu^2.}
\tag{7}
\]
If \(B_*\bar D<c_B^2\nu^2\), the same inequality also gives
\[
M_S^2\geq
\frac{2\nu(c_B^2\nu^2-B_*\bar D)}{B_*^2T}.
\tag{8}
\]

Equations (3)–(8) are necessary conditions only. They do not assert that
the low-strain regime is impossible for every parameter choice.

## 4. General certificate use

For a proposed profile certificate, compute outward-rounded enclosures
for \(B_*,\bar D,M_S\) and the exact viscosity/period normalization.
Evaluate the left side of (2) using the positive-part envelope. Use
monotone interval bisection to obtain a lower bound on \(M_S^{\min}\).
A certificate is rejected by this test only when the upper enclosure for
the left side is strictly below \(c_B^2\nu^2\).

The Betchov constant, all normalizations, and the identities linking
\(X_*,Y_*\) to \(B_*,D_*\) must be checked against the same profile
convention. In particular, do not mix a physical-time period with a
logarithmic-time period, or a different viscosity normalization.

## 5. Scope

This is a new synthesis of two conditional estimates. It supplies a
necessary relation among the global strain cap, peak enstrophy, mean
enstrophy dissipation, viscosity, and similarity period. It is useful
as a cheap certificate rejection test before expensive spectral or
interval verification.

It does not construct a DSS profile, does not show that (2) fails for the
Alpöge–Buckmaster candidate, and does not prove or disprove blow-up.


## 6. Synthetic screening example

For the scalar parameter tuple
\[
B_*=1000,\quad \nu=1,\quad T=1,\quad\bar D=0.1,
\]
the compatibility root in (2) is approximately \(M_S^{\min}\simeq8.4\).
Thus a hypothetical certificate asserting \(M_S\leq3/4\) with these
same values would be rejected by the combined necessary condition.
These numbers are illustrative only; they are not measurements from the
Alpöge–Buckmaster profile or any other Navier–Stokes solution.
