# Nonzero log-annular tangent from a positive radial trace

**Status:** conditional compactness theorem. It extracts a nonzero far-field tangent from the strict-positive shell trace. It does not claim that the tangent solves a limiting PDE; that requires a separate rescaled-equation audit.

## 1. Hypotheses

Let \(W(s,y)\) be a smooth (relative) DSS profile and define
\[
Z(s,\rho,\theta)=e^\rho W(s,e^\rho\theta),\qquad \rho=\log r.
\]
Assume the first-order critical tail
\[
|W(s,y)|\le C_0(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C_1(1+|y|)^{-2},
\]
uniformly in \(s\), and the annular time modulus
\[
\|Z(s,\rho,\cdot)-Z(s',\rho,\cdot)\|_{L^\infty(S^2)}
\le C_t|s-s'|^{1/5}\quad (|s-s'|\le1),
\]
with constants independent of \(\rho\). Assume also the shell-average law
\[
N(\rho):=\frac1P\int_0^P\int_{S^2}|Z(s,\rho,\theta)|^2\,d\theta\,ds
=L+O(e^{-2\rho}),\qquad L>0.
\]
The zero-trace exclusion note supplies \(L>0\) for a nonzero profile satisfying its hypotheses.

## 2. Uniform compactness bounds

The critical first-order tail implies
\[
|Z(s,\rho,\theta)|\le C_0
\]
and
\[
\partial_\rho Z
=Z+e^{2\rho}(\partial_rW)(s,e^\rho\theta),
\qquad
|\partial_\rho Z|\le C_0+C_1
\]
for all sufficiently large \(\rho\). Likewise,
\[
\nabla_\theta Z=e^{2\rho}\nabla_TW(s,e^\rho\theta),
\qquad
\|\nabla_\theta Z\|_\infty\le C_1.
\]
Together with the \(1/5\)-Hölder time modulus, these estimates give uniform boundedness and equicontinuity on every compact cylinder
\[
[0,P]\times[-A,A]\times S^2
\]
for the translates
\[
Z_n(s,\sigma,\theta):=Z(s,\rho_n+\sigma,\theta),
\qquad \rho_n\to\infty.
\]

## 3. Nonzero tangent theorem

For every sequence \(\rho_n\to\infty\), Arzelà–Ascoli and a diagonal subsequence give
\[
Z_{n_k}\longrightarrow Z_\infty
\]
locally uniformly on \([0,P]\times\mathbb R\times S^2\). The relative-periodic identification in \(s\), with the same orthogonal map and the convention of the profile definition, passes to the limit.

For each fixed compact \(\sigma\)-interval,
\[
N(\rho_{n_k}+\sigma)
=L+O(e^{-2\rho_{n_k}}e^{-2\sigma})
\longrightarrow L
\]
uniformly in \(\sigma\). Local uniform convergence therefore yields, for every \(\sigma\in\mathbb R\),
\[
\boxed{
\frac1P\int_0^P\int_{S^2}
|Z_\infty(s,\sigma,\theta)|^2\,d\theta\,ds=L.
}
\]
In particular,
\[
\|Z_\infty(\cdot,\sigma,\cdot)\|_{L^2([0,P]\times S^2)}^2=PL>0,
\]
so \(Z_\infty\) is nonzero on every log-annular slice. Since the measure of \([0,P]\times S^2\) is \(4\pi P\),
\[
\|Z_\infty(\cdot,\sigma,\cdot)\|_\infty^2
\ge \frac{L}{4\pi}
> \frac{7L}{88},
\]
where the last inequality uses \(\pi<22/7\).

## 4. Scope and next gate

This proves existence of a nonzero locally uniform far-field tangent in logarithmic radial coordinates, conditional on the shell-average law, first-order tails, and annular time modulus. It does not prove uniqueness of the tangent, convergence of the full family, or that the tangent satisfies a limiting Navier–Stokes/Euler equation. In particular, no transport equation is asserted here: its derivation must start from the exact profile convention and track the scaling of the pressure, nonlinear, and viscous terms.

The next mathematical gate is to derive a distributional equation for \(Z_\infty\), justify pressure compactness in the same normalization, and classify the bounded nonzero solutions compatible with the inherited relative periodicity and divergence constraint.
