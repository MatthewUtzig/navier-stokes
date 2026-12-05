# Betchov identity sharpens the periodic-profile L2 strain threshold

**Date:** 2026-12-05  
**Status:** conditional analytic sharpening of an existing necessary profile bound; not a profile construction or blow-up theorem.  
**Target:** smooth, spatially decaying, similarity-time-periodic profiles for the unforced 3D Navier–Stokes equations on R^3.

## 1. Starting periodic-profile identity

Let W(s,y) be divergence-free, smooth, periodic in similarity time s, and sufficiently decaying in space that the integrations by parts and L2 identities below are justified. Use the profile equation and notation in `PERIODIC_SELF_SIMILAR_ENSTROPHY_BALANCE.md`. Set

\[
G(s)=\|\nabla W(s)\|_2^2,\qquad
Y(s)=\|\Delta W(s)\|_2.
\]

The enstrophy identity is

\[
\frac12 G'(s)+\nu Y(s)^2+N(W(s))+\frac14G(s)=0,
\tag{1}
\]

where

\[
N(W)=\int_{\mathbb R^3}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy.
\]

At a maximum of G over one similarity period, G'=0. The purpose of this note is to sharpen the bound on N using the integrated Betchov identity, rather than only a pointwise estimate on the full gradient tensor.

## 2. Integrated Betchov identity

Write A=\nabla W with A_{ij}=\partial_jW_i, and decompose

\[
S=\tfrac12(A+A^{\mathsf T}),\qquad
K=\tfrac12(A-A^{\mathsf T}),\qquad
\omega=\nabla\times W.
\]

Then S is symmetric and trace-free. With this curl convention,
K is minus one half of the cross-product matrix of \omega, so

\[
K^2=\frac14(\omega\otimes\omega-|\omega|^2I).
\tag{2}
\]

The cubic in (1) can be written

\[
N(W)=\int A_{ij}A_{ik}A_{kj}\,dy
=\int\operatorname{tr}(A^{\mathsf T}A^2)\,dy.
\tag{3}
\]

Expanding A=S+K and using symmetry, skew-symmetry, and cyclicity of trace gives the pointwise algebraic identity

\[
\operatorname{tr}(A^{\mathsf T}A^2)
=\operatorname{tr}(S^3)-\operatorname{tr}(SK^2)
=\operatorname{tr}(S^3)-\frac14\omega\cdot S\omega.
\tag{4}
\]

The vorticity enstrophy equation, paired with \omega and integrated over space, gives

\[
\int_{\mathbb R^3}\omega\cdot S\omega\,dy=-N(W).
\tag{5}
\]

Equation (5) is an integrated identity; it is not a pointwise identity. Its use requires the same decay and boundary-term justification as the enstrophy balance. Combining (3)--(5) yields the Betchov identity

\[
\boxed{
\int_{\mathbb R^3}\operatorname{tr}(S^3)\,dy
=-\frac34\int_{\mathbb R^3}\omega\cdot S\omega\,dy,
\qquad
N(W)=\frac43\int_{\mathbb R^3}\operatorname{tr}(S^3)\,dy.
}
\tag{6}
\]

## 3. Sharp strain-cubic estimate

If the eigenvalues of a symmetric trace-free 3x3 matrix S are \lambda_1,\lambda_2,\lambda_3, then their sum is zero. Maximizing the absolute cubic sum at fixed sum of squares gives two equal eigenvalues; the extremal ratio occurs at a multiple of (2,-1,-1). Hence

\[
|\operatorname{tr}(S^3)|
\leq\frac1{\sqrt6}|S|_F^3,
\tag{7}
\]

with equality for S=\operatorname{diag}(2a,-a,-a), a\ne0. Integrating (7) and using (6),

\[
|N(W)|\leq\frac4{3\sqrt6}\|S\|_3^3.
\tag{8}
\]

## 4. Strain norms and interpolation

For divergence-free W with the stated decay, integration by parts or Fourier transform gives the exact identities

\[
\|S\|_2^2=\frac12\|\nabla W\|_2^2,
\qquad
\|\nabla S\|_2^2=\frac12\|\Delta W\|_2^2.
\tag{9}
\]

For the second identity, the full Hessian norm satisfies
\|\nabla^2W\|_2=\|\Delta W\|_2, and the divergence-free Fourier symbol gives
\|\nabla S\|_2^2=\frac12\|\nabla^2W\|_2^2.

Let C_GN be any valid constant in the scalar three-dimensional inequality

\[
\|g\|_3\leq C_{GN}\|g\|_2^{1/2}\|\nabla g\|_2^{1/2}.
\tag{10}
\]

Apply (10) to g=|S| and use the Kato inequality
|\nabla|S||\leq|\nabla S|. Equations (9) give

\[
\|S\|_3
\leq\frac{C_{GN}}{\sqrt2}
\|\nabla W\|_2^{1/2}\|\Delta W\|_2^{1/2}.
\tag{11}
\]

Combining (8) and (11), with X=\|\nabla W\|_2 and Y=\|\Delta W\|_2,

\[
\boxed{
|N(W)|\leq
\frac{C_{GN}^3}{3\sqrt3}X^{3/2}Y^{3/2}.
}
\tag{12}
\]

The coefficient follows from
\frac4{3\sqrt6}\,2^{-3/2}=\frac1{3\sqrt3}.

## 5. Sharpened necessary amplitude threshold

At a maximum s_* of G over one similarity period, (1) and (12) imply

\[
\nu Y_*^2+\frac14X_*^2
\leq\frac{C_{GN}^3}{3\sqrt3}
X_*^{3/2}Y_*^{3/2}.
\tag{13}
\]

For a nontrivial profile, X_*,Y_*>0. Set r=Y_*/X_* and divide by X_*^2:

\[
X_*\geq\frac{3\sqrt3}{C_{GN}^3}
\left(\nu r^{1/2}+\frac14r^{-3/2}\right).
\]

The expression in parentheses has its global minimum at
r^2=3/(4\nu), where its value is (4\nu/3)^{3/4}. Therefore

\[
\boxed{
\max_s\|\nabla W(s)\|_2
\geq\frac{3\sqrt3}{C_{GN}^3}
\left(\frac{4\nu}{3}\right)^{3/4}.
}
\tag{14}
\]

## 6. Comparison with the existing pointwise matrix estimate

The existing `WEIGHTED_STRAIN_THRESHOLD.md` uses the sharp pointwise trace-free-gradient estimate
|N(W)|\leq\|\nabla W\|_3^3/\sqrt6. Applying the same scalar constant C_GN gives the nonlinear coefficient C_GN^3/\sqrt6 and the corresponding peak-amplitude threshold

\[
\frac{\sqrt6}{C_{GN}^3}\left(\frac{4\nu}{3}\right)^{3/4}.
\]

The Betchov-based coefficient in (12) is smaller by the factor \sqrt2/3; equivalently, the necessary peak-amplitude threshold (14) is larger by

\[
\frac{3\sqrt3}{\sqrt6}=\frac3{\sqrt2}.
\]

This comparison uses the same C_GN convention and the same profile hypotheses. It is a sharper L2-strain amplitude diagnostic, complementary to the existing weighted L-infinity strain condition. It does not imply that a candidate profile exists or that any candidate violates the bound.

## 7. Scope and proof obligations

- The Betchov identity is integrated over space; all boundary terms must vanish. The critical velocity tail |W|=O(|y|^{-1}) alone is insufficient. The derivative and pressure bounds in `PERIODIC_SELF_SIMILAR_ENSTROPHY_BALANCE.md`, or stronger assumptions, must be established.
- The profile must be smooth, divergence-free, and periodic in similarity time, with finite quantities in (1), (6), and (9).
- C_GN must be an upper-valid constant in exactly the scalar norm convention (10) before numerical exclusion is attempted.
- A certified upper bound on the profile's peak X below (14) would exclude that profile under these hypotheses. A profile above the threshold is not thereby validated.
- This is a conditional necessary estimate. It does not construct a profile, verify the Alpöge--Buckmaster certificate, establish stability, or prove finite-time blow-up from smooth initial data.

The regression script `check_betchov_l2_strain_sharpening.py` checks the finite-dimensional identities exactly on rational matrices and checks the integrated identity and norm relations on a manufactured periodic Fourier field. The finite tests are diagnostics; the analytic arguments above carry the proof obligations.
