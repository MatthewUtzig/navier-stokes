# Lean-to-enstrophy bridge for periodic similarity profiles

**Date:** 2026-12-05
**Status:** proof-correspondence audit; conditional analytical reduction, not a new blow-up theorem.

## 1. Target

The conditional lemma in `NONTRIVIAL_DSS_PROFILE_UNIFORM_LOCAL_ENSTROPHY.md` assumes:
1. a smooth divergence-free unforced similarity profile;
2. relative periodicity up to an orthogonal map;
3. `Omega = curl W` continuous into spatial `L2`;
4. spatially uniform bounded strain on compact similarity-time intervals;
5. `W(s)` in `L6(R3)`;
6. a justified vorticity enstrophy identity.

This note checks which assumptions are already consequences of the repository's Lean profile interface and isolates the remaining analytical bridge.

## 2. Exact Lean source correspondence

The relevant source is `lean/Breakdown/Defs.lean`, definition `PeriodicSimilarityProfileExists`, and `lean/Breakdown/Profile/StatementsSlice.lean`, structure `IsSimilarityProfile`.

| Enstrophy-lemma hypothesis | Existing profile-interface field | Consequence |
|---|---|---|
| Joint smoothness | `ContDiff ℝ ∞ (fun z => W z.1 z.2)` | Classical derivatives and the pointwise curl equation are defined |
| Unforced profile PDE | `SimilarityResidual W q s y = 0` | Rescaled momentum equation |
| Incompressibility | `divergenceAt (W s) y = 0` | Curl removes pressure and transport is divergence-free |
| Relative periodicity | `W (s+P) y = R (W s (R.symm y))` | Orthogonal invariance gives `B(s+P)=B(s)` |
| Nontriviality | `∃ s y, W s y ≠ 0` | Contradicts the conclusion `W ≡ 0` |
| Velocity tail | `decay ... j=0` | Uniform `O((1+r)^-1)`, hence spatial `L6` |
| Gradient tail | `decay ... j=1` | Uniform `O((1+r)^-2)`; strain is uniformly bounded and vorticity is in `L2` |
| Hessian tail | `decay ... j=2` | Uniform `O((1+r)^-3)`; spatial derivative of vorticity is in `L2` |
| Pressure gradient tail | `decay_pressure` | Not needed for the curl/enstrophy identity; pressure disappears after taking curl |

The separate theorem `sliceGradientContinuous_holds` in `lean/Breakdown/Profile/SliceContinuity.lean` proves continuity of the spatial gradient in the squared-integral norm by dominated convergence. Since curl is a fixed linear combination of first derivatives, this supplies `s ↦ Omega(s)` continuous into `L2`. This is stronger than merely pointwise smoothness.

Thus, modulo the enstrophy identity and its cutoff justification, the existing strong profile interface supplies all the functional hypotheses used by the nontrivial-profile lemma. No additional decay assumption should be silently added.

## 3. Vorticity equation and sign audit

Taking curl of the zero-residual profile equation gives
\[
\partial_s\Omega-\nu\Delta\Omega
+(W+\tfrac12 y)\cdot\nabla\Omega
-(\Omega\cdot\nabla)W+\Omega=0.
\]
The final coefficient is `+Omega`: curl of `(1/2)W` contributes `(1/2)Omega`, while curl of `(1/2)(y·grad W)` contributes `(1/2)(y·grad Omega + Omega)`.

Pairing with `Omega` gives
\[
\frac12 B'(s)+\nu A(s)-G(s)+\frac14B(s)=0,
\]
where `B=||Omega||_2^2`, `A=||grad Omega||_2^2`, and `G=∫ Omega·S Omega`. In particular,
\[
B'(s)\le (2\|S(s)\|_\infty-\tfrac12)B(s).
\]
The `1/4` in the enstrophy identity is the net drift coefficient: `-3/4 B` from the spatial drift pairing plus `+B` from the explicit `+Omega` term.

## 4. Cutoff justification required before formal promotion

The profile decay fields imply, uniformly in similarity time:
- `W=O(r^-1)`;
- `grad W=O(r^-2)`, hence `Omega=O(r^-2)`;
- `D²W=O(r^-3)`, hence `grad Omega=O(r^-3)`.

Use a smooth radial cutoff `chi_R` equal to one on `B_R`, supported in `B_(2R)`, with `|grad chi_R| <= c/R`. Pair the vorticity equation with `chi_R² Omega`. The diffusion boundary term is bounded by a constant times
\[
R^{-1}\int_{R<|y|<2R}|\Omega|\,|\nabla\Omega|\,dy=O(R^{-3}).
\]
The similarity-drift boundary term is bounded by
\[
R^{-1}\int_{R<|y|<2R}|y|\,|\Omega|^2\,dy=O(R^{-1}).
\]
The nonlinear transport boundary term is smaller, since `W=O(R^-1)`. The stretching term is integrable because `|S||Omega|²=O(r^-6)`. These estimates vanish or converge as `R→∞`; the exact constants can be tracked from the profile decay constant and cutoff derivative bound.

For a complete proof, also justify the time differentiation of `B(s)` (or first state the identity in distributional/absolutely-continuous form) using the vorticity equation in `L2` or `H^-1`, and then recover the pointwise differential inequality. Joint smoothness alone is not a substitute for this integrability argument.

## 5. Consequence and remaining gap

Once the enstrophy identity is established, the argument is short:
1. If `B(s0)=0`, Gronwall forces `B(s)=0` for all `s>=s0`.
2. Relative periodicity transports zero enstrophy to every earlier phase.
3. Thus `Omega≡0`; divergence-free plus curl-free makes each spatial component harmonic.
4. The `L6` tail forces the harmonic field to vanish.
5. This contradicts the profile nontriviality field.
6. Therefore `B(s)>0` for all `s`; continuity and relative periodicity give `B_* = min_[0,P] B(s)>0`.

Combined with `DSS_EXPLICIT_LOCAL_ENSTROPHY_RADIUS.md`, a certified lower bound for `B_*` and the vorticity tail constant yield an explicit local gradient lower bound.

**Remaining formalization target:** encode the curl equation, cutoff energy identity, and orthogonal-periodic enstrophy invariance as a theorem whose hypotheses are exactly those in `PeriodicSimilarityProfileExists`. The current Lean profile declarations and orbit bridge do not themselves contain this enstrophy theorem. Do not claim that the local-enstrophy lemma is already Lean-verified.

**Classification:** the profile interface already supplies the smoothness, decay, incompressibility, nontriviality, relative periodicity, and `L2)-continuity inputs. The enstrophy identity/cutoff argument remains an analytical proof obligation.
