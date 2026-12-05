# Formal transfer-space bridge to DSS local energy-class tracking

**Date:** 2026-12-05
**Status:** analytic completion bridge derived from existing formalization primitives; the completion lemma still needs an explicit Lean theorem.
**Parents:** DSS_ENERGY_CLASS_PHASE_OVERLAP_END_TO_END_20261205.md, SELF_SIMILAR_DOT_H1_TRACKING_CRITERION.md, and the Breakdown.Freq realization.

## 1. The formal transfer estimate

The transfer framework defines Breakdown.TransferHolds in lean/Breakdown/Base/Framework.lean. The theorem transferHolds_of_dichotomy in Breakdown/Transfer/Exports.lean supplies it from the profile dichotomy hypotheses, and Breakdown/Weak/OrbitBreakdown.lean uses that transfer estimate in the breakdown argument. In the realized Breakdown.Freq framework it gives, for some C>0 and kappa>0,

\[
\left\|D_{1-t}u(t)-w\!\left(-\log(1-t)\right)\right\|_X
\le C(1-t)^\kappa,\qquad 0\le t<1.
\tag{1}
\]

Put s=-log(1-t), so 1-t=e^{-s}, and define

\[
z(s):=D_{e^{-s}}u(1-e^{-s})-w(s)\in X.
\]

Then

\[
\boxed{\|z(s)\|_X\le C e^{-\kappa s}.}
\tag{2}
\]

The relevant formal ingredients are:

- TestDense and TestSpanSpec: the divergence-free test-field span is dense in X, and its elements have test-field representatives.
- EmbedLinear and EmbedNorm: on test/decay fields, the embedding is linear and its X-norm is exactly the full gradient L2 norm.
- VelocityDecay: the velocity realization agrees with the underlying test/decay field.
- VelocityExists: the velocity map V:X to L6(R3) is a bounded linear extension.
- PartialNormLe: the formal partial-derivative operators are bounded by the X-norm.

In particular, the X-norm is not an arbitrary perturbation norm: it is the completion of the gradient norm on the dense divergence-free test fields.

## 2. Completion lemma: X realizes homogeneous H1

**Lemma (homogeneous-H1 realization).** For every x in X, the velocity representative Vx in L6(R3) belongs to dot-H1(R3), and

\[
\boxed{\|\nabla Vx\|_{L^2(\mathbb R^3)}=\|x\|_X.}
\tag{3}
\]

**Proof.** Choose x_m in testSpan with x_m to x in X. By TestSpanSpec, choose divergence-free test fields phi_m with embedX(phi_m)=x_m. By VelocityDecay, Vx_m=phi_m in L6. By EmbedNorm,

\[
\|\nabla\phi_m-\nabla\phi_\ell\|_2
=\|\operatorname{embedX}(\phi_m-\phi_\ell)\|_X
=\|x_m-x_\ell\|_X.
\]

Here the difference remains a test field and EmbedLinear identifies its embedding. Thus nabla phi_m is Cauchy in L2. Since V is bounded, phi_m=Vx_m to Vx in L6, hence in L2_loc. The L2_loc limit of the gradients is therefore the distributional gradient of Vx. Passing to the limit in the norm identity gives (3). QED.

The only step not yet packaged as a named Lean theorem is the standard closedness of the distributional derivative under L6_loc x L2_loc convergence. The existing TestDense, TestSpanSpec, VelocityDecay, EmbedLinear, and EmbedNorm hypotheses provide the dense sequence and its exact norm identity. PartialNormLe supplies an independent operator-level gradient bound.

## 3. TransferHolds gives global dot-H1 tracking

Let E(s):=Vz(s), the velocity realization of the rescaled transfer error. Combining (2) and (3),

\[
\boxed{\|\nabla E(s)\|_2\le C e^{-\kappa s}.}
\tag{4}
\]

The Sobolev estimate GradSixDecay gives a constant S such that

\[
\boxed{\|E(s)\|_6\le SC e^{-\kappa s}.}
\tag{5}
\]

Thus the stronger tracking estimate (19) in the phase-overlap note is supplied at the abstract transfer-space level, once the completion lemma and the velocity/similarity identification are made explicit. This is global homogeneous-H1 tracking; it is stronger than the local L2_s H1_x bounds required there.

## 4. Explicit local period budgets

Fix R>=1, let I_n=[s0+nP,s0+(n+1)P], and write V_R=|B_{2R}|. Holder and (5) give

\[
\|E(s)\|_{L^2(B_{2R})}^2
\le V_R^{2/3}S^2C^2e^{-2\kappa s}.
\]

The global gradient bound (4) gives

\[
\|E(s)\|_{H^1(B_{2R})}^2
\le \left(1+V_R^{2/3}S^2\right)C^2e^{-2\kappa s}.
\]

Therefore the two moments in equations (9)-(10) of the phase-overlap theorem satisfy

\[
\boxed{
A_n(R)\le P V_R^{2/3}S^2C^2e^{-2\kappa(s_0+nP)}
}
\tag{6}
\]

and

\[
\boxed{
B_n(R)\le P\left(1+V_R^{2/3}S^2\right)C^2e^{-2\kappa(s_0+nP)}.
}
\tag{7}
\]

Consequently A_n(R) to 0, B_n(R) to 0, and sup_n B_n(R)<infinity. So the local energy-class tracking assumptions of DSS_ENERGY_CLASS_PHASE_OVERLAP_END_TO_END_20261205.md follow from the formal transfer estimate. In fact, both local period budgets decay exponentially.

## 5. Consequence for the phase-overlap blow-up gate

Assume the profile hypotheses, logarithmic L3-tail, pointwise r^{-1} envelope, and exact physical similarity reconstruction in the phase-overlap theorem. Instantiate its U-W error by E=Vz. Equations (6)-(7) verify its local tracking assumptions, so the phase-overlap argument gives

\[
\operatorname*{ess\,sup}_{t\in(T-\varepsilon,T)}
\|u(t)\|_{L^3(\mathbb R^3)}=\infty
\]

provided the reconstructed physical solution is a suitable weak solution with finite-energy data and is smooth for every t<T.

This also supplies the global dot-H1-tracking premise in SELF_SIMILAR_DOT_H1_TRACKING_CRITERION.md, conditional on the same velocity realization.

## 6. What this closes and what remains

**Closed at the analytic transfer level:** the local energy-class tracking moments (9)-(10) are consequences of the formal transfer estimate, rather than an independent stable-manifold estimate to be guessed or added.

**Still required before claiming a complete blow-up theorem:**

1. Add and compile the Lean completion theorem identifying the velocity realization of every x in X with a dot-H1 field and proving (3).
2. Explicitly identify Vz(s) with the physical rescaled velocity difference U(s)-W(s) in the reconstructed solution.
3. Establish that the constructed mild solution has the required finite-energy/suitable-weak realization and is smooth on every compact subinterval t<T. The current Breakdown.Freq statements include MildOfWeak; do not silently infer its converse.
4. Independently certify the nonzero profile and its velocity, derivative, pressure, and radial-energy hypotheses.
5. Reconcile the paper's Theorem 1.1, the numerical certificate, and the Lean BreakdownOnSpace statement.

This bridge does not certify the numerical profile, prove the suitable-weak-solution hypotheses, or establish an unconditional Navier-Stokes blow-up theorem. It removes a specific gap in the conditional profile-to-physical-solution implication and makes the remaining gates more precise.

## 7. Exact-rational period-budget check

The companion checker treats q in (0,1) as a certified rational upper bound for e^{-2 kappa P}, and A0,B0 as rational upper bounds for the first-period moments. It verifies

\[
A_n\le A_0q^n,\qquad B_n\le B_0q^n,
\]

and the exact sufficient condition

\[
4C_{\rm loc}^2A_0B_0q^{2n}
\le \delta^2\eta^4
\]

which implies that the bad-time set in the phase-overlap proof has measure at most delta/2. The checker validates only this scalar geometric-budget algebra; it does not certify C,S,kappa, the profile, or the PDE solution.

Run: python3 research/check_dss_transfer_h1_phase_overlap.py.

