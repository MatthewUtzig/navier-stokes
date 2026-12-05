# D19 resonant pressure coefficient as a stress multipole

**Date:** 2026-12-05

**Classification:** exact identity for homogeneous divergence-free coefficient fields, plus an exact model-pair evaluation. This gives a gradient-free representation of the first D19 mean pressure resonance. It does not evaluate the actual Alpöge–Buckmaster profile coefficients or establish blow-up.

## 1. Stress-multipole identity

Let (U,V\in C^\infty(\mathbb R^3\setminus\{0\};\mathbb C^3)) be divergence-free and homogeneous:
\[
U(r\omega)=r^{-\lambda_1}F(\omega),\qquad
V(r\omega)=r^{-\lambda_2}G(\omega).
\]
Let (H_L(x)=r^L Y_L(\omega)) be a (possibly complex) harmonic homogeneous polynomial of degree (L\), and assume
\[
\lambda_1+\lambda_2=L+1.
\]
Set
\[
S_{UV}=\partial_iU_j\,\partial_jV_i+
       \partial_iV_j\,\partial_jU_i,
\qquad
T_{ij}=U_jV_i+V_jU_i.
\]
Using \(\nabla\cdot U=\nabla\cdot V=0\), direct differentiation gives
\[
S_{UV}=\partial_i\partial_jT_{ij}.
\tag{1}
\]

For an annulus \(A_{r_0,r_1}=\{r_0<|x|<r_1\}\), integrate (1) twice by parts:
\[
\int_A\overline{H_L}S_{UV}\,dx
=\int_A T_{ij}\,\partial_i\partial_j\overline{H_L}\,dx
+\int_{\partial A}\left(
\overline{H_L}\,\partial_jT_{ij}n_i
-\partial_i\overline{H_L}\,T_{ij}n_j
\right)dS.
\]
Each spherical boundary term is independent of its radius: \(H_L\) has degree \(L\), \(T\) has degree \(-(L+1)\), and the surface measure contributes degree 2. The outer and inner boundary terms therefore cancel. The remaining volume integrand is homogeneous of degree \(-3\), so its radial integral is logarithmic:
\[
\boxed{
\int_{A_{r_0,r_1}}\overline{H_L}S_{UV}\,dx
=\log(r_1/r_0)\,
\mathcal M_L(F,G),
}
\]
where
\[
\boxed{
\mathcal M_L(F,G)=
\int_{S^2}(F_jG_i+G_jF_i)
\,\partial_i\partial_j\overline{H_L}(\omega)\,d\omega.
}
\tag{2}
\]
Thus the resonant pressure coefficient can be computed from the profile coefficient values and a fixed Hessian, without differentiating the profile coefficients.

## 2. Log-periodic Fourier extension and the D19 order-19 block

For a logarithmic-radius Fourier mode, let \(\xi_n=4\pi n/S\) and write
\[
U_{a,n}=r^{-\lambda_a+i\xi_n}F_{a,n}(\omega),
\qquad
U_{b,-n}=r^{-\lambda_b-i\xi_n}F_{b,-n}(\omega).
\]
The imaginary homogeneities cancel in their product, so (2) applies whenever
\[
a+b=19,\qquad
\lambda_a=1+2a,\qquad
\lambda_b=1+2b,\qquad
L=39.
\]
For the complete quadratic source, use the ordered-pair identity
\[
\partial_iU_j\,\partial_jV_i=\partial_i\partial_j(U_jV_i)
\]
for each divergence-free pair. The full zero-frequency coefficient is therefore the ordered sum
\[
\mathcal R_{39,38}^{(0)}=\sum_{a+b=19}\sum_{n_1+n_2=0}\int_{S^2}
F_{a,n_1,j}F_{b,n_2,i}\,\partial_i\partial_j\overline{H_{39,38}}\,d\omega,
\]
over all D19-allowed angular modes. This ordered sum counts each term of
\(\partial_iW_j\,\partial_jW_i\) exactly once. Equivalently, group distinct modes into unordered pairs and use the symmetrized identity (2) once per pair; do not sum (2) over all ordered pairs.

The D19/screw selection rules remain
\[
m_i=19j_i,\qquad n_i\equiv j_i\pmod2,
\qquad j_1+j_2=2,\qquad n_1+n_2=0.
\]
Equation (2) does not remove possible cancellation between different profile coefficient pairs. It gives an exact, lower-derivative way to compute the complete sum once the coefficients are available.

## 3. Exact evaluation for the first allowed model pair

Use the divergence-free poloidal modes
\[
U_1=r^{-19}\left(Y_{19,19}e_r-\frac{17}{380}\nabla_{S^2}Y_{19,19}\right),
\quad Y_{19,19}=\sin^{19}\theta\,e^{i19\phi},
\]
\[
U_2=r^{-21}\left(Y_{20,19}e_r-\frac{19}{420}\nabla_{S^2}Y_{20,19}\right),
\quad Y_{20,19}=\cos\theta\sin^{19}\theta\,e^{i19\phi}.
\]
The target solid harmonic is
\[
H_{39,38}=r^{39}\cos\theta\sin^{38}\theta\,e^{i38\phi}
=z(x+iy)^{38}.
\]
For the projection use its complex conjugate in (2). The exact stress-Hessian angular integrand, after suppressing the cancelling azimuthal phases, is
\[
\sin^{72}\theta\left(
-\frac{361}{700}
+\frac{69844}{525}\cos^2\theta
-\frac{707807}{300}\cos^4\theta
+\frac{73112}{7}\cos^6\theta
\right).
\]
Its unnormalized polar integral is
\[
J=\frac{60474625179628676606590976}
        {550302524703764553262917375}>0.
\]
The polar norm of the unnormalized target harmonic is
\[
N=\int_{-1}^{1}c^2(1-c^2)^{38}\,dc.
\]
Exact rational integration gives
\[
\boxed{J/N=6403/210.}
\]
Thus the stress-multipole formula independently recovers the same nonzero coefficient as the gradient-contraction calculation.

## 4. Pressure logarithm

For a degree-\(L\) spherical harmonic,
\[
\Delta(r^\alpha Y_L)
=[\alpha(\alpha+1)-L(L+1)]r^{\alpha-2}Y_L.
\]
Differentiating in \(\alpha\) at \(\alpha=-L-1\) gives
\[
-\Delta(r^{-L-1}\log r\,Y_L)
=(2L+1)r^{-L-3}Y_L.
\]
Therefore, under the convention \(-\Delta p=S\), a source coefficient \(C r^{-L-3}Y_L\) produces the resonant pressure term
\[
p_{\rm res}=\frac{C}{2L+1}r^{-L-1}\log r\,Y_L.
\]
For this model pair, \(L=39\), \(C=6403/210\), and the unnormalized pressure-log coefficient is
\[
\boxed{6403/16590.}
\]

## 5. Reproducibility and limitations

Run:
\[
\texttt{python3 -B -W error research/check\_dss\_d19\_pressure\_stress\_multipole.py}
\]
The separate exact-rational stress-Hessian checker reuses the existing polynomial arithmetic helpers but uses a different contraction identity from the gradient-matrix calculation. It verifies that the target Hessian is trace-free, integrates the stress polynomial with beta moments, and recovers \(C=6403/210\) and \(C/79=6403/16590\).

This is a separate mathematical representation of one model-pair coefficient. It does **not** show that the exact profile has these mode amplitudes, nor that the complete order-19 sum is nonzero. The missing certificate coefficients and all other allowed mode pairs remain essential. No blow-up conclusion follows from this identity alone.
