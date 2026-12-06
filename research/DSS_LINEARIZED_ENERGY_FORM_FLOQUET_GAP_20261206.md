# DSS perturbation energy identity and Floquet coercivity target

**Date:** 6 December 2026  
**Scope:** Unforced three-dimensional Navier–Stokes, whole-space similarity variables  
**Status:** Exact conditional identity derived; profile-specific coercivity remains unproved

## 1. Purpose

The unforced blowup programme needs more than a formal discretely self-similar (DSS) profile. It needs a stability and localization argument that turns the profile into a solution arising from smooth initial data. This note isolates a quantitative stability condition that can be checked independently of the profile construction.

The result is a dimension-dependent (L^2) perturbation energy identity. In three dimensions the similarity drift contributes the coefficient (1/4). A positive gap in the associated energy form is a sufficient condition for exponential decay of perturbations in similarity time.

This is a conditional stability criterion, not a proof that the claimed DSS profile has the required gap.

## 2. Similarity variables and rescaled equation

Let \(\tau=T-t>0\), \(s=-\log\tau\), and \(y=x/\sqrt{\tau}\). Write
\[
u(t,x)=\tau^{-1/2}U(s,y),\qquad
p(t,x)=\tau^{-1}P(s,y).
\]
The unforced Navier–Stokes equations become
\[
\partial_s U
=\Delta U-\frac12 y\cdot\nabla U-\frac12 U
 -(U\cdot\nabla)U-\nabla P,
\qquad \nabla\cdot U=0.
\]
All derivatives and norms below are in the similarity variable \(y\). The derivation is stated on \(\mathbb R^d\), with enough decay and integrability to justify the integrations by parts.

## 3. Perturbation equation

Let \(W\) be a smooth divergence-free solution of the rescaled equation and let \(U=W+E\). Set \(q=P_U-P_W\). Then
\[
\partial_s E=\Delta E-\frac12 y\cdot\nabla E-\frac12 E
 -(W\cdot\nabla)E-(E\cdot\nabla)W
 -(E\cdot\nabla)E-\nabla q,
\qquad \nabla\cdot E=0.
\]
Define the symmetric strain tensor
\[
S(W)=\frac12\big(\nabla W+(\nabla W)^T\big).
\]

## 4. Exact perturbation energy identity

Assume \(E\in H^1(\mathbb R^d)\), the strain pairing is integrable, and all boundary terms vanish. Taking the \(L^2\) inner product with \(E\):

- diffusion contributes \(-\|\nabla E\|_2^2\);
- the similarity drift contributes \(+\frac d4\|E\|_2^2\);
- the amplitude term \(-E/2\) contributes \(-\frac12\|E\|_2^2\);
- both transport terms by divergence-free fields, \(W\) and \(E\), vanish;
- the pressure term vanishes;
- the stretching term is \(-\int E^T S(W)E\,dy\), since the antisymmetric part of \(\nabla W\) has zero quadratic form.

Therefore, in dimension \(d\),
\[
\boxed{
\frac12\frac{d}{ds}\|E\|_2^2
+\|\nabla E\|_2^2
+\int_{\mathbb R^d}E^T S(W)E\,dy
=\frac{d-2}{4}\|E\|_2^2.
}
\]
Equivalently, with
\[
\mathcal Q_s^{(d)}[E]
=\|\nabla E\|_2^2
 +\int E^T S(W)E\,dy
 -\frac{d-2}{4}\|E\|_2^2,
\]
the identity is
\[
\frac12\frac{d}{ds}\|E\|_2^2+\mathcal Q_s^{(d)}[E]=0.
\]

The cancellation of \((E\cdot\nabla)E\) is exact. Thus this identity holds for the nonlinear perturbation equation, not merely its linearization.

## 5. Dimension dependence and the three-dimensional threshold

The universal similarity coefficient is \((d-2)/4\):
| Dimension | Coefficient |
|---:|---:|
| 2 | 0 |
| 3 | \(1/4\) |
| 4 | \(1/2\) |
| 5 | \(3/4\) |

The five-dimensional row is included as a comparison for lifted/axisymmetric formulations; it does not change the principal three-dimensional problem.

In dimension three, the energy form that must be controlled is
\[
\mathcal Q_s[E]
=\|\nabla E\|_2^2+\int E^T S(W)E\,dy-\frac14\|E\|_2^2.
\]
The strain term is indefinite. Incompressibility gives \(\operatorname{tr}S(W)=0\), so no strictly positive pointwise lower bound on all strain eigenvalues is available. Any useful coercivity must exploit the full gradient term, spatial structure, or a restricted invariant subspace.

## 6. A sufficient stability criterion

Suppose there is a closed invariant subspace \(X\) (after any necessary modulation or removal of symmetry-generated neutral modes) and a constant \(\gamma>0\) such that every admissible perturbation trajectory in \(X\) satisfies
\[
\mathcal Q_s[E(s)]\ge\gamma\|E(s)\|_2^2
\quad\text{for all }s\ge s_0.
\]
Then
\[
\frac{d}{ds}\|E(s)\|_2^2+2\gamma\|E(s)\|_2^2\le0,
\]
and hence
\[
\|E(s)\|_2\le e^{-\gamma(s-s_0)}\|E(s_0)\|_2.
\]
This is a sufficient nonlinear \(L^2\)-stability criterion. It does not assert that such a subspace or gap exists for the proposed profile.

For a time-periodic or DSS profile, a second route is a Floquet certificate. Let \(\mathcal U(P,0)\) be the linearized evolution over one similarity period \(P\), and let \(\mathcal R\) denote the unitary rotation/twist in the DSS recurrence. The corresponding twisted monodromy operator is the one-period evolution composed with the inverse recurrence map. A bound
\[
\|\mathcal M\|_{X\to X}\le\theta<1
\]
on the stable subspace gives geometric decay per period. The exact order of the composition must follow the profile's stated recurrence convention.

Integrating the exact identity over one period gives
\[
\frac12\big(\|E(s_0+P)\|_2^2-\|E(s_0)\|_2^2\big)
+\int_{s_0}^{s_0+P}\mathcal Q_s[E(s)]\,ds=0.
\]
If a perturbation itself obeys the same twisted DSS recurrence, then the rotation is unitary on \(L^2\) and its endpoint norms agree. Its period integral of \(\mathcal Q_s\) must therefore be zero. A strictly coercive stable subspace cannot contain a nonzero exactly recurrent mode; neutral/recurrent modes must be removed or modulated before claiming a gap.

A period-averaged quadratic-form estimate alone is not silently treated as a Floquet contraction: the estimate must control the period map on the chosen subspace.
