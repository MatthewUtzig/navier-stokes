# Leray projection preserves the sharp thin-slab low-frequency logarithm

**Date:** 2026-12-06  
**Status:** Exact Fourier asymptotic for radial curl-free horizontal forcing; conditional forcing model, not nonlinear closure.

## Theorem

Let \(A(x_h)=a(|x_h|)e_r\) be a smooth, regular-at-axis, curl-free radial vector field in \(L^2(\mathbb R^2;\mathbb R^2)\), and let \(H\) have Fourier transform \(\widehat H\) continuous at zero and in \(L^2(\mathbb R)\). Set
\[
F_\epsilon(x_h,z)=(A(x_h)H(z/\epsilon),0),
\]
and let \(P\) be the three-dimensional Leray projector. For fixed \(\kappa>0\), define
\[
N_\kappa(G)^2=\int_{\mathbb R^2\times\mathbb R}
(\kappa^2+\zeta^2)^{-1/2}|\widehat G(\xi,\zeta)|^2\,d\xi d\zeta.
\]
Then
\[
\boxed{\lim_{\epsilon\downarrow0}
\frac{N_\kappa(PF_\epsilon)^2}
{\epsilon^2\log(1/\epsilon)}
=2|\widehat H(0)|^2\|A\|_2^2.}
\]
Thus Leray projection does not remove the leading low-frequency logarithm for nonzero vertical mean.

If \(\widehat H(0)=0\) and \(\widehat H(s)=O(|s|)\) near zero, then
\[
N_\kappa(PF_\epsilon)=O(\epsilon).
\]

## Exact multiplier identity

Because \(A\) is radial and curl-free in two dimensions, \(\widehat A(\xi)\) is longitudinal to \(\xi\) almost everywhere. The 3D Leray multiplier on this horizontal vector has squared norm factor \(\zeta^2/(|\xi|^2+\zeta^2)\). Fourier scaling \(\zeta=s/\epsilon\) gives the exact identity
\[
N_\kappa(PF_\epsilon)^2
=\epsilon^2\int_{\mathbb R^2}|\widehat A(\xi)|^2
I_\epsilon(\xi)\,d\xi,
\]
where
\[
I_\epsilon(\xi)=\int_{\mathbb R}
\frac{|\widehat H(s)|^2}{\sqrt{(\kappa\epsilon)^2+s^2}}
\frac{s^2}{s^2+\epsilon^2|\xi|^2}\,ds.
\]

## Proof of the nonzero-mean limit

Write \(\delta=\kappa\epsilon\). The multiplier factor lies in \([0,1]\), so
\[
0\le I_\epsilon(\xi)\le J(\delta),\qquad
J(\delta)=\int_{\mathbb R}
\frac{|\widehat H(s)|^2}{\sqrt{\delta^2+s^2}}\,ds.
\]
The sharp one-dimensional logarithmic lemma gives
\[
\frac{J(\kappa\epsilon)}{\log(1/\epsilon)}
\longrightarrow 2|\widehat H(0)|^2,
\]
so this ratio is uniformly bounded for sufficiently small \(\epsilon\).

Fix \(\xi\) and \(a\in(0,1)\). On \(\epsilon^a\le|s|\le\rho\), for fixed small \(\rho>0\), both
\[
\frac{\sqrt{(\kappa\epsilon)^2+s^2}}{|s|}\to1,
\qquad
\frac{s^2}{s^2+\epsilon^2|\xi|^2}\to1
\]
uniformly as \(\epsilon\downarrow0\). By continuity of \(\widehat H\) at zero, \(|\widehat H(s)|^2\) can be made uniformly as close to \(|\widehat H(0)|^2\) as desired on this interval by choosing \(\rho\) small. The two-sided integral of \(1/|s|\) over this annulus, divided by \(\log(1/\epsilon)\), tends to \(2a\). Nonnegativity therefore gives
\[
\liminf_{\epsilon\downarrow0}
\frac{I_\epsilon(\xi)}{\log(1/\epsilon)}
\ge2a|\widehat H(0)|^2.
\]
Let \(a\uparrow1\). The upper bound by \(J(\kappa\epsilon)\) gives the matching limsup. Hence the pointwise limit holds for every fixed \(\xi\).

For the outer integral, dominated convergence applies because
\[
\frac{I_\epsilon(\xi)}{\log(1/\epsilon)}
\le\frac{J(\kappa\epsilon)}{\log(1/\epsilon)}
\]
is uniformly bounded, while \(|\widehat A|^2\) is integrable. Plancherel proves the theorem.

## Zero-mean case

If \(\widehat H(s)=O(|s|)\) near zero, then \(J(\delta)\) is uniformly bounded: near zero the integrand is \(O(|s|)\), and away from zero it is bounded by a constant times \(|\widehat H|^2\). Since the Leray multiplier is at most one,
\[
N_\kappa(PF_\epsilon)^2
\le\epsilon^2\|A\|_2^2\sup_{0<\delta\le1}J(\delta)
=O(\epsilon^2).
\]

## Consequence and limitation

For the exact radial centrifugal forcing of a thin pure-swirl slab, the 3D Leray projection retains the same leading logarithmic cost. Projection cannot be invoked to erase the nonzero-mean low-frequency obstruction. Zero axial mean removes this particular logarithm under the stated regularity.

This is an instantaneous Fourier statement for a separable forcing model. It does not prove that a Navier–Stokes swirl solution has this form, control its time evolution, close the meridional Stokes–Duhamel system, or establish blow-up.

## Numerical sanity check

For \(|\widehat H(s)|^2=e^{-s^2}\), fixed \(\kappa=|\xi|=1\), and projected multiplier \(s^2/(s^2+\epsilon^2|\xi|^2)\), dependency-free Simpson integration after \(s=\epsilon\sinh t\) gave ratios \(I_\epsilon(\xi)/\log(1/\epsilon)\) of 1.74169938, 1.82759951, and 1.87069739 for \(\epsilon=10^{-2},10^{-3},10^{-4}\), approaching the proved coefficient 2. For the zero-mean model \(|\widehat H(s)|^2=s^2e^{-s^2}\), the corresponding integral remained bounded and approached 1. These are sanity checks, not interval certificates.

## Nonnegative axial-profile corollary for pure-swirl forcing

Suppose additionally that the separable vertical profile satisfies (H\in L^1(\mathbb R)), (H\ge0) almost everywhere, and (H\not\equiv0). Under the Fourier convention used here, \(\widehat H(0)=c_{\mathcal F}\int H\) with a fixed nonzero normalization constant, so \(\widehat H(0)\ne0\). The sharp logarithmic coefficient is therefore strictly positive:
\[
\lim_{\epsilon\downarrow0}
\frac{N_\kappa(PF_\epsilon)^2}
{\epsilon^2\log(1/\epsilon)}
=2|c_{\mathcal F}|^2\left(\int_{\mathbb R}H(z)\,dz\right)^2\|A\|_2^2>0.
\]
In particular, the zero-mean branch \(\widehat H(0)=0\) is unavailable for a nontrivial nonnegative axial profile. For a separable centrifugal source \(q(r,z)=a(r)H(z/\epsilon)\) with \(a(r)\ge0\) and \(q\ge0\), nontriviality forces the axial factor to have nonzero mean whenever the factorization is valid.

This makes the low-frequency logarithm a structural obstruction for the nonnegative separable pure-swirl slab model, not a removable artifact of a rough upper bound. Avoiding it requires changing at least one premise: a sign-changing axial source (not compatible with a nonnegative separable q), nonseparable geometry, or a different function-space/observable target. This corollary does not apply to general axisymmetric Navier–Stokes trajectories without the separability and integrability assumptions, and it does not prove blow-up or rule out other geometries.
