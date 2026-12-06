# Residual-corrected vorticity identity for backward DSS profiles

**Date:** 2026-12-06  
**Classification:** Conditional exact identity; not a blow-up theorem.  
**Purpose:** Fix the curl/dilation coefficient and residual sign before using an enstrophy lower bound in a profile-certificate audit.

## 1. Profile equation and hypotheses

Let a smooth divergence-free profile (W(s,y)) on (mathbb R^3) satisfy
[
W_s+\tfrac12 W+\tfrac12(y\cdot\nabla)W-\nu\Delta W
 +(W\cdot\nabla)W+\nabla p=F,
\qquad \nabla\cdot W=0. \tag{1}
]
Assume enough spatial decay and regularity to justify curl, integration by parts, and vanishing boundary terms. Assume (|\nabla\times W(s)\|_2^2) is periodic in (s), or periodic up to an orthogonal spatial action. Averages below are normalized over one period.

Set
[
\omega=\nabla\times W,\quad
S=\tfrac12(\nabla W+\nabla W^T),
]
[
A=\overline{\int |\nabla\omega|^2}
 =\overline{\int |\Delta W|^2},\quad
B=\overline{\int |\omega|^2},\quad
T=\overline{\int \omega\cdot S\omega}.
]
The equality defining (A) uses (
abla\cdot W=0) and decay.

## 2. Curl identities

The spatial dilation term has an essential commutator:
[
\nabla\times((y\cdot\nabla)W)
=(y\cdot\nabla)\omega+\omega. \tag{2}
]
The transport term satisfies
[
\nabla\times((W\cdot\nabla)W)
=(W\cdot\nabla)\omega-(\omega\cdot\nabla)W. \tag{3}
]
Thus the curl of (1) is
[
\omega_s+\omega+\tfrac12(y\cdot\nabla)\omega
-\nu\Delta\omega
+(W\cdot\nabla)\omega-(\omega\cdot\nabla)W
=\nabla\times F. \tag{4}
]
In particular, the coefficient of the explicit (omega) term is (1), not (1/2).

## 3. Period-averaged enstrophy identity

Pair (4) with (omega) and integrate over space.

The time derivative averages to zero. The dilation term is
[
\frac12\int (y\cdot\nabla)\omega\cdot\omega
=\frac14\int y\cdot\nabla|\omega|^2
=-\frac34\int|\omega|^2,
]
since (
abla\cdot y=3). Combining this with the explicit (+omega) term leaves (+B/4).

Diffusion contributes (+\nu A), and divergence-free transport contributes zero. The stretching term is (-T), because the antisymmetric part of (
abla W) has zero quadratic form. Finally,
[
\langle\nabla\times F,\omega\rangle
=\langle F,\nabla\times\omega\rangle
=-\langle F,\Delta W\rangle,
]
where (
abla\times\omega=-\Delta W).

Consequently,
[
\boxed{\frac14 B+\nu A-T
=-\overline{\langle F,\Delta W\rangle}}
\tag{5}
]
or equivalently
[
\boxed{T=\nu A+\frac14B
+\overline{\langle F,\Delta W\rangle}.}
\tag{6}
]

If the certificate controls the relevant Leray-projected residual in a norm (F_2) such that
[
|\overline{\langle F,\Delta W\rangle}|
\le F_2\sqrt A,
]
then
[
\boxed{T\ge \nu A+\frac14B-F_2\sqrt A.} \tag{7}
]
The norm convention and any coefficient-dependent correction to (F) must match the source certificate exactly; substituting an uncorrected residual norm is not justified.

## 4. Audit checklist

- Retain the extra (+\omega) in (2); omitting it changes (B/4) and invalidates (5)--(7).
- Verify the sign in (3) against the chosen vorticity convention.
- Confirm the residual is paired with (-\Delta W), so gradient components of (F) do not contribute.
- Check decay and periodicity hypotheses before averaging.
- Check that the certificate's residual is the corrected projected residual, including all basis coefficients and norm-conversion constants.
- Treat (7) as a conditional lower bound, not as a construction of (W), a certificate verification, or a blow-up result.

## 5. Scope

Equations (5)--(7) are exact consequences of (1) under the stated hypotheses. They provide a sign- and coefficient-checked interface between a profile residual certificate and a time-averaged enstrophy/stretching estimate. They do not establish that a nontrivial profile satisfying those hypotheses exists.
