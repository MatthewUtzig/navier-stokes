# Independent report on the Alpöge–Buckmaster Lean rebuild

**Date:** 2026-12-06  
**Status:** third-party source-level report recorded in the authors' public PR #4 discussion. It has not been reproduced on our constrained X48 during this session. It covers the Lean proof package only, not the numerical Appendix B certificate.

## Reported results

A reviewer comment on the authors' README axiom-check pull request reports:
- Lean 4.33.1 and the pinned Mathlib revision;
- a retained build log with success across 10,987 jobs;
- six `comparator*.json` runs exiting 0 with “Your solution is okay!”;
- a separate `loadExts := false` walk over the 27 theorem dependency closures, reaching up to 109,868 constants for one theorem;
- only `propext`, `Classical.choice`, and `Quot.sound` reported as axioms;
- 59 opaque constants with Mathlib wrapper or Lean core names, and none in `Breakdown.*`.

The same reviewer explicitly states that the numerical Appendix B certificate was outside the scope of these runs.

Sources:
- Authors' PR #4 and reviewer comments (29 Nov and 2 Dec): https://github.com/tristanbuckmaster/navier-stokes/pull/4
- Authors' Lean source snapshot: https://github.com/tristanbuckmaster/navier-stokes/tree/ad53419de079eb8f95f60313473374624a348546

## Updated evidence classification

| Component | Evidence status |
|---|---|
| Lean package build | Third-party reviewer reports successful 10,987-job build |
| Six statement/proof comparator checks | Third-party reviewer reports all six passed |
| Axiom report for 27 theorems | Third-party reviewer reports only standard Lean axioms |
| Opaque dependency walk | Third-party reviewer reports no opaque declarations in `Breakdown.*` |
| Reproduction by this research session | Not performed |
| Certificate bytes and canonical hash contract | Still unavailable / underspecified in inspected primary sources |
| Arb/FLINT interval verifier | Still not released by the authors' repository snapshot |
| Appendix B.1 cross-plane joins | Paper/Lean specification gap remains; actual certificate join values unavailable |
| Full certificate-to-profile numerical proof | Not independently verified |

## Consequence

The Lean proof library now has meaningful third-party build/comparator/axiom evidence. Do not continue describing the entire Lean package as wholly unbuilt. The remaining bottleneck is not simply “Lean has not been compiled”: it is the unreleased certificate, the verifier and serialization contract, the paper/Lean hypothesis discrepancies (especially the cross-plane joins in Appendix B.1), and the unverified weak-profile-to-smooth-profile bridge and theorem correspondence.

A successful Lean build does not certify external numerical data that are not present in the repository.
