# Alpöge–Buckmaster Lean proof-chain scope audit

**Date:** 2026-12-06  
**Sources inspected:** upstream author repository, lean/README.md, lean/NOTICE, lean/Challenge.lean, lean/ExtendedCertificateChallenge.lean, paper version 20 November 2026.  
**Purpose:** distinguish what is formally proved from what remains an external numerical or analytical obligation.

## 1. Formal theorem interfaces

### Smooth profile interface

In lean/Challenge.lean, PeriodicSimilarityProfileExists requires smooth W and q on R x R3, the pointwise self-similar Navier–Stokes equation, divergence-free W, a nonzero profile, recurrence

\[
W(s+P,y)=R W(s,R^{-1}y)
\]

for a linear isometry R, and uniform decay bounds for derivatives of W through order two and the pressure gradient.

Theorems breakdown_on_space and breakdown_on_torus derive the qualitative breakdown statements from this smooth-profile hypothesis.

### Weak profile interface

The same file defines WeakPeriodicSimilarityProfileExists. It records:
- W uniformly bounded in L6 over similarity time;
- a weak first derivative G uniformly bounded in L2;
- a weak second derivative H square-integrable over one time period;
- the similarity equation in the distributional/test-field formulation;
- the relative-DSS recurrence;
- nontriviality.

The theorem breakdown_on_space_of_weak derives BreakdownOnSpace directly from this weak-profile hypothesis.

### Certificate interface

lean/ExtendedCertificateChallenge.lean defines ExtendedCertificateData and IsExtendedCertificate. The theorem

\[
\texttt{extended\_certificate\_orbit}:
\texttt{ExtendedCertificateHypothesis}
\to\texttt{WeakPeriodicSimilarityProfileExists}
\]

returns a weak profile, not a smooth profile.

The Appendix B data are formalized through CellLayerChallenge.lean and CellLayerTheorems.lean. The NOTICE says those data imply a certificate and then the weak profile and breakdown conclusions.

## 2. Precisely documented difference from the paper

The upstream lean/README.md explicitly states:

1. The paper's Theorem 7.1 says the solution near the approximate profile is a smooth profile, with the identity isometry, explicit proximity bounds, and prescribed symmetries.
2. The formal statement stops at a weak profile. It records neither closeness to the candidate nor smoothness.
3. The paper obtains smoothness in Proposition 7.11 by regularity theory (Koch–Nadirashvili–Seregin–Šverák) and obtains profile decay through Chae–Wolf.
4. This smoothness upgrade is not a statement in the formalization.
5. On R3, the formalization derives BreakdownOnSpace directly from a weak profile, without passing through a smooth profile.
6. For the torus, the library proves a weak-to-profile result (Breakdown.FarField.periodicLerayProfileExists_of_weak) and uses it.
7. Both routes reach the qualitative conclusions of Corollary 7.2.

The README also says that the formal certificate definition differs from the paper's definition in thirteen ways and that the formal certificate asks at least as much as the paper in several respects. This is a definition comparison, not a machine-checked equivalence of the two certificate definitions.

## 3. What the formalization does not contain

The author repository README and Lean README explicitly say:
- no certificate data are included;
- the SHA-256 fingerprint in the paper is not enough to reproduce the numerical verification;
- the interval-arithmetic computation checking Appendix B is external to the Lean package;
- the formalization does not include the paper's quantitative rate and convergence statements of Theorem 1.1;
- the formalization does not include the Proposition 7.11 smoothness-upgrade step.

The formal theorem BreakdownOnSpace says that for every viscosity there exist smooth compactly supported divergence-free data for which no globally smooth bounded-energy solution exists. It does not itself encode the explicit finite blow-up time, the two-sided \((T-t)^{-1/4}\) gradient rate, or the strong tracking estimate.

Theorem 1.1 in the paper supplies the latter quantitative conclusions analytically; the separate strong-H1 audit in this repository derives the rate from the stated tracking estimate.

## 4. Correct interpretation

The formalization is not a full formal verification of every analytical and numerical step in the paper's claimed construction. It does formally verify a substantial abstract chain:

\[
\text{formal Appendix-B certificate hypotheses}
\Longrightarrow
\text{weak DSS profile}
\Longrightarrow
\text{qualitative breakdown conclusion}.
\]

The paper supplies additional analytical steps and quantitative conclusions, and the numerical certificate plus its interval verifier are separate external artifacts.

This distinction does not show that the paper is wrong. It identifies exactly which obligations have machine-checked proofs in the published Lean package and which remain supported by the paper's analysis or external computation.

## 5. Priority verification plan

1. Obtain the certificate bytes and independently verify the published SHA-256.
2. Obtain the full external interval verifier, exact Arb/FLINT versions, all interval inputs and build instructions.
3. Reproduce every Appendix B inequality independently with outward-rounded arithmetic.
4. Compare the paper's certificate definition and the Lean IsExtendedCertificate definition clause-by-clause, retaining the README's thirteen differences as explicit proof obligations.
5. Independently audit Proposition 7.11: weak solution to smooth profile, decay upgrade, pressure regularity, recurrence and symmetry preservation.
6. Formalize the missing proximity/smoothness conclusions if full paper-to-Lean equivalence is a project goal.
7. Formalize the quantitative Theorem 1.1 conclusions, including strong \(\dot H^1\) tracking and the \((T-t)^{-1/4}\) rate.

## 6. Integrity statement

This note is a source-level audit of the public Lean package and its README, not a reproduction of the numerical certificate. No certificate bytes, interval verifier, or independent proof of profile existence were obtained in this session.


## 7. Proof wrappers and build reproducibility

Inspection of upstream lean/Solution.lean confirms the public wrappers:
- extended_certificate_breakdown_on_space applies breakdown_on_space_of_weak to extended_certificate_orbit;
- extended_certificate_breakdown_on_torus applies the corresponding weak-to-torus breakdown result.

The upstream README also states that the 20 November patched package was not rebuilt when the repository was assembled. The package pins Lean v4.33.1 and Mathlib and describes a roughly 2,270-file / 600,000-line library; a full build needs substantial memory and time. Thus the theorem statements and proof source are published, but a fresh successful build of the patched snapshot is not claimed by the repository README.

This creates an additional reproducibility gate: obtain the exact pinned environment, rebuild the patched package, and run every comparator before treating the formal artifact as independently reproduced.
