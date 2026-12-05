# Weak-DSS fractional Sobolev constant normalization audit

**Date:** 2026-12-05. **Scope:** normalization check for the scalar sharp fractional Sobolev constant used by the weak-DSS cubic-strain closure. This is not a new PDE theorem.

Use the Fourier convention

\[
\widehat f(\xi)=\int_{\mathbb R^3}e^{-ix\cdot\xi}f(x)\,dx,\qquad
\|f\|_2^2=(2\pi)^{-3}\|\widehat f\|_2^2.
\]

The sharp \(\dot H^{1/2}(\mathbb R^3)\to L^3(\mathbb R^3)\) Sobolev extremizer is proportional to

\[ f(x)=(1+|x|^2)^{-1}. \]

## Extremizer normalization

Radial integration gives

\[
\int_{\mathbb R^3}|f|^3dx
=4\pi\int_0^\infty\frac{r^2}{(1+r^2)^3}dr
=4\pi\int_0^{\pi/2}\sin^2\theta\cos^2\theta\,d\theta
=\frac{\pi^2}{4}.
\]

The radial Fourier transform is

\[
\widehat f(\xi)=\frac{2\pi^2}{|\xi|}e^{-|\xi|}.
\]

Consequently, by Plancherel

\[
\begin{aligned}
\|(-\Delta)^{1/4}f\|_2^2
&=(2\pi)^{-3}4\pi\int_0^\infty r^3
\left(\frac{2\pi^2e^{-r}}r\right)^2dr\\
&=(2\pi)^{-3}16\pi^5\int_0^\infty r e^{-2r}dr
=\frac{\pi^2}{2}.
\end{aligned}
\]

Thus the extremizer ratio is

\[
\frac{\|f\|_3^2}{\|(-\Delta)^{1/4}f\|_2^2}
=\frac{(\pi^2/4)^{2/3}}{\pi^2/2}
=2^{-1/3}\pi^{-2/3}.
\]

By the sharp fractional Sobolev theorem, this fixes the best constant as

\[
\boxed{C_{1/2}=2^{-1/6}\pi^{-1/3}},\qquad
\boxed{C_{1/2}^{12}=\frac1{4\pi^4}}.
\]

## Use in the weak-profile estimate

The cubic-strain proof applies this scalar inequality to \(g=|S|_F\), with the Kato inequality and interpolation

\[
\|g\|_3\le C_{1/2}\|g\|_{\dot H^{1/2}}
\le C_{1/2}\|g\|_2^{1/2}\|\nabla g\|_2^{1/2}
\le C_{1/2}\|S\|_2^{1/2}\|\nabla S\|_2^{1/2}.
\]

This confirms the normalization used in WEAK_DSS_CUBIC_STRAIN_GN_CLOSURE_20261205.md. The sharp constant is scalar; no matrix-valued sharp Sobolev theorem is being assumed.

## Scope

- The extremizer calculation fixes the Fourier normalization and verifies the stated constant.
- Sharpness uses the standard sharp fractional Sobolev theorem; the extremizer computation alone gives the matching candidate ratio.
- This audit does not verify the weak enstrophy or Betchov identities, construct a weak DSS profile, or prove blow-up.