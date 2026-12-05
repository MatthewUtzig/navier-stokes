# Momentum-parity obstruction for the prescribed U + sum a_k V_k DSS tail

**Date:** 2026-12-05
**Classification:** exact no-go result for a particular homogeneous-tail ansatz; not a general regularity or blow-up theorem.

## 1. Setup

Use
\[
U(x)=\frac{e_3}{r}+\frac{z x}{r^3},\qquad
g_k(x)=\frac{\operatorname{Re}(x+iy)^{2k}}{r^{4k}},\qquad
V_k=e_2\times\nabla g_k.
\]
Then \(U\) is divergence-free, homogeneous of degree \(-1\), and inversion-even, while each \(V_k\) is divergence-free, homogeneous of degree \(-1-2k\), and inversion-odd.

Consider the prescribed stationary formal tail
\[
W(x)=U(x)+\sum_{k\ge1}a_kV_k(x).
\]
The backward similarity momentum equation is
\[
\partial_sW+\frac12(y\cdot\nabla W+W)
=\nu\Delta W-(W\cdot\nabla)W-\nabla P.
\]

The cross convection \(C_k\) has radial degree \(-3-2k\), the same as \(\Delta V_k\) and the similarity-dilation term applied to the next coefficient \(W_{k+1}\). Under the prescribed tail, both \(V_k\) and \(W_{k+1}=a_{k+1}V_{k+1}\) are odd, so these linear terms are odd. The cross convection
\[
C_k=(U\cdot\nabla)(a_kV_k)+(a_kV_k\cdot\nabla)U
\]
is even: \(U\) is even, \(V_k\) is odd, and one spatial derivative reverses parity. Its pressure source is odd, so the corresponding pressure gradient is even.

Every subleading-subleading convective cross term
\[
(V_i\cdot\nabla)V_j+(V_j\cdot\nabla)V_i,\qquad i+j=k,
\]
is odd. Its pressure gradient is also odd. Hence none of these terms can cancel the even \(C_k\) component in the momentum equation.

The only way pressure can cancel the even cross convection is if \(C_k\) itself is a gradient. A necessary condition is therefore
\[
\nabla\times C_k=0.
\]

## 2. Exact first-order obstruction

For \(k=1\), direct exact differentiation gives
\[
(\nabla\times C_1)_x
=\frac{6a_1xyz}{r^{13}}\left(
-9z^4-66y^2z^2-57y^4
+30x^2z^2-18x^2y^2+39x^4
\right).
\]
At \((x,y,z)=(1,1,1)\), \(r=\sqrt3\), so
\[
\boxed{
(\nabla\times C_1)_x(1,1,1)
=-\frac{2a_1}{3\sqrt3}.
}
\]
This is nonzero whenever \(a_1\ne0\). Thus \(C_1\) is not a gradient and no scalar pressure can cancel it.

Since the linear similarity/diffusion contribution at this order is inversion-odd, while \(C_1+\nabla P_1\) is inversion-even, the two parity sectors must vanish separately. The even sector cannot vanish for \(a_1\ne0\).

**Conclusion:** the two-mode tail \(U+a_1V_1\) with \(a_1\ne0\) cannot satisfy the full stationary Navier–Stokes similarity momentum equation, regardless of the pressure choice.

## 3. Higher-order exact checks

The companion exact-rational checker computes \(C_k\), its curl, and every \(V_i\)-\(V_j\) cross convection for \(i+j=k\), for \(k=1,\ldots,8\). At the point \((1,1,1)\), the numerator of the \(x\)-component of \(\nabla\times C_k\), after normalization to denominator \(r^{4k+9}\), is:

| \(k\) | Exact numerator |
|---:|---:|
| 1 | -486 |
| 2 | -7680 |
| 3 | 13608 |
| 4 | 214272 |
| 5 | -142560 |
| 6 | -2755584 |
| 7 | 1088640 |
| 8 | 25485312 |

All are nonzero. The checker also verifies that the \(U\)-\(V_k\) momentum cross term is even and that every \(V_i\)-\(V_j\) momentum cross term is odd. These finite-order checks support the parity argument but do not prove a closed nonzero formula for every \(k\).

## 4. Interpretation

This is an important limitation of the preceding simultaneous pressure-resonance calculation. That calculation proves that subleading \(V_i\)-\(V_j\) pressure sources cannot cancel the odd \(L=2k+1\) resonance in the prescribed tail. The present result goes further: the same prescribed tail already fails the full momentum equation because its even cross-convection has nonzero curl.

The pressure-resonance calculation is therefore an algebraic diagnostic for this family, not a candidate blow-up profile. The momentum obstruction should be checked before spending effort on higher pressure coefficients.

## 5. Scope and next step

This rules out only the stated parity-restricted family. A genuine profile may contain additional even/odd coefficient families, time-dependent similarity coefficients, or other angular modes whose solenoidal momentum contributions can cancel the obstruction. The next task is to derive the parity decomposition of the *full* profile recurrence and determine which additional coefficient families are forced at the first subleading order.

No general no-blow-up theorem is proved. No smooth finite-energy initial data are constructed. No claim about the validity or invalidity of the Alpöge–Buckmaster certificate is made.

\`check_dss_momentum_parity_obstruction.py\` performs the stated polynomial differentiations with exact rational coefficients; it uses no floating-point arithmetic.
