# One-sided compressive strain and finite-q DSS energy shadowing

**Date:** 2026-12-06  
**Status:** conditional relative-energy estimate with exact algebraic regression checks. It is not an unconditional stability theorem for the Alpöge–Buckmaster profile.

## 1. Comparison set-up

Let \(U\) be a divergence-free weak solution in similarity variables and \(U_p\) a smooth divergence-free comparison field. Write
\[
v=U-U_p,\qquad
Y(s)=\|v(s)\|_2^2,\qquad
D(s)=\|\nabla v(s)\|_2^2.
\]
Let \(S_p=(\nabla U_p+\nabla U_p^{T})/2\). Since \(\nabla\cdot U_p=0\), the matrix \(S_p\) is symmetric and trace-free.

Assume the comparison-field residual has a decomposition
\[
\mathcal F_p=F_{2,p}+F_{-1,p},
\quad
F_{2,p}\in L^2_x,\quad
F_{-1,p}\in H^{-1}_x,
\]
and that the weak-strong relative-energy inequality is valid for this pair, including the similarity drift and any required spatial cutoffs. Assume \(v(0)=0\). These are hypotheses to be verified for an actual candidate profile, not conclusions of this note.

## 2. One-sided compressive strain

Define
\[
\sigma_-(s,x)=\bigl(-\lambda_{\min}(S_p(s,x))\bigr)_+,
\qquad
\Lambda_-(s)=\|\sigma_-(s,\cdot)\|_{L^\infty_x}.
\]
For every real vector \(z\),
\[
-z^T S_p z\le \sigma_-|z|^2\le\Lambda_-|z|^2.
\]
Thus the relative-energy estimate needs only the most compressive eigenvalue, not the full operator norm or the full Frobenius norm of the strain.

Because \(S_p\) is trace-free, its eigenvalues sum to zero. If \(\lambda_{\min}=-b<0\), the other two eigenvalues sum to \(b\), so their squared sum is at least \(b^2/2\). Therefore
\[
\|S_p\|_F^2\ge \frac32 b^2,
\qquad
\boxed{\Lambda_-\le\sqrt{\frac23}\,\|S_p\|_F.}
\]
The constant is sharp for eigenvalues \((-b,b/2,b/2)\). The one-sided quantity can be strictly smaller than a two-sided strain norm; for example, the trace-free matrix \(\operatorname{diag}(-2,1,1)\) has \(\Lambda_-=2\), while its largest eigenvalue is only 1.

## 3. Finite-q compressive-strain estimate

For \(3/2<q<\infty\), set
\[
\theta=\frac{3}{2q},\qquad r=\frac{2q}{q-1}.
\]
Then \(1/r=(1-\theta)/2+\theta/6\), and Hölder, interpolation, and the three-dimensional Sobolev inequality give
\[
\begin{aligned}
\int_{\mathbb R^3}\sigma_-|v|^2
&\le \|\sigma_-\|_q\|v\|_r^2\\
&\le C_S^{2\theta}\|\sigma_-\|_q
Y^{1-\theta}D^\theta.
\end{aligned}
\]
Weighted Young gives
\[
C_S^{2\theta}\|\sigma_-\|_qY^{1-\theta}D^\theta
\le \frac{\nu}{4}D+
C_q\nu^{-\theta/(1-\theta)}
\|\sigma_-\|_q^{1/(1-\theta)}Y,
\]
where
\[
C_q=(1-\theta)(4\theta)^{\theta/(1-\theta)}
C_S^{2\theta/(1-\theta)}.
\]
Equivalently, the coefficient of \(Y\) is
\[
C_q\nu^{-3/(2q-3)}
\|\sigma_-\|_q^{2q/(2q-3)}.
\]

At \(q=3/2\), the direct endpoint estimate is
\[
\int\sigma_-|v|^2\le C_S^2\|\sigma_-\|_{3/2}D,
\]
which can be absorbed when \(C_S^2\|\sigma_-\|_{3/2}\le\nu/2\). At \(q=\infty\), use the direct \(L^\infty\) estimate with coefficient \(\|\sigma_-\|_\infty\).

## 4. Similarity-time relative-energy inequality

Under the stated relative-energy and residual hypotheses, the one-sided strain bound yields
\[
\frac12Y'+\nu D
\le
\left(\frac14+\Lambda_-+\epsilon\right)Y
+\frac{1}{4\epsilon}\|F_{2,p}\|_2^2
+\frac{1}{2\nu}\|F_{-1,p}\|_{H^{-1}}^2.
\]
The \(1/4\) term is the similarity-drift contribution in three dimensions.

Equivalently,
\[
Y'+\nu D\le a(s)Y+g(s),
\]
where
\[
a(s)=\frac12+2\Lambda_-(s)+2\epsilon,
\quad
g(s)=\frac{1}{2\epsilon}\|F_{2,p}(s)\|_2^2+
\frac1\nu\|F_{-1,p}(s)\|_{H^{-1}}^2.
\]
Let \(A(s)=\int_0^s a(r)\,dr\). Multiplication by \(e^{-A(s)}\), integration, and \(a\ge0\) give the finite-window estimate
\[
\boxed{
Y(s)+\nu\int_0^sD(r)\,dr
\le
e^{A(s)}\int_0^s e^{-A(r)}g(r)\,dr.
}
\]
This bounds terminal error and accumulated dissipation together at each \(s\). Separately, it also gives
\[
\sup_{0\le s\le S}Y(s)
\le e^{A(S)}\int_0^Sg(r)\,dr.
\]
No claim is made that the sum of this supremum and the full dissipation has the same constant; the displayed combined estimate is the terminal-time-plus-dissipation statement.

## 5. Physical-energy reweighting

For \(\tau=T-t=Te^{-s}\), the physical perturbation energy is proportional to
\[
Z(s)=e^{-s/2}Y(s).
\]
Differentiating and using the preceding inequality removes the universal similarity-drift coefficient:
\[
Z'+\nu e^{-s/2}D
\le (2\Lambda_-+2\epsilon)Z+e^{-s/2}g.
\]
If \(B(s)=\int_0^s(2\Lambda_-(r)+2\epsilon)\,dr\), then
\[
Z(s)+\nu\int_0^s e^{-r/2}D(r)\,dr
\le
e^{B(s)}\int_0^s e^{-B(r)}e^{-r/2}g(r)\,dr.
\]
The exact physical conversions are
\[
\|w(t(s))\|_2^2=T^{1/2}Z(s),
\qquad
\int_0^{t(S)}\|\nabla_xw(t)\|_2^2\,dt
=T^{1/2}\int_0^S e^{-s/2}D(s)\,ds.
\]

## 6. A conditional long-window criterion

Suppose a family of comparison fields indexed by an outer scale \(R_p\) satisfies
\[
G_p:=\int_0^{S_p}g_p(s)\,ds\le \frac{C}{R_p},
\qquad
A_p(S_p)\le(1-\alpha)\log(R_p/r_0),
\quad 0<\alpha<1.
\]
Then the terminal similarity-energy and accumulated similarity-dissipation bound is
\[
e^{A_p(S_p)}G_p
\le C r_0^{-(1-\alpha)}R_p^{-\alpha}.
\]
The physical-energy version has the analogous weighted residual integral and the compressive-strain budget \(B_p\).

This gives a useful criterion for extending a DSS comparison window: the integrated compressive strain must grow more slowly than \(\log R_p\), and the residual must decay like \(R_p^{-1}\) or faster. Neither condition is currently established for the actual candidate profile. The result identifies concrete quantities to extract from a profile certificate.

## 7. Exact-rational checks and limitations

The companion checker verifies:
- invariance of the quadratic form under replacing a matrix by its symmetric part;
- Frobenius contraction under symmetrization;
- the sharp trace-free eigenvalue inequality;
- finite-q interpolation and Young exponents;
- an exact equality case for the weighted Young constant; and
- the similarity-to-physical energy and dissipation scaling.

Run:
python3 -B research/check_ns07_s15_energy_shadowing.py

These checks validate algebraic constants and scaling identities only. They do not prove the relative-energy inequality for a particular weak solution, bound the actual profile's compressive strain, establish the residual decay, or prove stability or blow-up.

**Classification:** conditional weak-strong/DSS energy-shadowing refinement.
