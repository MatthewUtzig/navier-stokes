

### 2026-12-06 DSS leading-tail and axisymmetric Type-I obstructions

- `DSS_NONZERO_LEADING_TAIL_ANNULAR_L3_DIVERGENCE_20261206.md` proves a conditional quantitative lower bound: a nonzero (r^{-1}) leading angular coefficient with a uniform (L^3(S^2)) remainder forces more than (a_0^3/12) of (L^3)-mass on each dyadic annulus. This blocks a uniform strong-(L^3)/ESS endpoint argument under those hypotheses; it does not establish that the Alpöge–Buckmaster profile has such a coefficient.
- `AXISYMMETRIC_DSS_WEAK_L3_TYPE1_NO_GO_20261206.md` combines exact critical weak-(L^3) scaling, DSS recurrence, and Ożański–Palasek (2023), Theorem 1.1 / Corollary 1.2, to exclude nontrivial classical axisymmetric periodic DSS profiles with a uniform (C/(1+|y|)) Type-I envelope. This is an axisymmetric-class no-go only; the primary non-axisymmetric blow-up question remains open.


### 2026-12-06 Alpöge–Buckmaster proof-chain source audit

- `ALPOGE_BUCKMASTER_PAPER_LEAN_CORRESPONDENCE_AUDIT_20261206.md` pins the authors' 20 Nov 2026 repository snapshot and Lean/Mathlib revisions; separates Theorem 1.1's quantitative blow-up-rate/profile-convergence conclusions from the formal global nonexistence statements; records the weak-profile-to-smooth-profile gap around Proposition 7.11; and lists the certificate-definition correspondence and Appendix B formal-only obligations. The certificate bytes and external Arb/FLINT verifier remain absent, and no Lean rebuild or independent certificate verification is claimed.


### 2026-12-06 Alpöge–Buckmaster certificate reproducibility audit

- `ALPOGE_BUCKMASTER_CERTIFICATE_AND_VERIFIER_AUDIT_20261206.md` records that the authors' 64-hex certificate fingerprint lacks a published algorithm/serialization/file manifest in the inspected primary sources, and audits the public third-party verifier's documented coverage gaps, trusted `V_invertible` flag, presence-only tree check, and float-based interval equality hazard. No real certificate or python-flint replay is available; this is a verifier audit, not a refutation of the theorem.


### 2026-12-06 DSS solenoidal localization

- `NS07_RADIAL_HOMOTOPY_SOLENOIDAL_CUTOFF_20261206_GPT62.md` gives an explicit radial Poincare-homotopy vector potential for a smooth divergence-free `1/r` DSS tail. It constructs a compactly supported solenoidal cutoff agreeing on `B_R`, with `||W_R-W||_{dot H^1}=O(R^-1/2)`, `||W_R||_2^2=O(R)`, and conditional local pressure/heat-tail bounds. This is an R1 localization lemma under pointwise profile-tail assumptions, not profile existence or blow-up.
- Regression: `test_ns07_radial_homotopy_cutoff_20261206.py`; four tests passed in normal, `-O`, and `-OO` modes.
