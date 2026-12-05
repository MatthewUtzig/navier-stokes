# NS-03 — Lean theorem correspondence, axioms, and reproducibility audit

**Audit date:** 2026-12-05
**Canonical base SHA:** 3f3febf090f8818756560fc24b22b38c390fd3f0
**Task:** NS-03
**Evidence level:** R1 — static theorem correspondence audit. A clean Lean build and axiom replay are pending.

## Executive result

The formalization contains a conditional route from the certificate hypotheses to a weak periodic similarity profile and then to a nonexistence/breakdown statement for smooth finite-energy Navier–Stokes solutions. It does not encode every quantitative conclusion of the paper's Theorem 1.1: in particular, the explicit \((T-t)^{-1/4}\) \(\dot H^1\) rate and convergence to the profile are not fields of the formal BreakdownOnSpace conclusion.

This distinction does not erase the formal breakdown implication. It defines precisely what the current Lean declarations establish and what remains a paper-level conclusion or an external certificate obligation.

## 1. Theorem 1.1: profile-to-breakdown correspondence

The statement module lean/Challenge.lean defines:

- **PeriodicSimilarityProfileExists:** smooth velocity and pressure profiles, the self-similar equation, divergence-free condition, discrete similarity relation, nontriviality, spatial derivative decay through order two, and pressure-gradient decay.
- **BreakdownOnSpace:** for every positive viscosity, existence of smooth, compactly supported, divergence-free initial data for which no globally smooth solution with uniformly bounded kinetic energy exists.
- **BreakdownOnTorus:** the corresponding periodic-data nonexistence statement.

The formal declarations are:

- Breakdown.breakdown_on_space
- Breakdown.breakdown_on_torus

lean/Solution.lean proves these through breakdownOnSpace_of_profile and Periodic.breakdownOnTorus_of_profile.

The paper's Theorem 1.1 additionally states the constructed solution's finite-time blow-up rate and convergence to the discretely self-similar profile. Those quantitative conclusions are not encoded in BreakdownOnSpace or BreakdownOnTorus. The formalized nonexistence statement is a breakdown result, but it should not be described as a formal verification of the explicit rate or profile-convergence claims.

## 2. Theorem 7.1 and Corollary 7.2: weak-profile route

Breakdown.extended_certificate_orbit in lean/ExtendedCertificateChallenge.lean concludes WeakPeriodicSimilarityProfileExists, not PeriodicSimilarityProfileExists.

The weak-profile predicate records, among other things:

- a nontrivial velocity field with discrete period/isometry relation;
- weak first and second spatial derivatives;
- uniform-in-phase L6 velocity and L2 gradient bounds;
- second derivatives square-integrable over a period;
- the distributional similarity equation tested against divergence-free space-time fields.

There are two distinct downstream routes in the library:

1. The torus route in Breakdown/CertTorus/Main.lean proves periodicLerayProfileExists_of_weak, upgrading the weak profile to the smooth profile predicate, and also proves breakdownOnTorus_of_weak.
2. The whole-space route proves Breakdown.breakdown_on_space_of_weak through Breakdown/Weak/, directly deriving the breakdown statement from the weak profile.

The paper's Theorem 7.1 describes a smooth profile close to the approximate certificate profile. The formal extended_certificate_orbit statement itself records the weaker profile predicate and does not state that quantitative closeness. The library's weak-to-smooth torus result and the direct whole-space breakdown theorem must be kept distinct from the stronger paper-level closeness and rate statements.

## 3. Appendix B: finite-dimensional data to breakdown

lean/CellLayerChallenge.lean and lean/CellLayerTheorems.lean state the CellSystemCondition route. The condition packages seven kinds of finite-dimensional/function data and fifteen conditions. The formal target declarations include:

- Breakdown.CellLayerSystem.breakdownOnSpace_of_cell_system_condition
- Breakdown.CellLayerSystem.breakdownOnTorus_of_cell_system_condition
- Breakdown.CellLayerSystem.breakdownOnSpaceAndTorus_of_cell_system_condition

The corresponding proof implementation is imported by lean/Solution.lean from Breakdown.CellReduction.CellLayerBreakdownClosed.

The top-level Challenge files contain sorry placeholders because they are statement/comparator inputs. They are not the proof implementation. The actual theorem implementations are in Solution.lean and the Breakdown/ library. A reproducible build must compile the default Lake targets and audit the actual theorem declarations, not mistake the intentionally incomplete statement modules for completed proofs.

The Lean README also records two Appendix B statements proved in the formalization but not named in the paper: the multiplier-density statement associated with Proposition B.1 and the one-cell inequalities associated with Proposition B.4.

## 4. Curated axiom audit and clean-build workflow

The Lake package pins Lean 4.33.1 and a specific Mathlib revision. The comparator JSON files use the allowlist:

- propext
- Quot.sound
- Classical.choice

lean/scripts/PrintAxioms.lean lists the curated theorem declarations whose axiom dependencies are to be checked. The new checker:

1. reads every comparator*.json;
2. requires consistent comparator allowlists;
3. verifies every comparator theorem name appears in PrintAxioms.lean;
4. parses the actual Lean #print axioms output;
5. fails if any curated declaration is missing, unexpected, or depends on an axiom outside the allowlist.

This is deliberately a curated theorem audit. A naive audit of every declaration in the Breakdown namespace would also traverse statement modules containing intentional sorry placeholders. The checker does not claim to audit every helper declaration in the project.

The new GitHub Actions workflow:

- builds all default Lake targets from the lean/ package;
- uses the Mathlib cache;
- caps Lake build parallelism and Lean internal threads at two;
- runs the Python parser regression tests;
- runs the curated theorem axiom and comparator-coverage check;
- is path-filtered to Lean package/workflow changes and supports manual dispatch.

The workflow does not run a statement-equivalence comparator for the JSON files. It verifies comparator-target coverage and actual axiom dependencies. An independently executable statement-equivalence check remains a separate reproducibility obligation.

No Lean, Lake, or Elan executable was installed on X48 during this audit. Therefore no local Lean build is claimed; the new workflow is intended to provide the first repeatable clean-environment build and axiom replay.

## 5. External certificate remains a separate blocker

The paper states that the Appendix B certificate is not printed, gives its SHA-256 digest, and says it will be released separately. It also states that the 128-bit Arb/FLINT interval computation checking the certificate is outside the Lean formalization. The repository's Lean build and axiom audit cannot replace either missing artifact.

This remains task NS-01 and must not be marked complete by a successful Lean CI run.

## 6. Validation and remaining obligations

**Performed for this contribution:**

- static inspection of the canonical Lean README, statement modules, solution imports, comparator JSON files, and PrintAxioms.lean;
- independent theorem-scope crosswalk recorded above;
- synthetic parser/policy tests for allowed axioms, forbidden sorryAx, duplicate/malformed output, missing comparator targets, and unexpected declarations.

**Pending:**

1. GitHub Actions clean lake build on the pinned Lean/Mathlib toolchain;
2. actual #print axioms output replay against the curated allowlist;
3. an executable statement-equivalence check for the comparator JSON targets;
4. the external Appendix B certificate and its interval-arithmetic replay;
5. independent review of the paper-to-formalization statement correspondence.

This contribution is R1 until the clean build and actual axiom output pass. It does not establish the full end-to-end blow-up proof and does not change the external certificate status.
