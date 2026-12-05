# Unique far-field DSS tangent and the correct convergence rate

**Status:** Conditional theorem under the uniform first-order tail and pressure-growth hypotheses below. This is not a blow-up theorem.

## 1. Setup and hypotheses

Let \(Z(s,\rho,\theta)=rW(s,r\theta)\), \(\rho=\log r\), be the rescaled profile from the preceding DSS far-field analysis. On compact log-annular cylinders, the exact equation has the form
\[
\left(\partial_s+\frac12\partial_\rho\right)Z
+e^{-2\rho}\mathcal R(s,\rho,\theta)=0,
\qquad
\mathcal R=\mathcal N(Z)+\mathcal G(\Pi)-\nu\mathcal LZ,
\]
where \(\Pi=r^2p\) is the canonically normalized rescaled pressure and \(\mathcal L\) is a second-order spatial operator with smooth bounded coefficients on compact cylinders.

Assume:

1. **Uniform first-order tail:** on every compact angular/log-annular cylinder, \(Z\), \(\partial_\rho Z\), and \(\nabla_{S^2}Z\) are uniformly bounded for all sufficiently large \(s,\rho\).
2. **Subexponential remainder control:** for some finite \(m\ge0\), and each compact \(I\Subset\mathbb R\),
   \[
   \|\mathcal R(s,\xi+s/2,\cdot)\|_{W^{-2}(I\times S^2)}
   \le C_I(1+s)^m,\qquad s\ge s_0.
   \]
   Here \(W^{-2}\) is the dual of \(W^{2,1}_0\) on the three-dimensional cylinder. A sufficient condition is a polynomial-in-\(\rho\) bound on the canonical pressure value \(\Pi\), together with the first-order tail bounds: the nonlinear term is locally bounded, the pressure gradient is a first distributional derivative of \(\Pi\), and the viscous term is a second distributional derivative of bounded \(Z\).
3. **DSS covariance:** for a period \(P>0\) and orthogonal map \(O\),
   \[
   Z(s+P,\rho,\theta)=OZ(s,\rho,O^{-1}\theta).
   \]
4. **Positive shell trace:** let E_int(R) denote the period-integrated energy, L_E := lim E_int(R)/R > 0, and Lambda_tr := L_E/P. This equals the normalized coefficient L_av in the zero-trace theorem because E_av = E_int/P; the preceding positive-trace theorem supplies
   \[
   N(\rho):=\frac1P\int_0^P\int_{S^2}|Z(s,\rho,\theta)|^2\,d\theta\,ds
   \longrightarrow \Lambda_{\rm tr}>0.
   \]

The bounded-pressure case is \(m=0\). Allowing finite \(m\) also covers logarithmic or polynomial growth in the log-radius variable; the exponential factor in the equation still makes the remainder integrable along characteristics.

## 2. Exact characteristic equation and Cauchy limit

Set
\[
\xi=\rho-\frac{s}{2},\qquad
G(s,\xi,\theta)=Z\left(s,\xi+\frac{s}{2},\theta\right).
\]
The chain rule gives
\[
\partial_sG(s,\xi,\theta)
=-e^{-2\xi-s}\mathcal R\left(s,\xi+\frac{s}{2},\theta\right).
\]
For \(\xi\in I\), the remainder hypothesis therefore yields
\[
\|\partial_sG(s,\cdot)\|_{W^{-2}(I\times S^2)}
\le C_I(1+s)^m e^{-s}.
\]
Since
\[
\int_{s_1}^{\infty}(1+s)^m e^{-s}\,ds
\le C_m(1+s_1)^m e^{-s_1},
\]
\(G(s)\) is Cauchy in \(W^{-2}(I\times S^2)\). There is a unique distribution \(F\) such that
\[
\|G(s)-F\|_{W^{-2}(I\times S^2)}
\le C_I(1+s)^m e^{-s}.
\]
The limit is compatible on nested compact intervals, so it defines one \(F(\xi,\theta)\) on \(\mathbb R\times S^2\).

## 3. Uniform convergence and the dimension-three interpolation rate

The first-order tail bounds make \(G(s)\) uniformly Lipschitz in \((\xi,\theta)\) on each compact cylinder. Arzelà–Ascoli gives a uniformly convergent sub-subsequence from every sequence \(s_n\to\infty\). Its uniform limit must equal the unique \(W^{-2}\) limit \(F\). Hence the entire family converges uniformly on compact cylinders; this conclusion does not require a quantitative interpolation estimate.

There is, however, a rate loss when upgrading \(W^{-2}\) convergence to uniform convergence. On a three-dimensional cylinder, if \(f\) is \(K\)-Lipschitz and \(\|f\|_{W^{-2}}\le\delta\), a bump-function test at a point where \(|f|\) is maximal gives
\[
\delta\gtrsim \|f\|_\infty r^2,\qquad
r\asymp \frac{\|f\|_\infty}{K}.
\]
Indeed, a bump of radius \(r\) has \(W^{2,1}\)-norm \(O(r^{3-2})=O(r)\), while its pairing with \(f\) is bounded below by a constant times \(\|f\|_\infty r^3\). Consequently,
\[
\|f\|_\infty
\le C K^{2/3}\delta^{1/3}.
\]
Applying this on a slightly larger compact cylinder gives
\[
\|G(s)-F\|_{L^\infty(I\times S^2)}
\le C_I(1+s)^{m/3}e^{-s/3}.
\]

**Rate distinction:** the \(W^{-2}\) rate is \(O((1+s)^m e^{-s})\); the uniform rate justified by only a Lipschitz bound is \(O((1+s)^{m/3}e^{-s/3})\). In the original variables, on compact characteristic cylinders where \(\rho=\xi+s/2\), these become respectively
\[
O((1+\rho)^m e^{-2\rho})
\quad\text{in }W^{-2},
\qquad
O((1+\rho)^{m/3}e^{-2\rho/3})
\quad\text{in }L^\infty.
\]
Thus one must not transfer the \(W^{-2}\) exponent unchanged to a uniform norm.

## 4. Matching the unique limit to the positive-trace tangent

Fix \(\xi\) and choose \(\rho_n=\xi+nP/2\). For \(s\in[0,P]\), the characteristic coordinate of \(Z(s+nP,\rho_n)\) is
\[
\rho_n-\frac{s+nP}{2}=\xi-\frac{s}{2}.
\]
DSS covariance and orthogonality of \(O\) give
\[
\int_{S^2}|Z(s,\rho_n,\theta)|^2\,d\theta
=
\int_{S^2}|G(s+nP,\xi-s/2,\theta)|^2\,d\theta.
\]
The convergence of \(G\) to \(F\) is uniform for \(\xi-s/2\) in the compact interval \([\xi-P/2,\xi]\), so averaging over \(s\in[0,P]\) and passing to the limit yields
\[
\Lambda_{\rm tr}
=\frac1P\int_0^P\int_{S^2}
|F(\xi-s/2,\theta)|^2\,d\theta\,ds
>0.
\]
This is the positive trace of the unique tangent. It is a period average; it does not assert that the angular energy is pointwise constant in \(\xi\).

The DSS relation also passes to the limit:
\[
F(\xi-P/2,\theta)=OF(\xi,O^{-1}\theta).
\]
In particular, the angular energy of \(F\) is \(P/2\)-periodic.

## 5. Consequence and next mathematical obligation

Under the stated tail and pressure-growth hypotheses, the far-field characteristic tangent is unique (after fixing the DSS phase and rotation convention), rather than merely subsequential. Its \(W^{-2}\) convergence rate is explicit, and the uniform rate is dimensionally weaker by a cube root. The positive-trace theorem ensures that this unique tangent is nonzero.

This does not construct a Navier–Stokes profile or prove blow-up. The next step is to use the first nonvanishing \(e^{-2\rho}\) correction, including its pressure component, to derive a solvability condition for the nonzero toroidal and radial/poloidal modes identified in the tangent-mode classification.

## 6. Verification scope

The accompanying exact-rational checker tests the characteristic-coordinate identities, exponential tail integration bounds in a dyadic model, the dimension-three cube-root rate scaling, and the DSS phase-matching algebra. It is a regression check, not a formal proof of the PDE remainder bound, Arzelà–Ascoli, or the bump-function interpolation lemma.
