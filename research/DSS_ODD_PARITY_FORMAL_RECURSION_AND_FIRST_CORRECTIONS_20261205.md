# All-order odd-parity DSS recurrence and first exact corrections

**Date:** 2026-12-05
**Classification:** formal coefficient-solvability theorem plus exact-rational low-order benchmark; not a profile-existence or blow-up theorem.

## 1. Setting and relation to the existing recurrence

Use the backward similarity profile equation, normalized to viscosity \(\nu=1\),
\[
\partial_s W+\frac12(y\cdot\nabla W+W)-\Delta W
 +(W\cdot\nabla)W+\nabla P=0,\qquad \nabla\cdot W=0.
\]
For the exterior DSS expansion, set \(r=|y|\), \(\theta=y/r\), and
\(\eta=\log r-s/2\), and write
\[
W\sim\sum_{k\ge0}r^{-1-2k}F_k(\eta,\theta),\qquad
P\sim\sum_{k\ge0}r^{-2-2k}G_k(\eta,\theta).
\]
The coefficient operators and complete recurrence are those in
DSS_PROFILE_RECURRENCE_AND_PRESSURE_RESONANCE_SOLVABILITY_20261205.md:
\[
\mathcal L_k=\partial_{\eta\eta}-(3+4k)\partial_\eta
 +(2+6k+4k^2)+\Delta_{\mathbb S^2},
\qquad \mathcal L_kG_k=-\mathcal S_k,
\]
\[
-(k+1)F_{k+1}
=\mathcal A_kF_k-\sum_{a+b=k}\mathcal N_{a,b}-\mathcal G_kG_k.
\]
The nonlinear source is the complete ordered-pair sum, not a selected cross term.

The improvement below is a coefficient-level result for the untwisted periodic-\(\eta\) problem. It strengthens the parity observation in DSS_ODD_PARITY_PRESSURE_RESONANCE_FREE_CLASS_20261205.md by proving invertibility of the entire pressure operator on the even subspace, not merely vanishing of its resonant projection.

## 2. All-order pressure invertibility in the odd class

Assume every velocity coefficient is inversion-odd:
\[
F_k(\eta,-\theta)=-F_k(\eta,\theta).
\]
Equivalently, each physical homogeneous coefficient \(W_k\) satisfies
\(W_k(-y)=-W_k(y)\). Then every product
\((W_a)_i(W_b)_j\) is even, and two spatial derivatives preserve parity.
Consequently the complete pressure source \(\mathcal S_k\) is even for every
\(\eta\), not merely after period averaging.

Expand an even pressure coefficient in even spherical harmonics and periodic
Fourier modes. For period \(P_\eta\), let
\(\omega_n=2\pi n/P_\eta\). On \(e^{i\omega_n\eta}Y_{\ell m}(\theta)\),
\[
\mathcal L_k\ \longmapsto\
\sigma_{k,\ell,n}
=-\omega_n^2-i(4k+3)\omega_n
 +(2k+1)(2k+2)-\ell(\ell+1).
\]
For \(n=0\), the only nonnegative degree at which the real eigenvalue
vanishes is \(\ell=2k+1\), which is odd and therefore absent from the even
subspace. For \(n\ne0\), the imaginary part is nonzero. Thus
\(\mathcal L_k\) is invertible on even, \(P_\eta\)-periodic scalar fields.

There is also an explicit spectral gap. For even \(\ell\),
\[
|(2k+1)(2k+2)-\ell(\ell+1)|\ge 4k+2
\quad(n=0),
\]
while for \(n\ne0\),
\[
|\operatorname{Im}\sigma_{k,\ell,n}|
\ge (4k+3)\frac{2\pi}{P_\eta}.
\]
Hence, in the normalized \(L^2\) Fourier/spherical-harmonic basis,
\[
\|\mathcal L_k^{-1}\|_{L^2_{\rm even}\to L^2_{\rm even}}
\le \frac1{\gamma_k(P_\eta)},\qquad
\gamma_k(P_\eta)=
\min\left\{4k+2,(4k+3)\frac{2\pi}{P_\eta}\right\}.
\]
## 3. Formal all-order closure theorem

**Theorem (odd periodic coefficient recursion).** Suppose the leading coefficient
\(F_0\) is smooth, periodic in \(\eta\), inversion-odd, and satisfies the
leading coefficient divergence constraint. Suppose the coefficients through
order \(k\) have been constructed, are smooth and periodic, are inversion-odd,
and satisfy their coefficientwise divergence constraints. Then:

1. The complete pressure source \(\mathcal S_k\) is even.
2. The even periodic pressure equation \(\mathcal L_kG_k=-\mathcal S_k\)
   has a unique even periodic solution, with the inverse bound above.
3. The full velocity recurrence uniquely defines \(F_{k+1}\), and this
   coefficient is inversion-odd.
4. Taking the divergence of the coefficientwise momentum equation and using
   the pressure Poisson equation gives the next divergence constraint.

Indeed, \(\mathcal A_k\) preserves vector inversion parity, each
\(\mathcal N_{a,b}\) is odd when both inputs are odd, and
\(\mathcal G_kG_k\) is odd when \(G_k\) is even. Division by \(k+1\) is
harmless. Induction therefore constructs a formal odd velocity hierarchy and
even pressure hierarchy to every coefficient order, with no pressure
logarithm forced by the \(2k+1\) resonance.

For a nontrivial relative-periodic rotation, the parity argument still removes
the odd resonant source because proper rotations commute with inversion.
The quantitative inverse bound stated here is only for the untwisted periodic
operator; a twisted resolvent estimate must include its Floquet phases and is
not claimed here.

This theorem is about formal coefficient solvability. It does not show that
the series converges, that the coefficients obey a summable remainder bound,
or that a global DSS profile exists.

## 4. Explicit axisymmetric benchmark: first two corrections

Let \(c=\cos\theta\), let \(P_\ell\) denote the Legendre polynomial, and set
\[
U_2(x)=\frac1{r^4}
\begin{pmatrix}
x(2z^2-r^2)/2\\
y(2z^2-r^2)/2\\
z^3
\end{pmatrix}.
\]
Then
\[
(U_2)_r=r^{-1}P_2(c),\qquad
(U_2)_\theta=\frac1{6r}\partial_\theta P_2(c),\qquad
(U_2)_\phi=0.
\]
It is divergence-free, homogeneous of degree \(-1\), and inversion-odd.

For the stationary expansion, define
\[
\mathfrak F_0=(U_2\cdot\nabla)U_2-\Delta U_2,\qquad
\Delta q_0=-\nabla\cdot\mathfrak F_0,\qquad
W_1=\mathfrak F_0+\nabla q_0.
\]
The exact pressure and first velocity correction are
\[
q_0=r^{-2}\left(
-\frac1{60}P_0(c)+\frac1{42}P_2(c)+\frac8{105}P_4(c)\right),
\]
\[
(W_1)_r=-\frac{50c^4-147c^2+39}{12r^3},\qquad
(W_1)_\theta=\frac{c\sin\theta(39-10c^2)}{12r^3},\qquad
(W_1)_\phi=0.
\]
The pressure contains only even degrees \(0,2,4\); in particular its
degree-one resonant component is exactly zero.
At the next order, set
\[
\mathfrak F_1=(U_2\cdot\nabla)W_1+(W_1\cdot\nabla)U_2-\Delta W_1,
\qquad
\Delta q_1=-\nabla\cdot\mathfrak F_1,\qquad
W_2=\frac12(\mathfrak F_1+\nabla q_1).
\]
The exact second pressure and velocity corrections are
\[
q_1=r^{-4}\left(
-\frac{297}{280}P_0(c)-\frac{113}{42}P_2(c)
+\frac{904}{385}P_4(c)-\frac{32}{231}P_6(c)\right),
\]
\[
(W_2)_r=
\frac{476c^6-2655c^4+2445c^2-352}{24r^5},
\]
\[
(W_2)_\theta=
\frac{c\sin\theta(68c^4-463c^2+352)}{8r^5},
\qquad (W_2)_\phi=0.
\]
The pressure contains only even degrees \(0,2,4,6\); its degree-three
resonant component is exactly zero. The formulas are stationary,
homogeneous of degrees \(-2,-3,-4,-5\) for \(q_0,W_1,q_1,W_2\),
respectively, and have the parity predicted by the theorem.

The displayed coefficients use \(\nu=1\). With leading coefficient
\(W_0^{(\nu)}=\nu U_2\), the corresponding viscosity-\(\nu\) family is
\(W_k^{(\nu)}=\nu^{k+1}W_k^{(1)}\) and
\(q_k^{(\nu)}=\nu^{k+2}q_k^{(1)}\).

The benchmark is deliberately axisymmetric without swirl. Global regularity
for that class means this seed cannot itself yield a smooth-data blow-up
solution. Its role is to provide an exact algebraic test of the recurrence and
pressure normalization, not to suggest that an axisymmetric no-swirl
singularity exists.
## 5. A non-axisymmetric 19-fold parity-compatible seed

The all-order theorem also applies to non-axisymmetric data. Define
\[
\Phi_{19}(x,y)=\operatorname{Re}(x+iy)^{19}
=\sum_{j=0}^{9}(-1)^j\binom{19}{2j}x^{19-2j}y^{2j},
\]
\[
A_{19}(x)=\frac{\Phi_{19}(x,y)}{r^{20}}(x,y,z),\qquad
V_{19}=\nabla\times A_{19}.
\]
The scalar \(\Phi_{19}\) is invariant under rotation by \(2\pi/19\).
The vector potential is degree zero and rotation-covariant, so \(V_{19}\)
is a \(C_{19}\)-invariant, divergence-free vector field homogeneous of
degree \(-1\). Since \(\Phi_{19}\) and the position vector are both odd,
\(A_{19}\) is even and its curl \(V_{19}\) is odd. Also
\(x\cdot V_{19}=0\), so it is a toroidal (tangential) field whose angular part is surface-divergence-free.

Consequently
\[
U_\epsilon=U_2+\epsilon V_{19},\qquad \epsilon\ne0,
\]
is a non-axisymmetric, \(C_{19}\)-invariant, divergence-free,
inversion-odd homogeneous degree-\(-1\) seed with both poloidal and toroidal
parts. The formal odd recurrence theorem applies to this seed. It is a
symmetry-compatible test seed, not the Alpöge–Buckmaster profile: no
spiral-profile match, first correction for \(U_\epsilon\), convergence, or
blow-up claim is made.

## 6. Exact verification and remaining obligations

The companion checker
research/check_dss_odd_parity_first_two_corrections.py uses only the Python
standard library and exact rational polynomial/radial-rational arithmetic.
It verifies:

- divergence-free, homogeneity, and inversion parity of \(U_2\);
- the exact Poisson equation for \(q_0\) and the identity defining \(W_1\);
- divergence-free \(W_1\);
- the exact Poisson equation for \(q_1\) and the identity defining \(W_2\);
- divergence-free \(W_2\), and the claimed homogeneity/parity of all displayed
  coefficients;
- divergence-free, tangential, odd, degree-\(-1\) structure of \(V_{19}\).

The all-order theorem is proved analytically by the Fourier/spherical-harmonic
argument above; the finite checker does not prove an infinite-order statement.

Next work should compute the first correction for the mixed seed
\(U_\epsilon\), retain every angular coupling in the full quadratic pressure
source, and test whether the resulting coefficient growth permits a convergent
or validated asymptotic construction. Any match to the paper's relative-DSS
profile must include its actual rotation and Floquet boundary condition.

**Scope:** this removes the odd pressure-resonance obstruction in a formal
coefficient class and supplies two exact low-order corrections. It does not
establish an exact DSS profile, smooth finite-energy initial data, finite-time
blow-up, or a solution of the Clay problem.
