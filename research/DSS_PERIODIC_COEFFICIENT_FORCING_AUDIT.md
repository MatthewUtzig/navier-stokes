# DSS periodic-coefficient forcing audit
Date: 2026-12-05
Parent: FORMAL_DSS_ASYMPTOTIC_STATIONARITY_HIERARCHY.md
Status: exact symbolic ODE audit; conditional asymptotic result only.

## Purpose
The coefficient hierarchy uses
\[
\partial_s c_m+\lambda_m c_m=F_m(s,\omega),\qquad
\lambda_m=(m+1)/2.
\]
When F_m is independent of similarity time, periodicity forces a nonresonant coefficient to be stationary. Do not overextend that conclusion: if F_m is periodic and nonconstant, the unique periodic solution is generally nonconstant even when \lambda_m is nonzero.

## Exact periodic forcing calculation
For frequency \omega=2\pi/S, let
\[
F(s)=A\cos(\omega s)+B\sin(\omega s),\quad
c(s)=a\cos(\omega s)+b\sin(\omega s).
\]
The equation c'+lambda c=F yields
\[
\begin{pmatrix}\lambda&\omega\\-\omega&\lambda\end{pmatrix}
\begin{pmatrix}a\\b\end{pmatrix}
=
\begin{pmatrix}A\\B\end{pmatrix},
\]
so
\[
a=\frac{\lambda A-\omega B}{\lambda^2+\omega^2},\qquad
b=\frac{\omega A+\lambda B}{\lambda^2+\omega^2}.
\]
For any real lambda, this is periodic. Unless A=B=0, it is nonstationary. Periodicity alone therefore does not establish coefficient stationarity.

At resonance lambda=0, a periodic solution exists exactly when the forcing has zero mean over a period. A nonzero mean causes secular drift. A mean-zero periodic forcing produces a nonconstant periodic coefficient.

## What the hierarchy actually needs
The induction in FORMAL_DSS_ASYMPTOTIC_STATIONARITY_HIERARCHY.md is valid only if the lower-order stationary coefficients, pressure reconstruction/normalization, and all coefficient identities together establish that F_m is independent of s. This is a separate hypothesis to prove at every order; periodicity of W alone is insufficient.

For the degree -3 equation, stationarity of a and of the globally matched pressure coefficient Q makes
F_{-3}=nu Delta a-(a.grad)a-grad(r^-2 Q)
independent of s, after which b'-b=F_{-3} has the unique periodic solution b=-F_{-3}.

## Reproducibility
Run research/check_dss_periodic_coefficient_ode.py. The script checks exact drift eigenvalues, radial Laplacian factors for homogeneous degrees -1/-2/-3, constant-forcing rigidity, and explicit periodic-forcing cases in both resonant and nonresonant settings.

## Classification
This audit validates coefficient ODE algebra and identifies the exact induction obligation. It does not prove the expansion exists, the pressure coefficients are stationary, the profile exists, or blow-up occurs.
