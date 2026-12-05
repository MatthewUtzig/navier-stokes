# Unique far-field tangent with a quantitative negative-Sobolev rate

**Status:** conditional strengthening of the nonzero tangent theorem. It uses the exact characteristic equation and a uniform distributional bound on the \(e^{-2\rho}\) remainder. It does not add a profile-existence result.

## 1. Characteristic coordinates

For the backward DSS convention and \(Z=rW\), the exact equation is
\[
\partial_s Z+\frac12\partial_\rho Z
+e^{-2\rho}\mathcal R(s,\rho,\theta)=0,
\]
where
\[
\mathcal R=\mathcal N(Z)+\mathcal G(\Pi)-\nu\mathcal LZ.
\]
The first-order critical tail bounds \(Z,\partial_\rho Z,\nabla_{S^2}Z\), while the canonical pressure-value estimate bounds \(\Pi=r^2Q\). Consequently, on every compact log-annular cylinder \(K\),
\[
|\langle\mathcal R(s),\varphi\rangle|
\le C_K\|\varphi\|_{W^{2,1}(K)}
\]
uniformly in \(s\). The nonlinear term is bounded, the pressure term is first order in a bounded function, and the viscous term is second order in a bounded function.

Set
\[
\xi=\rho-\frac12s,\qquad
G(s,\xi,\theta)=Z\left(s,\xi+\frac12s,\theta\right).
\]
Then
\[
\boxed{
\partial_sG(s,\xi,\theta)
=-e^{-2\xi-s}\,
\mathcal R\left(s,\xi+\frac12s,\theta\right).
}
\]

## 2. Cauchy estimate and unique limit

Fix a compact interval \(I\Subset\mathbb R_\xi\) and \(s_2>s_1\). Integrating the characteristic equation in \(s\), and using the uniform \(W^{-2}\) bound on \(\mathcal R\), gives
\[
\|G(s_2)-G(s_1)\|_{W^{-2}(I\times S^2)}
\le C_I\int_{s_1}^{s_2}e^{-2\xi_{\min}-s}\,ds
\le C_I'e^{-s_1}.
\]
Thus \(G(s)\) is Cauchy in \(W^{-2}(I\times S^2)\) as \(s\to\infty\), and there is a unique distribution \(F\) such that
\[
\boxed{
\|G(s)-F\|_{W^{-2}(I\times S^2)}
\le C_I e^{-s}.
}
\]

The first-order tail also gives uniform boundedness and equi-Lipschitz control of \(G(s,\cdot,\cdot)\) in \((\xi,\theta)\). Hence every sequence \(s_n\to\infty\) has a locally uniformly convergent subsequence by Arzelà–Ascoli. Its limit must equal the unique \(W^{-2}\) limit \(F\). Therefore the entire family converges locally uniformly:
\[
G(s,\xi,\theta)\longrightarrow F(\xi,\theta).
\]
In the original variables this is the quantitative characteristic asymptotic
\[
Z(s,\rho,\theta)
=F\left(\rho-\frac12s,\theta\right)
+O_{W^{-2}}(e^{-2\rho})
\]
on compact characteristic cylinders. The error statement is in the negative-Sobolev topology; no pointwise \(O(e^{-2\rho})\) claim is made.

## 3. Nonzero trace and relative periodicity

The preceding positive-trace law and uniqueness identify this \(F\) with the tangent from the nonzero-tangent theorem. In particular,
\[
\frac1P\int_0^P\int_{S^2}|F(\sigma-\tfrac12s,\theta)|^2\,d\theta\,ds=L>0.
\]
Thus the unique characteristic limit is nonzero.

If the relative-periodic convention is
\(Z(s+P,\rho,\theta)=QZ(s,\rho,Q^{-1}\theta)\), then
\[
G(s+P,\xi,\theta)=QG(s,\xi+P/2,Q^{-1}\theta).
\]
Passing to the unique limit gives
\[
F(\xi,\theta)=QF(\xi+P/2,Q^{-1}\theta).
\]
This is the same twisted \(P/2\)-periodicity as the subsequential tangent, now for the unique full-family limit.

## 4. Scope

The result removes subsequence dependence and gives an \(O(e^{-s})\) rate in \(W^{-2}\) along characteristics. It does not control the leading \(e^{-2\rho}\) correction strongly enough to identify a classical next-order coefficient. The next gate is compactness of the scaled remainder \(e^{2\rho}(Z-F)\), including the canonical pressure, and a solvability condition for its twisted-periodic equation.
