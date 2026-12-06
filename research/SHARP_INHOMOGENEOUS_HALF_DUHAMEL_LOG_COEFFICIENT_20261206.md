# Sharp low-frequency asymptotic for the inhomogeneous vertical half-derivative norm

**Date:** 2026-12-06  
**Status:** Exact asymptotic lemma under explicit Fourier regularity. This is not a nonlinear Navier–Stokes closure or blow-up theorem.

## 1. Setup

Let (A\in L^2(\mathbb R^2)), (H\in L^1(\mathbb R)), and assume its Fourier transform \(\widehat H\) is continuous at zero and belongs to \(L^2(\mathbb R)\). For
\[
F_\epsilon(x_h,z)=A(x_h)H(z/\epsilon),
\]
the vertical inhomogeneous half-derivative norm from the associated Stokes–Duhamel estimate has the scaling
\[
N_\kappa(F_\epsilon)^2
=\epsilon^2\|A\|_2^2J(\delta),\qquad
J(\delta)=\int_{\mathbb R}
\frac{|\widehat H(s)|^2}{\sqrt{\delta^2+s^2}}\,ds,
\quad \delta=\kappa\epsilon.
\]

## 2. Sharp nonzero-mean asymptotic

If \(\widehat H(0)\ne0\), then
\[
\boxed{\lim_{\delta\downarrow0}
\frac{J(\delta)}{\log(1/\delta)}
=2|\widehat H(0)|^2.}
\]
Thus, for fixed \(\kappa>0\),
\[
N_\kappa(F_\epsilon)
\sim \sqrt2\,\epsilon\|A\|_2|\widehat H(0)|
\sqrt{\log(1/(\kappa\epsilon))}
\quad (\epsilon\downarrow0).
\]

### Proof

Fix \(\rho\in(0,1)\). The contribution to \(J\) from \(|s|\ge\rho\) is bounded uniformly in \(\delta\) by \(\rho^{-1}\|\widehat H\|_2^2\). Given \(\eta>0\), continuity at zero gives \(\rho_\eta>0\) such that
\[
\big||\widehat H(s)|^2-|\widehat H(0)|^2\big|\le\eta
\quad (|s|<\rho_\eta).
\]
The exact kernel integral is
\[
\int_{-\rho_\eta}^{\rho_\eta}
\frac{ds}{\sqrt{\delta^2+s^2}}
=2\operatorname{asinh}(\rho_\eta/\delta)
=2\log(1/\delta)+O_\eta(1).
\]
Replacing \(|\widehat H(s)|^2\) by \(|\widehat H(0)|^2\) on this interval incurs an error at most \(2\eta\operatorname{asinh}(\rho_\eta/\delta)\). Divide by \(\log(1/\delta)\), take \(\delta\downarrow0\), then \(\eta\downarrow0\). The bounded outer contribution vanishes after division. This proves the limit.

## 3. Zero-mean case

If \(\widehat H(0)=0\) and \(\widehat H(s)=O(|s|)\) near zero, then
\[
\sup_{0<\delta\le1}J(\delta)<\infty.
\]
Indeed, near zero the integrand is bounded by \(C|s|\), while away from zero it is bounded by \(\rho^{-1}|\widehat H(s)|^2\). Consequently
\[
N_\kappa(F_\epsilon)=O(\epsilon),
\]
with no logarithmic loss.

## 4. Interpretation

The logarithm is not merely an artifact of a coarse upper bound. Its leading coefficient is exactly determined by the vertical mean through \(\widehat H(0)\). Zero vertical mean removes this low-frequency logarithm under the stated regularity.

This sharpens the previous order estimate
\[
N_\kappa(F_\epsilon)
=O\!\left(\epsilon\sqrt{\log(1/(\kappa\epsilon))}\right).
\]

## 5. Evidence boundary

This is a Fourier-norm asymptotic only. It does not prove that the Navier–Stokes meridional forcing has this separable form, that its weighted norm is controlled by the swirl equation, or that the Stokes–Duhamel estimate closes the nonlinear system. The cylindrical Leray projection, pressure, axis regularity, and time-dependent forcing still require separate estimates. No blow-up or regularity theorem follows.

The coefficient 2 uses the two-sided one-dimensional Fourier integral. A different Fourier normalization changes the coefficient through the definition of \(\widehat H\); implementations must state their convention.
