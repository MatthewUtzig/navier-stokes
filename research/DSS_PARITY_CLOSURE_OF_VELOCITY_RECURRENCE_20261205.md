# Parity closure of the DSS velocity-coefficient recurrence

**Date:** 2026-12-05
**Classification:** exact necessary parity condition for a homogeneous DSS expansion, with an exact exclusion of one parity-restricted tail.

## 1. Coefficient recurrence

Write a formal backward-similarity expansion
\[
W(x,s)=\sum_{k\ge0}W_k(x,s),\qquad
W_k(\lambda x,s)=\lambda^{-1-2k}W_k(x,s).
\]
At radial degree \(-3-2k\), the projected momentum equation has the schematic homogeneous-coefficient form
\[
(\partial_s-(k+1))W_{k+1}
=\nu\Delta W_k-\mathbb P\sum_{i+j=k}(W_i\cdot\nabla)W_j,
\]
where \(\mathbb P=I-\nabla\Delta^{-1}\nabla\cdot\) is the Leray projection. The formula records the radial homogeneity; the angular vector Laplacian is contained in the full spatial \(\Delta W_k\).

Under inversion \(x\mapsto-x\), let a coefficient have definite parity
\[
W_j(-x,s)=p_jW_j(x,s),\qquad p_j\in\{+1,-1\}.
\]
Then:
- \(\partial_s-(k+1)\) preserves parity, so the left side has parity \(p_{k+1}\);
- \(\Delta\) preserves parity, so the viscous term has parity \(p_k\);
- \((W_i\cdot\nabla)W_j\) has parity \(-p_ip_j\);
- \(\mathbb P\) commutes with inversion, since its Fourier multiplier \(I-\xi\otimes\xi/|\xi|^2\) is even in \(\xi\).

Thus the recurrence splits into independent even and odd equations. Whenever the viscous and projected nonlinear contributions are both nonzero and each coefficient has a single parity, their parity sectors must be matched by the next coefficient. If several pairs \(i+j=k\) have different parities, each sector must be balanced separately; it cannot be discarded by looking only at the sum.

## 2. The leading even coefficient is an exceptional gradient

For
\[
U(x)=\frac{e_3}{r}+\frac{zx}{r^3},
\]
we have \(U(-x)=U(x)\), but \(U\) is not componentwise harmonic. Exact differentiation gives
\[
\Delta U=2\nabla\left(\frac{z}{r^3}\right),\qquad r>0.
\]
The scalar \(z/r^3=-\partial_z(1/r)\) is harmonic away from the origin. Hence
\[
\mathbb P\Delta U=0.
\]
The leading even viscous term is therefore removable by the harmonic pressure dipole. This explains why the \(k=0\) parity equation does not immediately rule out the even \(U\).

## 3. Failure of the next parity sector for the restricted tail

Take the restricted coefficient pattern
\[
p_0=+1,\qquad p_k=-1\quad(k\ge1),
\]
with \(W_0=U\) and \(W_k=a_kV_k\), where \(V_k=e_2\times\nabla(H_{2k}/r^{4k})\).

At \(k=0\), \(\mathbb P\Delta U=0\), so the leading even viscous term vanishes after projection.

At \(k=1\), the linear terms \((\partial_s-2)W_2\) and \(\nu\Delta W_1\) are odd. The \(U\)-\(V_1\) nonlinear cross term is even. Its Leray projection would therefore have to vanish independently.

But the exact momentum-parity calculation gives
\[
\left(\nabla\times\left[(U\cdot\nabla)V_1+(V_1\cdot\nabla)U\right]\right)_x(1,1,1)
=-\frac{2}{3\sqrt3}\ne0.
\]
A nonzero curl proves this cross term is not a gradient, hence its Leray projection is nonzero. The parity-restricted recurrence is inconsistent at the first nontrivial nonlinear order whenever \(a_1\ne0\).

This is consistent with, and conceptually organizes, the exact polynomial calculation in [DSS_MOMENTUM_PARITY_OBSTRUCTION_U_V_TAIL_20261205.md](DSS_MOMENTUM_PARITY_OBSTRUCTION_U_V_TAIL_20261205.md).

## 4. Research implication

The leading even field \(U\) can pass the first projected recurrence because its Laplacian is a pure gradient. The next-order \(U\)-\(V_1\) interaction cannot pass within the proposed even/odd coefficient pattern because its solenoidal component is nonzero and has the wrong parity to be balanced by the remaining terms.

A viable profile in this neighborhood must therefore do at least one of the following:
1. include additional coefficient families with the parity needed to balance the even solenoidal interaction;
2. use a different leading profile or angular mode;
3. abandon the single-parity-per-order ansatz and solve the coupled even/odd recurrence.

The next constructive task is to solve the first coupled parity system, not to continue the pressure expansion of the excluded restricted tail.

## 5. Scope

This is a necessary-condition and ansatz-exclusion result. It does not exclude general discretely self-similar profiles, profiles with mixed parity at each order, non-axisymmetric coefficient families, or the Alpöge–Buckmaster construction. It does not establish global regularity or blow-up.

\`check_dss_parity_recurrence.py\` verifies the exact identity \(\Delta U=2\nabla(z/r^3)\), harmonicity of \(z/r^3\), and the nonzero first-order curl witness using rational polynomial/radial-rational arithmetic.
