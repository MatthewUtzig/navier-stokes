# Monotone saturating radial weight: positive transport and swirl signs, with a strain-integrability gate

Date: 2026-12-06 UTC
Status: conditional weighted identity and Hardy bound; not a blow-up or regularity theorem.

## 1. A different noncompact weight

The bounded-\(L=r\phi\) analysis identifies a \(1/r\) tail, but it does not cover weights for which \(L\) grows. Consider instead
\[
\phi(r)=\frac{r^2}{1+r^2}.
\]
Then
\[
\phi'(r)=\frac{2r}{(1+r^2)^2}\geq0,
\qquad
\phi+r\phi'
=\frac{r^2(3+r^2)}{(1+r^2)^2}\geq0.
\]
The weight is smooth, vanishes quadratically at the axis, and tends to one at infinity.

## 2. Transport correction has the favorable sign

Let
\[
A_\phi(t)=\int_{\mathbb R}\int_0^\infty
\phi(r)a(r,z,t)\,r\,dr\,dz.
\]
Using \(\partial_r(ru^r)+\partial_z(ru^z)=0\), integration by parts gives
\[
\int \phi r D_ta
=\frac{d}{dt}A_\phi
-\int a\,r u^r\phi'
=\frac{d}{dt}A_\phi-\int r^2a^2\phi'.
\]
Hence, in the radial-strain equation, the transport correction appears in \(A_\phi'\) as
\[
\int r^2a^2\phi'\geq0.
\]
Unlike a decaying \(1/r\)-type weight, this monotone saturating weight creates no negative radial transport correction.

## 3. Swirl commutator also has the favorable sign

For
\[
Q=-\partial_r(r\xi^2)=-\xi^2-2r\xi\xi_r,
\]
the weighted identity is
\[
\int \phi Q\,r\,dr
=\int(\phi+r\phi')r\xi^2\,dr
-\big[\phi r^2\xi^2\big]_{\text{endpoints}}.
\]
The bulk coefficient is nonnegative.

The weighted swirl observable satisfies
\[
\int_{\mathbb R}\int_0^\infty \phi r\xi^2\,dr\,dz
\leq
\int_{\mathbb R}\int_0^\infty r\xi^2\,dr\,dz
\leq D_r,
\]
where the last inequality is the four-dimensional radial Hardy inequality and
\[
D_r=\int_{\mathbb R}\int_0^\infty r^3|\partial_r\xi|^2\,dr\,dz.
\]

For smooth fields with \(E=\int r^3\xi^2<\infty\) and \(D_r<\infty\), the radial trace estimate
\[
F(R):=\int_{\mathbb R}\xi(R,z)^2\,dz
\leq R^{-3}\left(E+2\sqrt{ED_r}\right)
\]
implies
\[
\phi(R)R^2F(R)\longrightarrow0.
\]
The axis flux also vanishes for smooth axisymmetric fields because \(\phi(r)=O(r^2)\). Thus the whole-ray swirl commutator is nonnegative under these hypotheses.

## 4. Meridional quadratic form

In the pressure-Poisson-recombined equation,
\[
D_ta=
\underbrace{5a^2+6ab+2b^2}_{M}
+Q+2r a_z u^z_r+p_{rr}+p_{zz}+\nu\Delta_5a,
\qquad b=r a_r,
\]
the meridional quadratic form satisfies
\[
M=2\left(b+\frac32a\right)^2+\frac12a^2\geq\frac12a^2.
\]
Combining this with the nonnegative transport correction and nonnegative weighted swirl commutator gives favorable signs for three separate pieces of the weighted balance.

## 5. The decisive remaining gate

The formal weighted identity still requires \(A_\phi(t)\) to be finite and the pressure, mixed-derivative, and diffusion integrations to be justified. The basic kinetic-energy bound controls
\[
\int r^3a^2\,dr\,dz,
\]
but does not by itself imply
\[
\int \phi(r)a(r,z)\,r\,dr\,dz<\infty
\]
over the full \((r,z)\)-plane. Nor does it control the pressure Hessian or the mixed term with a favorable sign.

Therefore this weight solves the **radial sign-design problem**, not the complete PDE estimate. A rigorous next step is to introduce finite \(z\)-localization, derive every resulting \(z\)-transport and pressure boundary term, and determine whether those errors vanish or can be controlled using only scale-compatible quantities.

**Conclusion:** a monotone saturating weight can make both the radial transport correction and the swirl commutator nonnegative, while its swirl observable is controlled by radial derivative energy. The unresolved obstruction shifts to integrability of the weighted strain and control of pressure/mixed terms. No blow-up conclusion follows.
