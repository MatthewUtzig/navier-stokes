# Alpöge–Buckmaster certificate-to-profile audit
**Audit date:** 2026-12-05  
**Source checkout:** /home/ubuntu/research-upstream/alpoge-buckmaster on ip-10-74-16-152, HEAD ad53419  
**Scope:** read-only comparison of the paper repository README and Lean README. No full Lean build or certificate replay was attempted.

## Findings

### 1. Appendix B numerical certificate is an external proof obligation
The repository README explicitly says that the certificate data whose hash appears in the paper are not included. It also says that the interval-arithmetic computation (128-bit Arb through FLINT) checking Appendix B conditions is neither included in the repository nor formalized in Lean.

This means a clean Lean build, even if later achieved, cannot alone validate the numerical premise. A reproducible certificate bundle and independent interval verifier remain indispensable.

### 2. Formal statement of the Section 7 construction stops at a weak profile
The Lean README says extended_certificate_orbit yields WeakPeriodicSimilarityProfileExists. The paper's Theorem 7.1, by contrast, describes a smooth profile close to the approximate profile, with explicit bounds and prescribed symmetries.

The Lean README explicitly notes that the formal statement records neither closeness to the candidate nor smoothness. The paper obtains smoothness in Proposition 7.11 through the integral formulation and regularity theory (Koch–Nadirashvili–Seregin–Šverák; Chae–Wolf decay result). That exact smoothness-upgrade step is not represented by a corresponding theorem statement in the formal package.

This is a proof-to-formal correspondence difference to audit. It is not, by itself, a contradiction: the formal package may derive the ultimate breakdown conclusion from a weak profile by a different route.

### 3. The formal route to breakdown differs from the paper's stated route
The README states that the library proves a weak profile is a profile for the torus route, while the R^3 route derives BreakdownOnSpace directly from a weak profile. The paper's Theorem 1.1 instead constructs a smooth solution up to finite time with a stated blow-up rate and convergence to the profile; the formal statement's breakdown alternatives are weaker in what they explicitly record (they do not include the rate or convergence).

The Lean README supplies a proposed bridge from the paper's statement to the formal conclusion using viscosity scaling, uniqueness/determination of smooth solutions, and periodic-pressure/Galilean facts. Those bridge facts and their exact hypotheses should be checked against the paper's solution class and the formal theorem statements.

### 4. Appendix B formalization has additional hypotheses and named theorem mapping
The Lean README says the formal certificate definition asks for more than the paper's Section 7 definition, including regularity of approximate profiles, explicit residual-field structure, orthonormality and weights. It lists thirteen differences. It also says Appendix B's paper proof omits written proofs of the multiplier inequality and cell inequalities, which are supplied in Lean.

These differences require a theorem-by-theorem hypothesis map; they should not be summarized as either an automatic match or a proof failure.

## Reproducibility blockers
1. Obtain the exact certificate bytes, canonical serialization, and hash manifest.
2. Obtain the 128-bit Arb/FLINT interval-verification source, dependency versions, and full input/output logs.
3. Re-run interval verification from a clean environment and independently reproduce it with a second implementation.
4. Pin Lean toolchain and Mathlib revisions; rebuild the patched package from a clean checkout after confirming the exact November 20 patch.
5. Enumerate axioms and theorem dependencies for the certificate-to-profile and profile-to-breakdown chain.
6. Construct a correspondence table mapping paper Theorems 1.1, 7.1, Corollary 7.2, Proposition 7.11, and Appendix B Proposition B.14 to the exact Lean declarations and hypotheses.
7. Independently verify the weak-profile-to-smooth-profile regularity upgrade and the R^3/torus routes used by the formalization.

## Conclusion
The repository provides a substantial formal proof library, but the decisive numerical certificate and its interval verification are absent, and the formal Section 7 result is stated at weak-profile level rather than mirroring the paper's smooth-profile/closeness statement. These are concrete audit obligations. The inspected README does not establish that the unforced blow-up claim is false, nor does it provide enough material to independently confirm it.

**Classification:** reproducibility and theorem-correspondence audit; no new blow-up theorem, no refutation, no certificate validation.
