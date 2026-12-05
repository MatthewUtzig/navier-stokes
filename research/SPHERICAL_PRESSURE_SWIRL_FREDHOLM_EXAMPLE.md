# Corrected exact pressure solve for the axisymmetric homogeneous swirl family

**Correction to commit 7e7212e / 778f143 (2026-12-05):** the earlier swirl calculation used an incorrect sign in the contraction \(\operatorname{tr}(M_A^2)\). The derivative matrix itself was correct; its off-diagonal products were multiplied with the wrong sign. The exact calculation below supersedes the earlier formula and retracts the claimed nonzero Fredholm projection and degree -3 divergence obstruction.

## 1. Family and derivative matrix

Let
\[
a(y)=r^{-1}A(n),\qquad
A=f(\theta)e_\phi,\qquad
f(\theta)=\sin\theta(1+\alpha\cos\theta).
\]
This is smooth on \(S^2\) and divergence-free. In the orthonormal spherical frame,
\[
M_A=
\begin{pmatrix}
0&0&-f\\
0&0&-f\cot\theta\\
-f&f'&0
\end{pmatrix}.
\]
Hence
\[
\boxed{G_A=\operatorname{tr}(M_A^2)=2f(f-\cot\theta f').}
\]
With \(c=\cos\theta\), this becomes
\[
G_A(c)=-2(1+\alpha c)(3\alpha c^3-2\alpha c+2c^2-1),
\]
or
\[
G_A=2+6\alpha c+(4\alpha^2-4)c^2-10\alpha c^3-6\alpha^2c^4.
\]

## 2. The degree-one Fredholm projection actually vanishes

By axisymmetry, the x- and y-dipole projections vanish. The axial projection is
\[
\begin{aligned}
\int_{S^2}G_A n_z\,dS
&=2\pi\int_{-1}^{1}G_A(c)c\,dc\\
&=2\pi\left(6\alpha\frac{2}{3}-10\alpha\frac{2}{5}\right)=0.
\end{aligned}
\]
Thus this entire family passes the degree-one Fredholm condition for every real \(\alpha\). The earlier claimed value \(-64\pi\alpha/15\) was erroneous and must not be used.

## 3. Explicit pressure coefficient

The pressure equation is
\[
-\Delta q=r^{-4}G_A,\qquad q=r^{-2}Q(c),
\]
so
\[
\left(\frac{d}{dc}\left((1-c^2)\frac{d}{dc}\right)+2\right)Q=-G_A.
\]
A polynomial solution is
\[
\boxed{Q(c)=-c^2-\alpha c^3+\frac{3\alpha}{5}c-\frac{\alpha^2}{3}c^4.}
\]
As expected, the solution remains free up to addition of the degree-one gauge term \(h c\). The exact checker verifies the differential equation coefficient-by-coefficient over rational arithmetic for several rational \(\alpha\).

## 4. Why the proposed degree -3 divergence gate is not independent

For any sufficiently smooth divergence-free leading field \(a\) and pressure satisfying
\[
-\Delta q=\partial_i a_j\,\partial_j a_i,
\]
the forced correction
\[
C_*=(a\cdot\nabla)a+\nabla q-\Delta a
\]
obeys
\[
\begin{aligned}
\nabla\cdot C_*
&=\partial_i a_j\,\partial_j a_i+\Delta q-\Delta(\nabla\cdot a)\\
&=\partial_i a_j\,\partial_j a_i-\partial_i a_j\,\partial_j a_i=0.
\end{aligned}
\]
Therefore the degree -3 divergence condition follows automatically from the leading pressure Poisson equation (provided all differentiations and asymptotic remainders are justified). It is not an independent compatibility gate. A separate obstruction may still arise from periodicity, boundary matching, solvability of the next profile equation, or remainder estimates.

## 5. Research conclusion

The explicit swirl family does not provide a pressure-Fredholm obstruction. It is a useful exact positive control: the l=1 projections cancel, and the angular pressure can be solved explicitly. The key improvement is identifying that the previously proposed second divergence gate is algebraically redundant once the pressure equation is imposed consistently.

This does not construct a full discretely self-similar profile or establish blow-up. The next useful task is to test genuinely independent conditions at the next order: the degree -3 profile equation's non-divergence components, pressure gauge/normalization, and decay/regularity matching.
