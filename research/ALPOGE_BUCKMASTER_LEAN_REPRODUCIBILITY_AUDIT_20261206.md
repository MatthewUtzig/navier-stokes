# Source-level reproducibility audit of the Alpöge–Buckmaster Lean package

**Date:** 2026-12-06  
**Status:** read-only repository audit; no Lean build attempted.

## 1. Pinned source snapshot

The locally retained authors' checkout is clean at commit \`ad53419\` (same as \`origin/main\`). Its README identifies Lean 4.33.1 and a Mathlib dependency pinned in \`lean/lakefile.toml\` at commit \`0df444a360eaa60ab8c11dca51a86af692955474\`.

The package's default Lake targets include the statement modules, \`CellLayerTheorems\`, and \`Solution\`. The repository README explicitly warns that a full build spans about 2,270 files / 600,000 lines and requires substantial memory and time. No build was run in this audit.

## 2. Certificate boundary confirmed

The authors' README states that the repository contains no numerical certificate data. It gives the certificate hash but says the certificate is to be released. It also states that the 128-bit Arb/FLINT interval-arithmetic computation verifying Appendix B is not included.

A read-only filename scan of the retained checkout found no certificate payload, interval-verifier source, Arb/FLINT checker, or numerical input bundle. This confirms only the contents of this pinned checkout; it does not establish that no later private or external release exists.

**Consequence:** a successful Lean build of this snapshot cannot, by itself, verify that the missing numerical data satisfy the Appendix B inequalities.

## 3. What the comparators actually provide

The package includes declarative \`comparator*.json\` files listing:
- a challenge/statement module;
- the \`Solution\` module;
- theorem names whose types are intended to agree;
- the permitted axiom set \`propext\`, \`Quot.sound\`, and \`Classical.choice\`.

The only tracked script under \`lean/scripts/\` is \`PrintAxioms.lean\`. A repository-wide search found references to the comparator JSON in the README and the JSON files themselves, but no tracked comparator runner that parses those JSON files, compares elaborated theorem types, and enforces the declared axiom allowlist.

This is not a defect in the Lean proofs. It is a reproducibility boundary: an independent audit must supply or identify the comparator harness rather than treating the JSON declarations as self-executing checks.

## 4. Statement-to-paper distinctions recorded by the authors

The Lean README makes several distinctions that should be carried into every downstream claim:

1. Theorem 1.1's paper statement gives the finite-time blow-up rate and convergence to the profile. The corresponding formal \`BreakdownOnSpace\` statement instead excludes global smooth bounded-energy continuation; it does not encode that quantitative rate or convergence.
2. The formal profile hypothesis asks for derivative and pressure-gradient bounds in addition to the displayed velocity decay. The README explains these as consequences of interior and pressure estimates, but that bridge must be checked in the formal library and against the exact paper hypotheses.
3. The certificate-to-profile formal statement concludes with a weak profile. The paper's route includes a smoothness step (Proposition 7.11); the formal README describes the library route that converts a weak profile into the breakdown conclusion and notes that closeness/smoothness details are not recorded in the formal conclusion.
4. The formal certificate definition is stronger/different from the paper's Appendix B description in thirteen listed ways, according to the authors' own comparison.
5. The paper proves two Appendix B statements in prose; the Lean library proves corresponding formal obligations (including the multiplier inequality and cell inequalities).

These are not automatically mathematical gaps. They are exact correspondence obligations: the hypotheses and conclusions must be compared, not inferred from a matching theorem name.

## 5. Fail-closed independent verification sequence

Before treating the computational part as independently reproduced:

1. Pin the authors' commit, paper hash, Lean toolchain, Mathlib commit, and all package hashes.
2. Obtain the released certificate payload and reproduce its published SHA-256.
3. Obtain the original interval verifier or independently implement the full Appendix B checker with outward-rounded Arb/FLINT intervals.
4. Check every cell, harmonic, join/interface, matrix, inverse/nonsingularity, and global inequality with strict interval margins.
5. Clean-build all relevant Lean targets from the pinned dependency graph.
6. Run a separately reviewed theorem-type comparator for every listed comparator JSON, and check the axiom allowlist from elaborated declarations.
7. Reconcile the paper/Lean differences above with explicit lemmas and hypotheses; do not silently upgrade the formal conclusion to the paper's quantitative statement.

## 6. Operational scope

This was a read-only source audit. No source in the authors' repository was modified, no certificate was fabricated, and no full Lean build was attempted. The certificate and verifier remain the highest-priority missing artifacts.