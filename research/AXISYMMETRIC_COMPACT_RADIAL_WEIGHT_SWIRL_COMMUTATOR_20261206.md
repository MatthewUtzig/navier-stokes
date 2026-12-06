# Compact radial weights: exact swirl-flux commutator and sign obstruction

Date: 2026-12-06 UTC
Status: exact identity plus explicit smooth compactly supported counterexample to automatic weighted positivity. This is a local estimate obstruction, not a blow-up criterion.

## Identity

Let \(\xi= u^\theta/r\), let \(\phi\in C_c^1((0,\infty))\), and write the swirl-pressure expression
\[
Q(r)=-\xi^2-2r\xi\partial_r\xi=-\partial_r(r\xi^2).
\]
With cylindrical radial measure, integration by parts gives
\[
\begin{aligned}
I_\phi
&=\int_0^\infty \phi(r)Q(r)\,r\,dr\\
&=-\int_0^\infty \phi(r)r\partial_r(r\xi^2)\,dr\\
&=\int_0^\infty \partial_r(\phi(r)r)\,r\xi^2\,dr\\
&=\int_0^\infty (\phi(r)+r\phi'(r))r\xi^2\,dr.
\end{aligned}
\]
There are no boundary terms because \(\phi\) is compactly supported away from the axis and infinity.

Thus a sufficient pointwise condition for nonnegative weighted contribution for every \(\xi\) is
\[
\phi+r\phi'\geq0.
\]
Nonnegativity and monotonicity of \(\phi\) alone are not sufficient.

## Explicit counterexample

Take \(\phi(r)=(1-r)^2\) on \(0<r<1\), extended by zero outside. This is continuous and piecewise smooth (a C1 compactly supported alternative can be obtained by smoothing its outer endpoint without changing the strict sign on a compact subinterval). Its commutator coefficient is
\[
\phi+r\phi'=(1-r)(1-3r),
\]
which is strictly negative on \((1/3,1)\).

Choose the compactly supported polynomial test \(\xi(r)=(r-1/2)^2(3/4-r)^2\) on \([1/2,3/4]\), extended by zero. It is C1; smooth compactly supported approximations preserve the strict negative integral. Then
\[
I_\phi=\int (1-r)(1-3r)r\xi(r)^2\,dr<0.
\]
This proves that the full-radial positivity identity cannot be localized by an arbitrary nonnegative decreasing cutoff without paying for the derivative commutator.

## Consequence for the PDE programme

Any localized radial-strain estimate using this term must do at least one of:
1. choose a weight satisfying \(\phi+r\phi'\geq0\) on the support where the swirl is controlled;
2. retain the negative commutator and dominate it with an independently proved term;
3. exploit a structural relation between \(\xi\), the cutoff, and other terms in the full equation.

No unconditional sign claim is available for generic compact cutoffs. The calculation only isolates one exact term; it does not close the pressure-Hessian, meridional transport, or diffusion estimates.
