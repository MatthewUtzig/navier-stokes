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

For a genuinely smooth compactly supported example, define \(\eta(s)=0\) for \(s\leq0\) and \(\eta(s)=e^{-1/s}\) for \(s>0\), and let \(H(s)=\eta(s)/(\eta(s)+\eta(1-s))\). Set
\[
\chi(r)=H(4r-1)\,H(7-8r),\qquad \phi(r)=\chi(r)(1-r)^2.
\]
Then \(\chi\in C_c^\infty((0,\infty))\), \(\chi=1\) on \([1/2,3/4]\), and \(\chi'=0\) there. Hence on this interval
\[
\phi+r\phi'=(1-r)(1-3r)<0.
\]
Choose \(\xi(r)=\exp(-1/((r-1/2)(3/4-r)))\) for \(1/2<r<3/4\), and zero otherwise. This is a nonzero \(C_c^\infty((0,\infty))\) function. Therefore
\[
I_\phi=\int_{1/2}^{3/4}(1-r)(1-3r)r\xi(r)^2\,dr<0.
\]
This gives a smooth compactly supported counterexample, not merely a piecewise-polynomial witness. It proves that the full-radial positivity identity cannot be localized by an arbitrary nonnegative decreasing cutoff without paying for the derivative commutator.

## Consequence for the PDE programme

Any localized radial-strain estimate using this term must do at least one of:
1. choose a weight satisfying \(\phi+r\phi'\geq0\) on the support where the swirl is controlled;
2. retain the negative commutator and dominate it with an independently proved term;
3. exploit a structural relation between \(\xi\), the cutoff, and other terms in the full equation.

No unconditional sign claim is available for generic compact cutoffs. The calculation only isolates one exact term; it does not close the pressure-Hessian, meridional transport, or diffusion estimates.
