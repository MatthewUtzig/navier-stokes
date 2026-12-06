# Explicit Schur-complement threshold for subleading DSS profile coefficients

**Date:** 2026-12-06
**Status:** conditional operator lemma; not a profile-existence or blow-up theorem.
**Parent:** `DSS_C19_SUBLEADING_DRIFT_RESOLVENT_BOUNDS_20261206.md`.

## 1. Setup

Fix a subleading homogeneous level (r\geq1). Let (D_r=-rI+D), where the C19/co-moving Fourier multiplier of (D) is
\[
 i\frac{2\pi}{S}m,\qquad m=2q+j\in\mathbb Z.
\]
Let (P=P_0) project onto the resonant modes (m=0), and (Q=I-P). The diagonal inverse on (Q) obeys the sharp bound
\[
 d_r:=\|(QD_rQ)^{-1}\|
 =\frac{1}{\sqrt{r^2+(2\pi/S)^2}},
\]
because the odd-angular sector admits (|m|=1); the even-angular nonresonant sector has the stronger lower frequency (2).

Consider the full block operator
\[
 A=D_r+K=
 \begin{pmatrix}
 -rI+K_{00}&K_{0Q}\\
 K_{Q0}&QD_rQ+K_{QQ}
 \end{pmatrix},
\]
where (K_{00}=PKP), (K_{0Q}=PKQ), (K_{Q0}=QKP), and (K_{QQ}=QKQ). All norms below are operator norms between the corresponding Hilbert subspaces.

## 2. Explicit sufficient condition

Write
\[
 k_{00}=\|K_{00}\|,\quad
 k_{0Q}=\|K_{0Q}\|,\quad
 k_{Q0}=\|K_{Q0}\|,\quad
 k_{QQ}=\|K_{QQ}\|.
\]
Assume
\[
 d_r k_{QQ}<1.
\]
Then the Q-block is invertible by a Neumann series and
\[
 \|A_{QQ}^{-1}\|
 \leq \frac{d_r}{1-d_rk_{QQ}}.
\]
The Schur complement on the resonant sector is
\[
 \mathcal S_0=-rI+K_{00}-K_{0Q}A_{QQ}^{-1}K_{Q0}.
\]
Since
\[
 \|K_{00}-K_{0Q}A_{QQ}^{-1}K_{Q0}\|
 \leq k_{00}+
 \frac{k_{0Q}k_{Q0}d_r}{1-d_rk_{QQ}},
\]
a sufficient condition for (mathcal S_0) to be invertible is
\[
 \boxed{
 k_{00}+
 \frac{k_{0Q}k_{Q0}d_r}{1-d_rk_{QQ}}<r.
 }
\]
Under these two strict inequalities, the full block operator (A) is invertible. This is a direct consequence of the block factorization and the Neumann lemma; no angular-sector invariance of (K) is assumed.

## 3. Quantitative inverse bound

Set
\[
 \delta_0=r-k_{00}-
 \frac{k_{0Q}k_{Q0}d_r}{1-d_rk_{QQ}}>0,
 \qquad
 b_Q=\frac{d_r}{1-d_rk_{QQ}}.
\]
Then
\[
 \|\mathcal S_0^{-1}\|\leq\delta_0^{-1},
 \qquad \|A_{QQ}^{-1}\|\leq b_Q.
\]
The block inverse formula gives
\[
 A^{-1}=
 \begin{pmatrix}
 \mathcal S_0^{-1}&-\mathcal S_0^{-1}K_{0Q}A_{QQ}^{-1}\\
 -A_{QQ}^{-1}K_{Q0}\mathcal S_0^{-1}&
 A_{QQ}^{-1}+A_{QQ}^{-1}K_{Q0}\mathcal S_0^{-1}K_{0Q}A_{QQ}^{-1}
 \end{pmatrix}.
\]
Consequently, a simple (not generally sharp) bound is
\[
 \boxed{
 \|A^{-1}\|\leq
 \delta_0^{-1}(1+b_Qk_{Q0})(1+k_{0Q}b_Q)+b_Q.
 }
\]
This follows by bounding the four blocks and using the norm of the block-diagonal/off-diagonal factorization; the displayed expression is deliberately conservative.

## 4. Why this closes a useful gap

The diagonal Fourier gap alone does not control the full profile operator because (K) may couple resonant and nonresonant modes. The two inequalities above quantify exactly how much coupling can be tolerated:

- (d_rk_{QQ}<1) controls feedback internal to the nonresonant sector.
- The Schur threshold controls the resonant block after its interaction with Q is included.

In particular, the (m=0) modes are not discarded or incorrectly assigned a Floquet gap. At subleading degree they carry the scalar damping (-r), and the second inequality tests whether profile-dependent coupling can overcome that damping.

## 5. Limitations and next obligations

1. The profile-dependent operator (K) and its domain must be specified in the actual weighted/Sobolev spaces used by the coefficient recursion.
2. The four block norms must be rigorously bounded, preferably by validated numerics with outward-rounded interval enclosures.
3. If (K) is unbounded or relatively bounded rather than bounded, the Neumann argument must be replaced by a domain-aware resolvent estimate.
4. The estimate is conditional and does not establish that the required inequalities hold for the Alpöge–Buckmaster profile.
5. No conclusion about existence of the exact DSS profile or Navier–Stokes blow-up follows until the coefficient recursion, matching, and nonlinear remainder are all closed.

**Disposition:** an explicit, symmetry-agnostic Schur threshold has been derived for the resonant/nonresonant split. It sharpens the earlier qualitative block-invertibility checklist into concrete inequalities that can be targeted by interval computation.
