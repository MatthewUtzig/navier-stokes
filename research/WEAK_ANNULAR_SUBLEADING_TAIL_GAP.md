# Weak-annular subleading-tail gap without derivative or pressure bounds

**Date:** 2026-12-05  
**Status:** Conditional theorem for exact smooth DSS profiles; no profile existence or blow-up conclusion.  
**Purpose:** Strengthen the differentiated coefficient-matching lemma in \`DSS_SUBLEADING_TAIL_EXPONENT_GAP.md\` by removing the differentiated asymptotic expansion and pointwise pressure-gradient bound.

## 1. Statement

Consider a smooth divergence-free solution of the unforced backward similarity-profile equation on \(\mathbb R\times\mathbb R^3\):
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W=-\nabla q+\nu\Delta W,
\qquad \nabla\cdot W=0,
\]
with exact discrete equivariance
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad P>0,\quad Q\in O(3).
\]

Suppose the leading far-field coefficient is a stationary, divergence-free, \(Q\)-equivariant homogeneous field
\[
a(y)=|y|^{-1}A(\widehat y),
\qquad a(Qy)=Qa(y),
\]
and that for some \(1<\beta<3\),
\[
W(s,r\theta)=r^{-1}A(\theta)
+r^{-\beta}B(s,\theta)+o(r^{-\beta})
\]
uniformly in \(s\in[0,P]\) and \(\theta\in S^2\).

Then
\[
\boxed{B\equiv0.}
\]

In particular, an exact DSS profile with a uniform stationary \(r^{-1}\) leading tail cannot have a nonzero pure-power correction \(r^{-\beta}B\) for any \(1<\beta<3\).

The result requires no differentiated asymptotic expansion for \(W\), no pointwise bound on \(\nabla q\), and no pointwise derivative-tail bound beyond smoothness of the exact profile. The angular regularity of \(A\) is taken sufficient to define \(\Delta a\) on annuli; \(B\) may initially be only continuous.

## 2. Weak-annular rescaling

Set
\[
U(s,y)=W(s,y)-a(y).
\]
The two-term asymptotic is equivalent to
\[
U(s,r\theta)=r^{-\beta}B(s,\theta)+o(r^{-\beta}).
\]
For \(R\to\infty\), define
\[
U_R(s,z)=R^\beta U(s,Rz).
\]
Then on every compact annulus \(K\Subset\mathbb R^3\setminus\{0\}\),
\[
U_R(s,z)\longrightarrow V(s,z)=|z|^{-\beta}B(s,\widehat z)
\]
uniformly in \(s,z\).

The leading field \(a\) is stationary and satisfies
\[
\frac12(y\cdot\nabla a+a)=0.
\]
Moreover, \(U\) is divergence-free and inherits the same DSS equivariance as \(W\), because \(a(Qy)=Qa(y)\).

Write the convection term in divergence form:
\[
(W\cdot\nabla)W=\nabla\cdot(W\otimes W).
\]
Subtracting the stationary leading field from the profile equation gives, on annuli,
\[
\partial_s U+\frac12(y\cdot\nabla U+U)
-\nu\Delta U-\nu\Delta a
+\nabla\cdot(W\otimes W)+\nabla q=0.
\]

Test against \(\eta(s)\Phi(y/R)\), where \(\eta\in C_c^\infty(0,P)\) and \(\Phi\in C_c^\infty(K;\mathbb R^3)\) is divergence-free. The pressure term vanishes exactly:
\[
\langle\nabla q,\eta\Phi(y/R)\rangle=0.
\]
This is the key point: no estimate on \(\nabla q\) is needed.

After changing variables \(y=Rz\) and dividing by \(R^{3-\beta}\), the linear time and similarity-drift terms converge to
\[
\partial_s V+\frac12(z\cdot\nabla V+V).
\]

## 3. Vanishing of the nonlinear and viscous remainders

All remaining terms vanish for \(1<\beta<3\). Their exact scale factors after normalization are:

| Term | Scale after normalization |
|---|---:|
| Diffusion of \(U\) | \(R^{-2}\) |
| Diffusion of \(a\) | \(R^{\beta-3}\) |
| \(a\otimes a\) convection | \(R^{\beta-3}\) |
| Cross convection \(a\otimes U+U\otimes a\) | \(R^{-2}\) |
| \(U\otimes U\) convection | \(R^{-1-\beta}\) |

For example, \(a(Rz)=R^{-1}a(z)\), while \(U(Rz)=R^{-\beta}U_R(z)\). In the tested convection term the normalization contributes \(R^{\beta-1}\), giving the displayed powers. Since \(\beta<3\), the leading-background diffusion and self-convection also disappear.

Consequently,
\[
\partial_s V+\frac12(z\cdot\nabla V+V)=0
\]
when tested against every compactly supported divergence-free field in an annulus.

Taking tests of the form \(\Phi=\nabla\times\Psi\) yields
\[
\nabla\times\left(
\partial_s V+\frac12(z\cdot\nabla V+V)
\right)=0.
\]

## 4. Curl evolution and DSS obstruction

Let \(\Omega=\nabla\times V\). Since \(V\) is homogeneous of degree \(-\beta\), \(\Omega\) is homogeneous of degree \(-\beta-1\). The curl identity becomes
\[
\partial_s\Omega+\frac{1-\beta}{2}\Omega=0.
\]
Thus
\[
\Omega(s+P)=e^{(\beta-1)P/2}\Omega(s).
\]

On the other hand, the inherited DSS relation gives
\[
V(s+P,z)=QV(s,Q^{-1}z),
\]
and therefore
\[
\Omega(s+P,z)=\det(Q)Q\Omega(s,Q^{-1}z).
\]
The latter transformation preserves the \(L^2\) norm on every centered annulus. Because \(\beta>1\), the ODE multiplies that norm by \(e^{(\beta-1)P/2}>1\), while DSS preserves it. Hence
\[
\Omega\equiv0.
\]

The limit \(V\) is both curl-free and divergence-free on \(\mathbb R^3\setminus\{0\}\). This punctured domain is simply connected, so \(V=\nabla h\) for a harmonic potential \(h\), homogeneous of degree \(1-\beta<0\).

A homogeneous harmonic scalar in three dimensions has degree \(\ell\) or \(-\ell-1\), for an integer spherical-harmonic degree \(\ell\ge0\). The negative branch requires
\[
1-\beta=-\ell-1,
\qquad\text{so}\qquad
\beta=\ell+2.
\]
For \(1<\beta<3\), the only possible exponent is \(\beta=2\), corresponding to the monopole potential \(h=c/|z|\).

## 5. Exclusion of the beta=2 monopole by global flux

For \(\beta=2\), the only curl-free, divergence-free homogeneous limit is
\[
V(z)=-c\,|z|^{-2}\widehat z.
\]
Its unit-sphere flux is \(-4\pi c\).

But \(W\) is smooth and divergence-free on all of \(\mathbb R^3\), so its flux through every sphere is zero. The leading field \(a=|y|^{-1}A(\widehat y)\) also has zero flux: its divergence-free condition is
\[
A_r+\operatorname{div}_{S^2}A_T=0,
\]
and integration over \(S^2\) gives \(\int_{S^2}A_r=0\). Therefore \(U=W-a\) has zero flux through every sphere. Rescaling and passing to the uniform limit shows that \(V\) has zero unit-sphere flux. Hence \(c=0\).

Thus \(V=0\), which forces \(B=0\), proving the statement.

## 6. Why beta=3 is the first possible correction

At \(\beta=3\), the background terms no longer vanish:
\[
R^{\beta-3}=1.
\]
The limiting equation must retain the viscous and quadratic self-interaction of \(a\):
\[
-\nu\Delta a+\nabla\cdot(a\otimes a),
\]
together with the pressure. This is the resonant cubic-order balance studied separately under differentiated asymptotics.

The theorem therefore identifies \(r^{-3}\), not a fractional power between \(r^{-1}\) and \(r^{-3}\), as the first possible pure-power correction after the critical \(r^{-1}\) tail.

## 7. Relation to existing results and limitations

- \`PERIODIC_HOMOGENEOUS_TAIL_SELECTION.md\` supplies weak-annular leading-tail rigidity and stationarity of the \(r^{-1}\) coefficient.
- \`DSS_SUBLEADING_TAIL_EXPONENT_GAP.md\` and \`PERIODIC_PROFILE_FAR_FIELD_MODE_OBSTRUCTION.md\` obtain the same exponent gap by coefficient matching, but assume differentiated expansions and pointwise control of nonlinear, pressure and Laplacian terms.
- The present argument replaces those derivative and pressure assumptions with a uniform two-term velocity expansion and the exact profile equation.
- It does not exclude logarithmic corrections, non-power corrections, or asymptotics without a uniform second coefficient.
- It does not construct a profile or prove blow-up.
- The \(r^{-3}\) resonant coefficient remains to be solved together with its divergence, pressure, symmetry and matching conditions.

**Research consequence:** any claimed exact DSS profile with a uniform expansion \(r^{-1}A+r^{-\beta}B+o(r^{-\beta})\), \(1<\beta<3\), must have \(B=0\). A numerical fit reporting a nonzero coefficient in this range must therefore be a finite-radius transient, a nonuniform asymptotic, a logarithmic/non-power effect, or evidence that one of the exact-profile hypotheses is not met.
