# Similarity-weight damping and core-local anti-damping for DSS stability

**Task:** NS-07-S4 (scale-adapted stability norm)  
**Correction date:** 2026-12-06  
**Status:** corrected sign interpretation of the similarity-drift energy term. The coefficient is dissipative when positive. This is an exact structural calculation, not a nonlinear stability theorem.

## 1. Polynomial weights and profile integrability

For
\[
\rho_\beta(y)=(1+|y|^2)^{-\beta},
\]
the power-weight criterion gives \(\rho_\beta\in A_2(\mathbb R^3)\) for
\[
-\frac32<\beta<\frac32.
\]
For a Type-I profile with \(|W(y)|\lesssim |y|^{-1}\), its weighted kinetic-energy tail is
\[
\int_{|y|>R}\rho_\beta|W|^2\,dy
\lesssim\int_R^\infty r^{-2\beta}\,dr.
\]
It is finite precisely when
\[
\boxed{\frac12<\beta<\frac32.}
\tag{1.1}
\]

## 2. Exact similarity-drift energy coefficient

The backward similarity equation contains
\[
\partial_s w+\frac12w+\frac12(y\cdot\nabla)w-\Delta w+\cdots=0.
\]
Pairing the drift term with \(\rho_\beta w\) and integrating by parts gives
\[
\begin{aligned}
&\int \rho_\beta w\cdot
\left(\frac12w+\frac12(y\cdot\nabla)w\right)\,dy\\
&\quad=\int\rho_\beta|w|^2
\left(\frac12-\frac14
\frac{\nabla\cdot(\rho_\beta y)}{\rho_\beta}\right)\,dy.
\end{aligned}
\]
Since
\[
\frac{\nabla\cdot(\rho_\beta y)}{\rho_\beta}
=3-\frac{2\beta|y|^2}{1+|y|^2},
\]
the coefficient is
\[
\boxed{
a_\beta(r)=-\frac14+\frac{\beta}{2}\frac{r^2}{1+r^2},
\qquad
a_\beta(\infty)=\frac{2\beta-1}{4}.
}
\tag{2.1}
\]

**Sign convention:** \(a_\beta\) appears on the left-hand side of the energy identity. A positive coefficient is damping; a negative coefficient is anti-damping.

## 3. The favorable alignment for \(\beta>1/2\)

For every weight that includes the \(r^{-1}\) profile in weighted \(L^2\), \(\beta>1/2\), and hence
\[
a_\beta(\infty)>0.
\]
More precisely,
\[
a_\beta(r)\ge0
\quad\text{whenever}\quad
r^2\ge\frac{1}{2\beta-1}.
\]
Thus the similarity drift is dissipative outside a fixed core ball. The anti-damping region is confined to that bounded ball, where
\[
-\frac14\le a_\beta(r)<0.
\]
For example, at \(\beta=1\),
\[
a_1(r)=\frac{r^2-1}{4(1+r^2)};
\]
it is negative only for \(r<1\), zero at \(r=1\), and tends to \(1/4\) at infinity.

For a pure tail mode supported far outside the core, the drift-only energy equation is
\[
E'(s)+2a_\beta(\infty)E(s)=0,
\]
so
\[
E(s)\sim e^{-(2\beta-1)s/2}E(0).
\]
The weighted norm therefore decays like \(e^{-(2\beta-1)s/4}\) under the drift term alone.

For \(\beta=1/2\), the coefficient is negative at every finite radius and tends to zero from below. For \(\beta<1/2\), it is negative at infinity; these weights also fail to include the \(r^{-1}\) profile in weighted \(L^2\).

## 4. Cutoff error

For the Bogovskii cutoff \(W_R\) from NS-07-S2, the initial weighted difference has the scale
\[
E_\beta(0)\lesssim_\beta C_0^2R^{1-2\beta}.
\tag{4.1}
\]
For \(\beta>1/2\), this tends to zero as \(R\to\infty\), while the outer similarity-drift term is dissipative. Thus the basic integrability and tail-damping requirements are aligned, not in conflict.

## 5. The actual stability gap

The coefficient \(a_\beta(r)\) is negative in a bounded core region. The nonlinear transport, stretching, and pressure terms also contribute to the full energy inequality. Consequently (2.1) alone does not establish contraction or uniform shadowing.

A successful estimate must combine:
- positive drift damping in the exterior;
- local control of the bounded anti-damping core;
- the enstrophy gap and divergence-free structure;
- weighted pressure estimates;
- a bound on the nonlinear stretching coefficient that remains useful as \(s\to\infty\).

The key unresolved issue is therefore not a conflict between tail integrability and drift sign. It is whether exterior damping and the available core coercivity can dominate the nonlinear/pressure growth uniformly up to the candidate singular time.

## 6. Evidence boundary

The formulas follow from direct integration by parts and the \(A_2\) power-weight criterion. The sign interpretation in this corrected note supersedes the earlier reversed interpretation. No nonlinear stability theorem, profile construction, external certificate verification, or finite-energy blow-up result is claimed.
