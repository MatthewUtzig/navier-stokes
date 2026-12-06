# Exact pressure-aware cutoff commutator for the DSS error equation

Date: 2026-12-06  
Status: exact algebraic identity; estimates remain conditional.

## 1. Purpose

Multiplying a divergence-free error equation by a spatial cutoff does not produce a divergence-free Stokes unknown, and localizing the pressure creates an annular commutator. Both terms must be retained in a maximal-regularity argument.

## 2. Abstract error equation

Let E(t,x) be smooth, Q its pressure difference, F a smooth matrix field, and G a source on a space-time cylinder. Assume
\[
\partial_t E-\nu\Delta E+\nabla Q=-\operatorname{div}F+G,
\qquad \operatorname{div}E=0,
\]
with (div F)_i=\partial_jF_{ij}. Let χ(x) be a smooth spatial cutoff, Z=χE and q=χQ.

## 3. Exact localized equation

Product rules give
\[
\boxed{
\begin{aligned}
\partial_t Z-\nu\Delta Z+\nabla q
={}&-\operatorname{div}(\chi F)+(\nabla\chi)\!\cdot F+\chi G\\
&-2\nu(\nabla\chi\!\cdot\nabla)E
-\nu(\Delta\chi)E+Q\nabla\chi .
\end{aligned}}
\]
Here [(∇χ)·F]_i=(∂_jχ)F_{ij} and [(∇χ·∇)E]_i=(∂_jχ)(∂_jE_i).

Indeed,
- Δ(χE)=χΔE+2(∂_jχ)(∂_jE)+(Δχ)E;
- ∇(χQ)=χ∇Q+Q∇χ;
- χ div F=div(χF)−(∇χ)·F.

The term Q∇χ is the pressure-cutoff commutator. It is supported on the cutoff annulus and cannot be dropped. The divergence-form rewrite is important for negative-Sobolev forcing estimates.

## 4. Divergence defect

Even when div E=0,
\[
\boxed{\operatorname{div}(\chi E)=\nabla\chi\cdot E.}
\]
Thus Z is not a solenoidal Stokes unknown unless E·∇χ vanishes. A Bogovskii or other divergence correction on the annulus introduces additional terms and requires its own geometric and mean-zero hypotheses. Multiplication by χ does not commute with the nonlocal Leray projector.

## 5. Maximal-regularity forcing budget

For χ supported in B_{2R} and equal to one on B_R, any localized estimate must account for:
1. div(χF), with F=E⊗U+W⊗E in the DSS error application;
2. (∇χ)·F on the annulus;
3. Q∇χ on the annulus, with a consistent pressure gauge;
4. 2ν(∇χ·∇)E and ν(Δχ)E;
5. χG, including the full approximate-profile residual if W is not exact;
6. the divergence defect ∇χ·E and the correction needed to restore solenoidality;
7. uniformity as R→∞ if a global H^{1+δ}(R³) conclusion is claimed.

Local interior estimates may follow from local coefficient and pressure bounds. Global estimates additionally need a uniform far-field tail argument. Neither follows from L² tracking of E alone.

## 6. Consequence for the blow-up programme

This identity sharpens the missing step in the proposed route from L² similarity-profile tracking to H¹ tracking and then to physical gradient blow-up. The pressure annulus term and divergence defect are separate obligations. An argument estimating only the localized nonlinear tensor and viscous commutators is incomplete.

The identity proves no profile existence, no uniform forcing bound, and no blow-up. It is a necessary bookkeeping lemma for any parabolic smoothing upgrade.

## 7. Verification

The companion checker evaluates both sides exactly over rational-coefficient sparse polynomials in (t,x₁,x₂,x₃), including the divergence product rule. It is an algebraic regression check, not an analytic estimate or a proof about Navier–Stokes solutions.
