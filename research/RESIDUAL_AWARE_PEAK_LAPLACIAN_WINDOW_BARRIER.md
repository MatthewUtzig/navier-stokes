# Finite-window peak-Laplacian barrier for approximate DSS profiles

**Date:** 2026-12-05  
**Status:** exact conditional necessary inequality for smooth approximate profiles; not a profile construction or a blow-up theorem.  
**Uses:** the residual-aware spectral-alignment closure and the sharp trace-free Sobolev estimate.

## 1. Setup

Let \(J=[s_0,s_1]\), \(L=s_1-s_0>0\), and let \(W(s,y)\) be a smooth divergence-free field on \(J\times\mathbb R^3\). Assume the spatial decay and time regularity needed for the integrations by parts, Plancherel, and the Sobolev estimates below.

Set
\[
\Omega=\nabla\times W,\qquad
S=\frac12(\nabla W+\nabla W^{\mathsf T}),\qquad
\lambda_1\ge\lambda_2\ge\lambda_3
\]
for the eigenvalues of the symmetric trace-free strain \(S\). Define
\[
\begin{aligned}
A(s)&=\|\nabla\Omega(s)\|_2^2=\|\Delta W(s)\|_2^2,\\
B(s)&=\|\Omega(s)\|_2^2=\|\nabla W(s)\|_2^2,\\
d(s,y)&=\lambda_1(s,y)|\Omega|^2-\Omega\cdot S\Omega\ge0,\\
D(s)&=\int_{\mathbb R^3}d(s,y)\,dy,\\
X(s)&=B(s)^{1/2},\qquad Y(s)=A(s)^{1/2}.
\end{aligned}
\]
The equalities between the gradient, vorticity, and Laplacian norms use divergence-free decay and Plancherel.

Let the velocity-profile residual be
\[
R=\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q.
\]
Write
\[
\rho(s)=\langle\nabla\times R,\Omega\rangle
       =\langle R,-\Delta W\rangle,
\]
and let \(\eta(s)\ge|\rho(s)|\) be a certified residual-pairing bound. One admissible choice, when both norms are certified, is
\[
\eta(s)=\min\left\{
X(s)\|\nabla\times R(s)\|_2,\;
Y(s)\|\mathbb P R(s)\|_2
\right\}.
\]
Here \(\mathbb P\) is the Leray projection.

Set
\[
F(s)=\nu A(s)+\frac14B(s)+\frac12B'(s),\qquad
K(s)=(F(s)+D(s)-\eta(s))_+.
\]
The residual-aware enstrophy identity gives
\[
\int\Omega\cdot S\Omega=F-\rho.
\]
Consequently,
\[
\int\lambda_1|\Omega|^2
=\int\Omega\cdot S\Omega+D
=F+D-\rho\ge K.
\]
Cauchy–Schwarz therefore gives the local lower bound
\[
\frac{K(s)^2}{B(s)}
\le I(s):=\int_{\mathbb R^3}\lambda_1^2|\Omega|^2\,dy,
\tag{1}
\]
with the zero-enstrophy slice interpreted by continuity.

## 2. Sharp Sobolev upper bound

The trace-free spectral inequality and the symmetric/skew decomposition give the pointwise estimate
\[
\lambda_1^2|\Omega|^2\le\frac13|\nabla W|_F^4.
\tag{2}
\]
Indeed, write \(K_W=\frac12(\nabla W-\nabla W^{\mathsf T})\) for the skew part and set \(s=|S|_F^2\), \(k=|K_W|_F^2=|\Omega|^2/2\). Then
\[
(\lambda_1)_+^2\le\frac23s,\qquad
|\nabla W|_F^2=s+k,
\]
and
\[
\lambda_1^2|\Omega|^2
\le\frac43sk\le\frac13(s+k)^2.
\]
The factor \(1/3\) is sharp for the pointwise algebraic constraints.

The sharp scalar Sobolev inequality in three dimensions, followed by Kato's inequality, gives
\[
\|\nabla W\|_6\le C_S\|\nabla^2W\|_2
=C_S\|\Delta W\|_2,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
Interpolating \(L^2\) and \(L^6\),
\[
\|\nabla W\|_4^4
\le\|\nabla W\|_2\|\nabla W\|_6^3
\le C_S^3 X(s)Y(s)^3.
\]
Combining with (2),
\[
I(s)\le\frac{C_S^3}{3}X(s)Y(s)^3.
\tag{3}
\]

## 3. Main theorem: finite-window peak-Laplacian bound

Assume
\[
\bar A=\frac1L\int_JA(s)\,ds>0,\qquad
\bar B=\frac1L\int_JB(s)\,ds>0,
\]
and define
\[
Y_*=\operatorname*{ess\,sup}_{s\in J}\|\Delta W(s)\|_2.
\]
Let
\[
Q_J=\int_J\frac{K(s)^2}{B(s)}\,ds,
\]
again using the continuous zero-enstrophy convention.

**Theorem.** Under the hypotheses above,
\[
\boxed{
Y_*^2\ge
\frac{3Q_J}{C_S^3L\sqrt{\bar A\bar B}}
=\frac{9\sqrt3\,\pi^2}{4L\sqrt{\bar A\bar B}}\,Q_J.
}
\tag{4}
\]

**Proof.** Integrate (1) and use (3):
\[
Q_J\le\int_JI(s)\,ds
\le\frac{C_S^3}{3}\int_JX(s)Y(s)^3\,ds.
\]
By Cauchy–Schwarz and \(Y(s)\le Y_*\),
\[
\begin{aligned}
\int_JXY^3\,ds
&\le\left(\int_JX^2\,ds\right)^{1/2}
     \left(\int_JY^6\,ds\right)^{1/2}\\
&\le Y_*^2
\left(\int_JB\,ds\right)^{1/2}
\left(\int_JA\,ds\right)^{1/2}\\
&=L Y_*^2\sqrt{\bar A\bar B}.
\end{aligned}
\]
Rearranging proves (4). \(\square\)

This is a finite-window certificate constraint: a certified upper bound for the peak Laplacian norm must be at least the right-hand side of (4).

## 4. Explicit mean form with endpoint and residual defects

A second Cauchy–Schwarz inequality gives
\[
Q_J
=\int_J\frac{K^2}{B}\,ds
\ge
\frac{\left[\int_J(F+D-\eta)\,ds\right]_+^2}
     {\int_JB\,ds}.
\]
Since
\[
\int_JF\,ds
=\nu L\bar A+\frac14L\bar B+\frac12(B(s_1)-B(s_0)),
\]
we obtain
\[
\boxed{
Y_*^2\ge\frac{9\sqrt3\,\pi^2}{4}
\frac{
\left[
\nu\bar A+\frac14\bar B+\bar D-\bar\eta
+\frac{B(s_1)-B(s_0)}{2L}
\right]_+^2
}{
\bar B\sqrt{\bar A\bar B}
},
}
\tag{5}
\]
where
\[
\bar D=\frac1L\int_JD(s)\,ds,\qquad
\bar\eta=\frac1L\int_J\eta(s)\,ds.
\]
Thus the finite-window endpoint defect is retained with its sign; a growing enstrophy endpoint strengthens the lower bound, while a decreasing endpoint consumes part of the margin.

For a sign-robust form, put
\[
\epsilon_J=\bar\eta+
\frac{(B(s_0)-B(s_1))_+}{2L}.
\]
Then (5) implies
\[
Y_*^2\ge\frac{9\sqrt3\,\pi^2}{4}
\frac{
\left[\nu\bar A+\frac14\bar B+\bar D-\epsilon_J\right]_+^2
}{
\bar B\sqrt{\bar A\bar B}
}.
\tag{6}
\]

## 5. Ratio-free optimized floor

Let
\[
r=\frac{\bar A}{\bar B}>0,\qquad
d_0=\frac{\bar D}{\bar B}\ge0,\qquad
e_0=\frac{\epsilon_J}{\bar B},\qquad
c=\frac14+d_0-e_0.
\]
If \(c>0\), (6) becomes
\[
Y_*^2\ge
\frac{9\sqrt3\,\pi^2}{4}
\frac{(\nu r+c)^2}{\sqrt r}.
\]
The one-variable minimum occurs at \(r=c/(3\nu)\), and
\[
\inf_{r>0}\frac{(\nu r+c)^2}{\sqrt r}
=\frac{16\sqrt3}{9}\sqrt\nu\,c^{3/2}.
\]
Therefore
\[
\boxed{
Y_*^2\ge12\pi^2\sqrt\nu
\left(\frac14+\frac{\bar D}{\bar B}
-\frac{\epsilon_J}{\bar B}\right)^{3/2}
}
\tag{7}
\]
whenever the quantity in parentheses is positive.

When the residual and endpoint defects vanish and the alignment defect is zero, (7) reduces to
\[
Y_*^2\ge\frac32\pi^2\sqrt\nu.
\]
A positive alignment defect strengthens the floor; residual error and a decreasing endpoint enstrophy weaken it.

## 6. Certificate protocol and limitations

A finite-window candidate can be tested using outward-rounded enclosures for:

1. \(\bar A,\bar B,\bar D\);
2. \(\bar\eta\), using a valid curl-residual or Leray-dual bound;
3. the endpoint difference \(B(s_1)-B(s_0)\);
4. \(Y_*\).

If the certified upper bound for \(Y_*^2\) is below the certified lower bound in (4), (5), or (6), the candidate is incompatible with the stated smoothness, decay, and residual hypotheses.

A residual norm alone is not enough: it must control the dual pairing \(\langle R,-\Delta W\rangle\), for example through the two norms in the definition of \(\eta\). The certificate must also control the full spatial tails and the entire finite similarity-time window.

This result is a necessary profile-level barrier. It does not establish profile existence, stability, matching to smooth initial data, or finite-time Navier–Stokes blow-up. It complements the local residual/alignment closure by converting its integrated lower bound into a peak \(L^2\) Laplacian requirement.
