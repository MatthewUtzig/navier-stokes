# Time-interpolated residual pairing and a peak-enstrophy floor

**Date:** 2026-12-05  
**Status:** exact conditional estimate for smooth periodic approximate profiles; no profile construction or blow-up theorem.  
**Parent:** residual-aware Betchov–Talenti peak floor and residual-aware DSS vorticity-enstrophy identity.

## 1. Setup

Let \(W,q,\mathcal R\) be a smooth divergence-free approximate profile on
\(\mathbb T_P\times\mathbb R^3\) satisfying
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla W+W)+\nabla q=\mathcal R,
\qquad \nabla\cdot W=0.
\]
Assume the solution and residual return after period \(P\) up to a fixed
orthogonal isometry, with the spatial decay and regularity needed for the
residual-aware enstrophy identity and Betchov–Talenti inequality.

Set
\[
\Omega=\nabla\times W,\qquad
G(s)=\|\Omega(s)\|_2^2=\|\nabla W(s)\|_2^2,
\]
\[
e(s)=\langle\nabla\times\mathcal R(s),\Omega(s)\rangle,
\qquad
B=\int_0^P G(s)\,ds.
\]
The scalar \(e\) and \(G\) are periodic because their defining pairings and
norms are invariant under the orthogonal return. Assume \(B>0\) and
\(e\in H^1(\mathbb T_P)\). Define
\[
E_0=\|e\|_{L^2(0,P)},\qquad E_1=\|e'\|_{L^2(0,P)}.
\]

## 2. Periodic one-dimensional Sobolev estimate

For every real \(e\in H^1(\mathbb T_P)\),
\[
\boxed{
\|e\|_{L^\infty(0,P)}^2
\le \frac{E_0^2}{P}+2E_0E_1.
}\tag{1}
\]
Proof: choose \(s_0\) with
\(|e(s_0)|^2\le P^{-1}\int_0^P|e|^2\). For any \(s\), integrate
\((e^2)'=2ee'\) along the period:
\[
|e(s)|^2\le |e(s_0)|^2+2\int_0^P|ee'|
\le P^{-1}E_0^2+2E_0E_1.
\]
The estimate applies to the continuous representative of \(e\).

Let \(s_*\) maximize \(G\), and write \(G_* = G(s_*)\). Since
\(G_*\ge P^{-1}B\), (1) gives
\[
\frac{|e(s_*)|}{G_*}
\le \frac{P}{B}
\sqrt{\frac{E_0^2}{P}+2E_0E_1}
=:\theta_{\rm eff}.
\tag{2}
\]
This uses only a global \(H^1_s\) bound on the scalar residual pairing; it
does not assume a uniform pointwise ratio \(|e(s)|/G(s)\) over all times.

The criterion \(\theta_{\rm eff}<1/4\) is equivalently
\[
\boxed{
16P E_0^2+32P^2E_0E_1 < B^2.
}\tag{3}
\]
This form is convenient for outward-rounded certificate comparisons.

## 3. Peak-enstrophy consequence

The residual-aware vorticity identity is
\[
\frac12G'(s)+\nu\|\Delta W(s)\|_2^2
+N(s)+\frac14G(s)=e(s),
\]
where
\[
N(s)=\int_{\mathbb R^3}(W\cdot\nabla)W\cdot(-\Delta W)\,dy.
\]
At \(s_*\), \(G'(s_*)=0\). By (2),
\[
\nu Y_*^2+\left(\frac14-\theta_{\rm eff}\right)X_*^2
\le |N(s_*)|,
\]
where \(X_*=\|\nabla W(s_*)\|_2\) and
\(Y_*=\|\Delta W(s_*)\|_2\).

The Betchov–Talenti estimate gives
\[
|N(s_*)|\le \frac{2}{3^{9/4}\pi}X_*^{3/2}Y_*^{3/2}.
\]
The same weighted AM–GM minimization as in the residual-aware
Betchov–Talenti peak-floor lemma therefore yields, whenever
\(0\le\theta_{\rm eff}<1/4\),
\[
\boxed{
X_* \ge
6\sqrt3\,\pi\,\nu^{3/4}
\left(\frac14-\theta_{\rm eff}\right)^{1/4}.
}\tag{4}
\]
Equivalently,
\[
\boxed{
X_*^4\ge11664\,\pi^4\nu^3
\left(\frac14-\theta_{\rm eff}\right).
}\tag{5}
\]
For \(E_0=E_1=0\), this recovers the exact-profile floor
\(X_*\ge3\sqrt6\,\pi\nu^{3/4}\).

## 4. How to certify the scalar norms

A certificate may enclose \(e\) and \(e'\) directly. Alternatively,
\[
e'(s)=
\langle\partial_s(\nabla\times\mathcal R),\Omega\rangle
+\langle\nabla\times\mathcal R,\partial_s\Omega\rangle,
\]
so sufficient bounds are
\[
E_0\le
\|\nabla\times\mathcal R\|_{L^2_sL^2_y}
\|\Omega\|_{L^\infty_sL^2_y},
\]
\[
E_1\le
\|\partial_s(\nabla\times\mathcal R)\|_{L^2_sL^2_y}
\|\Omega\|_{L^\infty_sL^2_y}
+
\|\nabla\times\mathcal R\|_{L^2_sL^2_y}
\|\partial_s\Omega\|_{L^\infty_sL^2_y}.
\]
The denominator \(B\) is the period-integrated enstrophy. Pressure-gradient
components of \(\mathcal R\) disappear under curl.

All bounds must cover the full period, including between-node interpolation,
and all spatial truncation/tail errors. Discrete time samples alone do not
bound \(E_1\) or \(\|e\|_\infty\).

## 5. Scope and limitations

- This is an a posteriori necessary condition for a smooth approximate
  periodic profile with the stated decay and return properties.
- It replaces the uniform-in-time scalar residual-ratio assumption by
  global \(H^1_s\) control of the scalar pairing \(e(s)\), plus the period
  enstrophy \(B\).
- It does not follow from an \(L^2_sL^2_y\) residual bound alone: the
  derivative budget \(E_1\) is essential to control time concentration.
- It does not construct an exact profile, verify the Alpöge–Buckmaster
  certificate, or establish finite-time blow-up.
- The accompanying exact-rational script checks the algebraic threshold and
  representative one-dimensional examples; the continuous Sobolev estimate
  is proved analytically above.
