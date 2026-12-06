# PDE-derived time modulus for DSS vorticity tails

Date: 2026-12-06  
Status: conditional PDE/functional-analytic lemma; not a blow-up construction.

## Purpose

The Hilbert-scale tail-tightness lemma converts phase-integrated spatial-tail decay into uniform-in-phase tail decay once a uniform time modulus is available. This note supplies one explicit sufficient route to that modulus directly from the unforced vorticity equation. The required uniform \(H^1\) vorticity bound is strong and is **not** a consequence of the Leray energy inequality.

## Setting and assumptions

Let \(u:[0,P]\times\mathbb R^3\to\mathbb R^3\) be a smooth, divergence-free velocity, let \(\omega=\nabla\times u\), and suppose
\[
\partial_s\omega-\nu\Delta\omega
+u\cdot\nabla\omega-\omega\cdot\nabla u=0,
\qquad \nu>0.
\]
Assume
\[
\sup_{s\in[0,P]}\bigl(\|\omega(s)\|_{H^1}
+\|u(s)\|_{H^2}\bigr)\le K.
\tag{1}
\]
The \(H^2\) velocity bound can be replaced by an appropriate Biot--Savart estimate from \(H^1\) vorticity plus a separately controlled low-frequency component. It is retained explicitly here to avoid hiding the low-frequency issue on \(\mathbb R^3\).

Let \(\chi_R\in W^{1,\infty}(\mathbb R^3)\) be smooth exterior cutoffs satisfying
\[
0\le\chi_R\le1,\qquad
\chi_R(x)=0\ (|x|\le R),\qquad
\chi_R(x)=1\ (|x|\ge2R),
\]
and
\[
\sup_{R\ge1}\|\chi_R\|_{W^{1,\infty}}\le C_\chi.
\tag{2}
\]
Assume also
\[
\int_0^P\|\omega(s)\|_{L^2(\mathbb R^3)}^2\,ds<\infty.
\tag{3}
\]

## Lemma 1 — PDE time regularity in \(H^{-1}\)

There is a constant \(C_{\rm NS}\), depending only on the dimension and the standard Sobolev embeddings, such that
\[
\|\partial_s\omega(s)\|_{H^{-1}}
\le \nu K+C_{\rm NS}K^2=:M
\quad\text{for a.e. }s.
\tag{4}
\]

### Proof

The diffusion term obeys
\[
\|\Delta\omega\|_{H^{-1}}\le\|\omega\|_{H^1}\le K.
\]
Since \(\nabla\cdot u=0\),
\[
u\cdot\nabla\omega=\nabla\cdot(u\otimes\omega),
\]
and therefore
\[
\|u\cdot\nabla\omega\|_{H^{-1}}
\le\|u\otimes\omega\|_2
\le\|u\|_\infty\|\omega\|_2
\le C\|u\|_{H^2}\|\omega\|_{H^1}
\le CK^2.
\]
For the stretching term, Sobolev embedding gives
\[
\|\omega\cdot\nabla u\|_{H^{-1}}
\le\|\omega\cdot\nabla u\|_2
\le\|\omega\|_3\|\nabla u\|_6
\le C\|\omega\|_{H^1}\|u\|_{H^2}
\le CK^2.
\]
Combining the three estimates proves (4).

## Lemma 2 — Uniform phase modulus after exterior localization

Multiplication by \(\chi_R\) is uniformly bounded on \(H^1\), \(L^2\), and \(H^{-1}\), with operator norms bounded by a constant \(C'_\chi\) independent of \(R\). Consequently,
\[
\|\chi_R\omega(t)-\chi_R\omega(s)\|_2
\le L_\chi |t-s|^{1/2},
\tag{5}
\]
where one may take
\[
L_\chi=C'_\chi(2KM)^{1/2}.
\tag{6}
\]

### Proof

The \(H^1\) multiplier bound follows from the product rule and (2). The \(H^{-1}\) bound follows by duality, applying the same \(W^{1,\infty}\) multiplier estimate to test functions in \(H^1\). Equation (4) implies
\[
\|\omega(t)-\omega(s)\|_{H^{-1}}\le M|t-s|,
\]
while (1) gives
\[
\|\omega(t)-\omega(s)\|_{H^1}\le2K.
\]
Hilbert-scale interpolation and the uniform multiplier bounds yield
\[
\|\chi_R(\omega(t)-\omega(s))\|_2^2
\le (C'_\chi)^2\,2KM|t-s|,
\]
which is (5).

## Theorem — Integrated spatial-tail decay implies uniform phase-tail decay

Define
\[
E_R=\int_0^P\|\chi_R\omega(s)\|_2^2\,ds,\qquad
A_R=\sup_{s\in[0,P]}\|\chi_R\omega(s)\|_2^2.
\]
Under (1)--(3), \(E_R\to0\) by dominated convergence. Applying the exact Hölder-cone estimate with \(\alpha=1/2\) and \(c_{1/2}=1/6\) gives
\[
A_R\le
\max\left\{\frac{12E_R}{P},
L_\chi\sqrt{6E_R}\right\}\longrightarrow0.
\tag{7}
\]
Taking the minimum of this bound and the earlier half-height cone bound is also valid and can improve the long-interval constant:
\[
A_R\le
\min\left\{
\max\left(\frac{12E_R}{P},L_\chi\sqrt{6E_R}\right),
\max\left(\frac{8E_R}{P},4L_\chi\sqrt{E_R}\right)
\right\}.
\tag{8}
\]

Thus the spatial vorticity tail is uniformly tight over the entire interval [0,P], not merely small after phase integration.

## Relevance to DSS profile audits

For a candidate DSS profile, (7) is a useful sufficient criterion only after its exact coordinate transform has been written down and every similarity drift, dilation, rotation, and pressure term has been included in a corresponding H^{-1} estimate. The displayed estimate controls the untransformed Navier–Stokes vorticity operator; it is the nonlinear/diffusive baseline, not by itself a bound for the transformed profile equation.

This lemma does not establish those hypotheses for any proposed profile. In particular:

- finite kinetic energy does not imply a uniform \(H^1\) vorticity bound;
- a profile's pointwise decay alone must be checked at the derivative level needed for (1);
- similarity drift, dilation, rotation, and any profile forcing must be included in the equation and estimated if the profile equation is not the untransformed vorticity equation displayed above;
- the conclusion is tail tightness, not profile existence, uniqueness, or blow-up.

## Proof obligations for an actual candidate

1. Verify the precise profile equation and all similarity-coordinate lower-order terms.
2. Derive (1) from the candidate's stated smoothness and decay, without assuming the conclusion being tested.
3. Verify uniform cutoff multiplier bounds and the phase-integrability in (3).
4. Check that the profile-to-physical-solution argument separately establishes the initial-data class and the claimed singularity.

## Classification

- **PROVED:** (4)--(8) under the explicit hypotheses.
- **CONDITIONAL:** application to a DSS profile.
- **NOT ESTABLISHED:** the hypotheses for any specific unforced blow-up candidate.
- **NOT A BLOW-UP RESULT.**
