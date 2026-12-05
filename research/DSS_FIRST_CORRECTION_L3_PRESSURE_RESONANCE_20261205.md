# First-correction pressure resonance for the axisymmetric leading field U

**Date:** 2026-12-05
**Classification:** exact obstruction to a periodic DSS pressure expansion for one specified stationary leading field; not a general blow-up or regularity theorem.

## 1. Leading field and first velocity correction

Take
\[
U(x)=\frac{e_3}{r}+\frac{zx}{r^3},\qquad r=|x|.
\]
The first projected velocity recurrence is
\[
(\partial_s-1)W_1
=\nu\Delta U-\mathbb P((U\cdot\nabla)U).
\]
Since
\[
\Delta U=2\nabla(z/r^3),\qquad \Delta(z/r^3)=0\quad(r>0),
\]
the viscous term is a pure gradient and \(\mathbb P\Delta U=0\).

Let \(N_{00}=(U\cdot\nabla)U\). Exact differentiation gives the pressure
\[
P_0(x)=\frac{2z^2}{r^4}-\frac1{r^2},
\qquad
\Delta P_0=-\nabla\cdot N_{00}.
\]
Thus the exact solenoidal first correction is
\[
W_1=\mathbb P N_{00}=N_{00}+\nabla P_0.
\]
It is divergence-free, homogeneous of degree \(-3\), and axisymmetric poloidal:
\[
W_1(x)=\frac1{r^6}
\begin{pmatrix}
3x(r^2-4z^2)\\
3y(r^2-4z^2)\\
6z(r^2-2z^2)
\end{pmatrix}.
\]
Equivalently,
\[
(W_1)_r=-\frac{6}{r^3}P_2(\cos\theta),\qquad
(W_1)_\theta=-\frac{3}{r^3}\sin\theta\cos\theta,\qquad
(W_1)_\phi=0.
\]
For periodic similarity time, the first recurrence has a unique periodic solution: its forcing is independent of \(s\), and the homogeneous solution \(e^sH(x)\) is not periodic. Hence this \(W_1\) is not an arbitrary choice of correction.

## 2. Full first pressure source

At the next pressure order, the complete quadratic source is
\[
S_1=\partial_i\partial_j\left(U_i(W_1)_j+(W_1)_iU_j\right).
\]
Put \(\rho^2=x^2+y^2\). Exact rational differentiation gives
\[
S_1(x)=\frac{z}{r^{15}}\left(
78\rho^8+126\rho^6z^2-90\rho^4z^4
-246\rho^2z^6-108z^8
\right).
\]
On the unit sphere, with \(c=\cos\theta=z/r\), this becomes
\[
r^6S_1=78c-186c^3
=-\frac{168}{5}P_1(c)-\frac{372}{5}P_3(c).
\]
In particular, the degree-three zonal harmonic has the exact nonzero coefficient
\[
\boxed{\Pi_{L=3,m=0}S_1=-\frac{372}{5}P_3(\cos\theta).}
\]

## 3. Resonant pressure equation

For the \(k=1\) pressure coefficient, the similarity pressure operator is
\[
\mathcal L_1
=\partial_{\eta\eta}-7\partial_\eta+12+\Delta_{\mathbb S^2},
\qquad \eta=\log r.
\]
Since \(\Delta_{\mathbb S^2}P_3=-12P_3\),
\[
\mathcal L_1(\eta P_3)=-7P_3.
\]
The pressure equation \(\mathcal L_1P_1=-S_1\) therefore requires
\[
\boxed{
P_{1,\mathrm{res}}(\eta,\theta)
=-\frac{372}{35}\,\eta P_3(\cos\theta).
}
\]
This term is secular in similarity time. A harmonic pressure addition can change the \(\eta\)-independent homogeneous component, but cannot remove the nonzero coefficient of \(\eta P_3\).

Thus the specified stationary leading field \(U\), together with the first velocity correction actually forced by its projected momentum equation, cannot be extended to a pressure coefficient periodic in \(\eta\). This conclusion uses the complete \(U\)-\(W_1\) source, not the earlier guessed \(V_1\) correction.

## 4. Exact verification

\`check_dss_first_correction_pressure_resonance.py\` uses rational polynomial/radial-rational arithmetic to verify:
1. \(\Delta U=2\nabla(z/r^3)\) and harmonicity of \(z/r^3\);
2. \(\Delta P_0=-\nabla\cdot N_{00}\) and \(\nabla\cdot W_1=0\);
3. the explicit Cartesian formula for \(W_1\);
4. the complete polynomial numerator of \(S_1\);
5. the Legendre coefficients \(-168/5\) and \(-372/5\);
6. the secular pressure coefficient \(-372/35\).

No floating-point arithmetic is used in these checks.

## 5. Research consequence and limits

This is a decisive rejection of this particular leading field as the beginning of a periodic DSS expansion, even after replacing the incorrect single-mode \(V_1\) correction with the actual first correction. It does not rule out other leading profiles, mixed-mode profiles with different first coefficients, nonperiodic similarity dynamics, or the Alpöge–Buckmaster construction.

The next search should change the leading field or its angular structure. Continuing to adjust higher coefficients around this \(U\) cannot remove the already nonzero \(L=3\) pressure solvability obstruction at the first pressure correction.

No general no-blow-up theorem is proved, and no finite-time singularity is constructed.
