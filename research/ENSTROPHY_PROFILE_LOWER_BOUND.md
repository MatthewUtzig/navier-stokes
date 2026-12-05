# Quantitative enstrophy lower bound for a nonzero periodic similarity profile

**Status:** conditional necessary bound derived from the period-averaged enstrophy identity. It is not a profile construction.

Let \(U(y,s)\) be a smooth divergence-free backward discretely self-similar profile with period \(T\), \(\Omega=\nabla\times U\), and viscosity \(\nu>0\). Assume the period-averaged enstrophy identity is justified:
\[
\frac14 E+\nu D
=\int_0^T\!\!\int_{\mathbb R^3}\Omega\cdot S(U)\Omega\,dy\,ds,
\]
where
\[
E=\int_0^T\|\Omega(s)\|_2^2\,ds,\qquad
D=\int_0^T\|\nabla\Omega(s)\|_2^2\,ds,\qquad
S(U)=\tfrac12(\nabla U+\nabla U^\mathsf T).
\]

Assume also that the decaying Biot–Savart representation has no harmonic remainder, so the matrix Riesz-transform estimate holds:
\[
\|\nabla U(s)\|_3\le C_{\rm CZ}\|\Omega(s)\|_3.
\]
Let \(C_{\rm S}\) be a Sobolev constant for \(\|f\|_6\le C_{\rm S}\|\nabla f\|_2\) in \(\mathbb R^3\). Interpolation gives
\[
\|\Omega\|_3^3
\le C_{\rm S}^{3/2}\|\Omega\|_2^{3/2}\|\nabla\Omega\|_2^{3/2}.
\]
Therefore, with \(C=C_{\rm CZ}C_{\rm S}^{3/2}\),
\[
\begin{aligned}
\frac14 E+\nu D
&\le \int_0^T\|\nabla U\|_3\|\Omega\|_3^2\,ds\\
&\le C\int_0^T\|\Omega\|_2^{3/2}\|\nabla\Omega\|_2^{3/2}\,ds\\
&\le C E^{3/4}D^{3/4}.
\end{aligned} \tag{1}
\]
The last step is Hölder in time with exponents \(4/3\) and \(4/3\).

For a nonzero profile, \(E,D>0\). Set \(x=D/E\). Dividing (1) by \(E\) yields
\[
E^{1/2}\ge \frac{\frac14+\nu x}{C x^{3/4}}. \tag{2}
\]
The fourth power of the right-hand factor without \(C^{-1}\) is
\[
h(x)=\frac{(\frac14+\nu x)^4}{x^3},\qquad
h'(x)=\frac{(\frac14+\nu x)^3}{x^4}\left(\nu x-\frac34\right).
\]
Thus \(h\) decreases up to \(x_*=3/(4\nu)\) and increases afterwards. At that point,
\[
h(x_*)=\frac{64}{27}\nu^3.
\]
Consequently every nonzero profile satisfying the stated hypotheses obeys
\[
\boxed{
E\ge \frac{8}{3^{3/2}C_{\rm CZ}^2C_{\rm S}^3}\,\nu^{3/2}
}
\qquad\text{equivalently}\qquad
\boxed{
E^2\ge \frac{64}{27C_{\rm CZ}^4C_{\rm S}^6}\,\nu^3.
} \tag{3}
\]
The least-enstrophy ratio in this estimate is \(D/E=3/(4\nu)\). Profiles with a different dissipation-to-enstrophy ratio require a larger \(E\).

## Research use

This gives a quantitative necessary threshold that can be compared against any future rigorous upper bound extracted from the profile certificate. An upper bound below (3) would contradict the existence of a nonzero profile, provided the Riesz representation and enstrophy identity hypotheses are verified. The constants are deliberately left as the standard \(L^3\) Calderón–Zygmund and Sobolev constants; no optimized numerical value is claimed.

## Hypotheses that must not be hidden

1. The period-averaged enstrophy identity must be justified, for example by the radial-cutoff closure under explicit tail bounds.
2. \(\nabla U\) must be the Riesz-transform image of \(\Omega\); any harmonic remainder must be shown to vanish in the actual profile class.
3. The profile must have \(\Omega,\nabla\Omega\in L^2\) over the period so the interpolation and time integrals are finite.
4. This estimate is a necessary condition only. It does not prove profile existence, verify the external numerical certificate, or establish finite-time blow-up.
