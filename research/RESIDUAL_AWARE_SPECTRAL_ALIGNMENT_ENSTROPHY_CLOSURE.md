# Residual-aware spectral-alignment temporal enstrophy closure

**Date:** 2026-12-05
**Status:** exact necessary inequality for smooth approximate vorticity profiles; not a profile-existence or blow-up theorem.

**Combines:** the residual-aware temporal enstrophy identity and the cap-free spectral-alignment estimate already in this repository.

## 1. Definitions

Let \(W(s,y)\) be divergence-free, \(S=(\nabla W+\nabla W^\top)/2\), and \(\Omega=\nabla\times W\). Let
\[
\lambda_1(s,y)\ge\lambda_2(s,y)\ge\lambda_3(s,y)
\]
be the eigenvalues of the symmetric trace-free strain \(S\). Define the pointwise alignment defect
\[
d(s,y)=\lambda_1|\Omega|^2-\Omega\cdot S\Omega\ge0.
\]
For each similarity time \(s\), set
\[
\begin{aligned}
B(s)&=\int_{\mathbb R^3}|\Omega|^2\,dy,&
A(s)&=\int_{\mathbb R^3}|\nabla\Omega|^2\,dy,\\
D(s)&=\int_{\mathbb R^3}d\,dy,&
C(s)&=\int_{\mathbb R^3}|S\Omega|^2\,dy,\\
D_-(s)&=\int_{\mathbb R^3}(-\lambda_3)d\,dy,&
I(s)&=\int_{\mathbb R^3}\lambda_1^2|\Omega|^2\,dy.
\end{aligned}
\]
Here \(D,D_-\ge0\) because \(S\) is trace-free and \(\lambda_3\le0\).

Let \(\mathcal R\) be the residual in the approximate velocity equation, and define
\[
\rho(s)=\langle\nabla\times\mathcal R,\Omega\rangle.
\]
With
\[
X(s)=\sqrt{B(s)},\qquad Y(s)=\sqrt{A(s)},\qquad
\varepsilon_c(s)=\|\nabla\times\mathcal R\|_2,\qquad
\varepsilon_P(s)=\|\mathbb P\mathcal R\|_2,
\]
the two dual estimates give
\[
|\rho(s)|\le\eta(s):=\min\{X(s)\varepsilon_c(s),Y(s)\varepsilon_P(s)\}.
\]
The second estimate uses \(\nabla\cdot\Omega=0\), so
\(\|\nabla\times\Omega\|_2=\|\nabla\Omega\|_2\).

Finally define
\[
F(s)=\nu A(s)+\frac14B(s)+\frac12B'(s).
\]
The residual-aware enstrophy identity is
\[
\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy=F(s)-\rho(s).
\]

## 2. Main theorem: local-in-time residual-aware alignment closure

Assume the integrations by parts and all displayed spatial integrals are justified. At every \(s\) with \(B(s)>0\),
\[
\boxed{
\big(F(s)+D(s)-\eta(s)\big)_+^2
\le B(s)\big(C(s)+D_-(s)\big).
}
\]
Equivalently, every approximate profile must satisfy the residual floor
\[
\boxed{
\eta(s)\ge
\left[F(s)+D(s)-\sqrt{B(s)(C(s)+D_-(s))}\right]_+.
}
\]
Thus, if a numerical or analytic candidate certifies a residual upper bound smaller than this floor at any time, the candidate is incompatible with the stated profile identities and strain geometry.

### Proof

Write
\[
T(s)=\int\Omega\cdot S\Omega\,dy.
\]
By the enstrophy identity, \(T=F-\rho\). By definition of the alignment defect,
\[
\int\lambda_1|\Omega|^2\,dy=T+D=F+D-\rho.
\]
Since \(|\rho|\le\eta\) and the left side is nonnegative,
\[
K(s):=\int\lambda_1|\Omega|^2\,dy
\ge (F+D-\eta)_+.
\]
Cauchy–Schwarz gives
\[
K(s)^2\le
\left(\int\lambda_1^2|\Omega|^2\,dy\right)
\left(\int|\Omega|^2\,dy\right)=I(s)B(s).
\]

It remains to bound \(I(s)\) from above. Diagonalize \(S\) at a point and write \(\Omega=(\omega_1,\omega_2,\omega_3)\) in the eigenbasis. Since \(\lambda_1+\lambda_2+\lambda_3=0\),
\[
\begin{aligned}
\lambda_1^2|\Omega|^2-|S\Omega|^2
={}&(\lambda_1-\lambda_2)(-\lambda_3)\omega_2^2\\
&+(\lambda_1-\lambda_3)(-\lambda_2)\omega_3^2\\
\le{}&(-\lambda_3)d.
\end{aligned}
\]
The inequality uses \(-\lambda_2\le-\lambda_3\); the \(\omega_1\) term vanishes. Integrating yields
\[
I(s)\le C(s)+D_-(s).
\]
Combining the lower and upper bounds proves the theorem and the residual-floor formulation.

The coefficient \(-\lambda_3\) is sharp as a uniform trace-free spectral bound. For \(S=\operatorname{diag}(2,0,-2)\) and \(\Omega=e_2\), one has \(d=2\), \(|S\Omega|^2=0\), and \(\lambda_1^2|\Omega|^2=4=(-\lambda_3)d\). The older coefficient \(2\lambda_1\) would give the looser value 8 in this example.

## 3. Integrated and cap-free alternatives

For any finite similarity-time interval \(J\), define
\[
Q_J=\int_J\frac{(F+D-\eta)_+^2}{B}\,ds,
\]
with the usual limiting convention on any zero-enstrophy slice. The local theorem gives
\[
\boxed{Q_J\le C_J+(D_-)_J,}
\]
where \(C_J=\int_J C(s)\,ds\) and \((D_-)_J=\int_JD_-(s)\,ds\).

There is a second, independent upper bound. Define
\[
E_J=\int_J\int_{\mathbb R^3}
\frac{d(s,y)^2}{|\Omega(s,y)|^2}\,dy\,ds,
\]
taking the integrand to be zero where \(\Omega=0\). The cap-free spectral-alignment estimate gives
\[
\boxed{
Q_J\le
\left(\sqrt{C_J+E_J}+\sqrt{E_J}\right)^2.
}
\]
Consequently the strongest of these two available certificates is
\[
\boxed{
Q_J\le
\min\left\{
C_J+(D_-)_J,\,
\left(\sqrt{C_J+E_J}+\sqrt{E_J}\right)^2
\right\}.
}
\]
The first upper bound avoids division by small vorticity; the second avoids a pointwise strain cap. A certificate should evaluate both when the required enclosures are available.

## 4. Sobolev closure

The \(q=2\) Sobolev estimate from the residual-aware temporal enstrophy closure is
\[
I(s)\le C_S^3 X(s)Y(s)^3,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
Combining it with the new lower bound gives
\[
\boxed{
\int_J X(s)Y(s)^3\,ds
\ge \frac{3\sqrt3\,\pi^2}{4}\,Q_J.
}
\]
The alignment defect \(D(s)\) strengthens the previous residual-only numerator \(F(s)-\eta(s)\) to \(F(s)+D(s)-\eta(s)\). Since \(D\ge0\), the new lower bound is never weaker.

## 5. Certificate use

For each time slice of a candidate approximate profile, enclose
\[
B,\ A,\ B',\ F,\ D,\ D_-,\ C,\ \eta.
\]
Then compute the residual floor
\[
\eta_{\min}=[F+D-\sqrt{B(C+D_-)}]_+.
\]
If a rigorous upper enclosure for the actual residual penalty \(\eta\) lies below a rigorous lower enclosure for \(\eta_{\min}\), reject the candidate. Otherwise, retain it and test the integrated cap-free and Sobolev closures as independent checks.

This gives a local-in-time diagnostic, rather than only a period-averaged test. It also distinguishes three causes of incompatibility: insufficient residual, excessive alignment defect, or insufficient spectral capacity \(C+D_-\).

## 6. Scope and limitations

1. The result is conditional on the approximate vorticity equation, residual dual bounds, divergence-free decay, and the stated integrations by parts.
2. It is a necessary condition, not a sufficient condition for an approximate profile to solve Navier–Stokes.
3. It does not construct the Alpöge–Buckmaster DSS profile or reproduce their unavailable numerical certificate.
4. It does not transfer profile estimates to the localized nonlinear solution without a separate stability argument.
5. It does not prove finite-time blowup.

**Research value:** the result couples the equation residual, the nonnegative strain–vorticity misalignment, and a cap-free spectral upper bound in one falsifiable certificate. It is directly suitable for interval-enclosure checks of approximate DSS profiles.
