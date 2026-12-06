# Quantitative lower bound on peak enstrophy for critical DSS profiles

**Date:** 2026-12-06
**Status:** conditional necessary estimate derived from the pressure-free enstrophy identity; not an existence or blow-up theorem.

## 1. Setting

Assume the hypotheses of `DSS_PRESSURE_FREE_ENSTROPHY_CRITICAL_PROFILE_CLASS_20261206_GPT62.md`: a smooth recurrent divergence-free profile with
\[
|W|\lesssim(1+r)^{-1},\quad
|\nabla W|\lesssim(1+r)^{-2},\quad
|\nabla^2W|\lesssim(1+r)^{-3}.
\]
Let \(\omega=\nabla\times W\), and define
\[
A(s)=\|\nabla W(s)\|_2^2=\|\omega(s)\|_2^2,\qquad
B(s)=\|\Delta W(s)\|_2^2=\|\nabla\omega(s)\|_2^2.
\]
Both are finite and continuous. They are periodic in \(s\), since recurrence is by an orthogonal isometry.

The pressure-free enstrophy identity, first in distributions in \(s\) and then classically by continuity, is
\[
\boxed{
\frac12 A'(s)+\nu B(s)+\frac14 A(s)
=\mathcal S(s),\qquad
\mathcal S(s)=\int_{\mathbb R^3}(\omega\cdot\nabla)W\cdot\omega\,dy.
}
\]

## 2. Interpolation estimate for vortex stretching

Let \(C_{\rm Sob}\) be a Sobolev constant such that
\[
\|f\|_6\le C_{\rm Sob}\|\nabla f\|_2
\]
for the vector- and matrix-valued fields used below. Interpolation between \(L^2\) and \(L^6\), followed by Sobolev, gives
\[
\|\nabla W\|_3
\le C_{\rm Sob}^{1/2}
\|\nabla W\|_2^{1/2}\|\nabla^2W\|_2^{1/2}
=C_{\rm Sob}^{1/2}A^{1/4}B^{1/4},
\]
and
\[
\|\omega\|_3
\le C_{\rm Sob}^{1/2}
\|\omega\|_2^{1/2}\|\nabla\omega\|_2^{1/2}
=C_{\rm Sob}^{1/2}A^{1/4}B^{1/4}.
\]
Consequently
\[
|\mathcal S(s)|
\le\|\nabla W\|_3\|\omega\|_3^2
\le C_{\rm Sob}^{3/2}A(s)^{3/4}B(s)^{3/4}.
\]

## 3. Evaluate at a maximum of enstrophy

Choose \(s_*\) where the continuous periodic function \(A(s)\) attains its maximum. Since the distributional enstrophy identity has a continuous right-hand side, \(A\) is \(C^1\); hence \(A'(s_*)=0\).

At this phase,
\[
\nu B_*+\frac14A_*
=\mathcal S_*
\le C_{\rm Sob}^{3/2}A_*^{3/4}B_*^{3/4}.
\]
The profile is nonzero, so \(A_*>0\). Put \(x=B_*/A_*>0\). Dividing by \(A_*^{3/4}B_*^{3/4}\) gives
\[
A_*^{-1/2}
\left(\nu x^{1/4}+\frac14x^{-3/4}\right)
\le C_{\rm Sob}^{3/2}.
\]
The scalar function
\[
f(x)=\nu x^{1/4}+\frac14x^{-3/4}
\]
has its unique minimum at \(x=3/(4\nu)\), because
\[
f'(x)=\frac1{16}x^{-7/4}(4\nu x-3).
\]
Its minimum is
\[
f_{\min}=\frac43\nu^{3/4}\left(\frac34\right)^{1/4}.
\]
Therefore
\[
\boxed{
\max_s\|\nabla W(s)\|_2^2
\ge
\frac{8\sqrt3}{9\,C_{\rm Sob}^3}\,\nu^{3/2}.
}
\]
Equivalently, the exact rational squared form is
\[
\boxed{
\left(\max_s A(s)\right)^2 C_{\rm Sob}^6
\ge \frac{64}{27}\nu^3.
}
\]

## 4. Use as a candidate-certificate screen

This gives a quantitative necessary lower bound on the peak enstrophy of every nonzero smooth recurrent profile in the critical decay class. It can reject a proposed profile if a rigorous upper enclosure of its maximum enstrophy lies below the bound.

The estimate is not sufficient for existence. Passing it does not verify the nonlinear profile equation, the certificate, pressure, or physical-time matching. The Sobolev constant and the vector/matrix norm convention must be fixed consistently before numerical use.

## 5. Verification boundary

The analytic ingredients are the pressure-free enstrophy identity, Sobolev interpolation, and a one-variable minimization. The companion exact-rational checker verifies the minimizer and the coefficient \(64/27\); it does not verify the profile or a computer-assisted certificate.

### Distributional-in-time justification

To obtain the differential identity, multiply the vorticity equation by a compactly supported smooth time test function times a spatially truncated vorticity, integrate by parts in time and space, and let the spatial cutoff radius tend to infinity. The boundary errors listed in the companion pressure-free balance are uniform in similarity time and vanish. The quantities `A(s)`, `B(s)`, and `S(s)` are continuous by smoothness and the uniform spatial decay. Thus the resulting distributional identity has a continuous right-hand side; it follows that `A` is continuously differentiable and the identity holds pointwise. This justifies evaluating it at a phase where `A` is maximal.
