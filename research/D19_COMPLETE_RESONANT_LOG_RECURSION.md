# Complete triangular inversion of the resonant radial pressure operator

**Date:** 2026-12-05  
**Branch:** D19 pressure-resonance audit  
**Evidence class:** exact algebraic identity with rational regression; not a profile certificate or blow-up result.

## 1. Resonant radial operator

For spherical harmonic degree \(\ell\), set \(a=2\ell+1\) and
\[
L_\ell=\partial_r^2+2r^{-1}\partial_r-\ell(\ell+1)r^{-2}.
\]
At the decaying resonance,
\[
L_\ell(r^{-\ell-1}g(\log r)Y_{\ell m})
=r^{-\ell-3}(g''-a g')Y_{\ell m}.
\]
Thus the complete polynomial-log inversion is the finite-dimensional ODE
\[
g''-a g'=S(z),\qquad z=\log r.
\]

## 2. Exact inverse for an arbitrary polynomial source

Write
\[
S(z)=\sum_{j=0}^{q}s_jz^j,\qquad
g(z)=\sum_{j=0}^{q+1}c_{j+1}z^{j+1},
\]
and put \(h=g'=\sum_{j=0}^{q}b_jz^j\). The coefficient equations for
\(h'-a h=S\) are triangular:
\[
(j+1)b_{j+1}-a b_j=s_j,\qquad b_{q+1}=0.
\]
Backward substitution gives the closed form
\[
\boxed{b_j=-\sum_{m=j}^{q}\frac{m!}{j!\,a^{m-j+1}}s_m,\quad 0\leq j\leq q,}
\]
and hence
\[
\boxed{c_{j+1}=-\frac1{j+1}
\sum_{m=j}^{q}\frac{m!}{j!\,a^{m-j+1}}s_m.}
\]
The additive constant in \(g\) is the homogeneous resonant solution and is fixed by the chosen normalization/boundary condition. This formula determines the unique zero-constant polynomial particular solution.

For a monomial source \(S(z)=s_qz^q\), the full polynomial is
\[
g(z)=-s_q\sum_{j=0}^{q}
\frac{q!}{j!(j+1)a^{q-j+1}}z^{j+1}.
\]
In particular its leading coefficient is \(-s_q/[a(q+1)]\), agreeing with the highest-log calculation, while all lower logarithms are now explicit.

## 3. Poisson sign conventions

If \(L_\ell p=F\) and \(F=a_0r^{-\ell-3}S(\log r)Y_{\ell m}\), use the polynomial above with source coefficients \(a_0s_j\).

If instead \(-L_\ell p=F\), reverse every coefficient. This is not optional: the pressure equation's sign convention must be copied from the actual momentum equation before applying the formula.

## 4. Exact rational verification

The companion checker uses only Python's fractions.Fraction and verifies the full polynomial identity \(g''-ag'=S\) for degrees \(\ell=0,\ldots,12\), source degrees \(q=0,\ldots,12\), and mixed integer source coefficients. It checks every coefficient, not just the leading logarithm. The unittest wrapper repeats the regression and checks the closed-form monomial coefficients.

## 5. Scope and limitations

This closes the algebraic lower-log recursion for a single resonant spherical-harmonic channel. It does **not** show that the actual candidate DSS profile has a nonzero resonant source coefficient, that other stress terms fail to cancel it, or that the profile cannot admit a polyhomogeneous rather than periodic-log expansion. A profile-specific conclusion still requires exact angular/Floquet coefficient extraction and a complete source cancellation audit. No blow-up theorem is claimed.
