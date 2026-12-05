# Quadratic Taylor cancellation for the pressure-gradient kernel

**Status:** exact annular kernel lemma with a conditional C^3 remainder bound. It sharpens the cancellation order available in the near-field pressure-gradient estimate; it does not by itself improve the global decay exponent or prove a profile exists.

## 1. Kernel

For the three-dimensional Newtonian potential
\[
G(x)=\frac{1}{4\pi |x|},
\]
write
\[
K_{ij}=\partial_i\partial_jG
=\frac{3x_ix_j-|x|^2\delta_{ij}}{4\pi |x|^5},
\qquad
H_{ijk}=\partial_kK_{ij}.
\]
For \(x=r\theta\), \(|\theta|=1\),
\[
H_{ijk}(r\theta)
=\frac{r^{-4}}{4\pi}
\left[3(\delta_{ik}\theta_j+\delta_{jk}\theta_i+\delta_{ij}\theta_k)
-15\theta_i\theta_j\theta_k\right].
\tag{1.1}
\]
In particular, \(H_{ijk}(-x)=-H_{ijk}(x)\) and
\[
|H_{ijk}(x)|\le \frac{24}{4\pi}|x|^{-4}
=\frac{6}{\pi}|x|^{-4}.
\tag{1.2}
\]

## 2. Moments through degree two

Let \(A_{a,b}=\{z:a<|z|<b\}\), with \(0<a<b\). The zeroth moment vanishes because \(H\) is odd:
\[
\int_{A_{a,b}}H_{ijk}(z)\,dz=0.
\]
The first moment vanishes by the exact second- and fourth-spherical-moment cancellation already recorded in DSS_PRESSURE_KERNEL_MOMENT_CANCELLATION_EXACT_20261205_GPT62.md:
\[
\int_{A_{a,b}}z_\ell H_{ijk}(z)\,dz=0.
\]
The second moment also vanishes, now immediately by parity: \(z_\ell z_m\) is even and \(H\) is odd, while \(A_{a,b}\) is invariant under \(z\mapsto-z\). Hence
\[
\boxed{
\int_{A_{a,b}}z_\ell z_m H_{ijk}(z)\,dz=0
}
\tag{2.1}
\]
for all indices.

Thus every polynomial of degree at most two is annihilated by this kernel when integrated over a centered spherical annulus.

## 3. Conditional quadratic-subtraction estimate

Let \(f\in C^3(B(x,b))\), and define
\[
M_3=\sup_{y\in B(x,b)}\|D^3f(y)\|_{\mathrm{op}}.
\]
Taylor's theorem gives
\[
f(x-z)=f(x)-Df(x)[z]+\frac12D^2f(x)[z,z]+R_3(x,z),
\qquad
|R_3(x,z)|\le\frac{M_3}{6}|z|^3.
\]
The first three Taylor terms integrate to zero against \(H_{ijk}\) on \(A_{a,b}\), by the moments above. Therefore
\[
\begin{aligned}
\left|\int_{A_{a,b}}H_{ijk}(z)f(x-z)\,dz\right|
&\le\int_a^b
\frac{6}{\pi}r^{-4}\frac{M_3}{6}r^3\,4\pi r^2\,dr\\
&=4M_3\int_a^b r\,dr\\
&=\boxed{2M_3(b^2-a^2)}.
\end{aligned}
\tag{3.1}
\]
The constant is componentwise and follows directly from (1.2).

## 4. Interpretation for Navier–Stokes pressure

For \(-\Delta p=\partial_i\partial_j(u_i u_j)\), the off-origin pressure-gradient kernel is precisely of the form \(H_{ijk}\). On any centered annular part of the convolution, the constant, affine, and quadratic Taylor jets of \(u_i u_j\) can all be subtracted without changing the integral. If the product has a controlled third derivative on the near-field ball, (3.1) bounds the remaining annular contribution.

This creates a higher-order option for the local pressure-gradient remainder analysis. It is useful only when the required third-derivative control is available with a favorable scale dependence. The bound \(M_3(b^2-a^2)\) can grow with the annulus radius; it must not be called an improved far-field decay estimate without inserting and proving the actual profile derivative bounds.

The distributional contact term at the origin is not included in this annular identity. It must be handled separately under the chosen canonical distributional extension. No cancellation is asserted for nonspherical truncations.

## 5. Reproducibility and next obligation

The proof uses only the explicit homogeneous kernel, parity, the previously established first-moment identity, and Taylor's theorem. The next useful PDE step is to insert the actual derivative bounds for \(f=u_i u_j\) from the candidate DSS profile and determine whether (3.1) improves the existing pressure-gradient remainder after summing dyadic annuli.

**Scope:** exact annular cancellation plus a conditional local estimate; not a profile-existence, stability, certificate, or blow-up theorem.
