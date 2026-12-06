# Alpöge–Buckmaster paper / Lean source-correspondence audit

**Audit date:** 2026-12-06  
**Source snapshot:** authors' repository commit `ad53419de079eb8f95f60313473374624a348546`; paper version dated 2026-11-20 (79 pages); Lean v4.33.1; Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`.  
**Status:** source-level audit from the authors' own README, Lean README, NOTICE and lakefile. No Lean build, certificate replay, or independent verification is claimed.

## 1. Current artifact state

The authors' repository README says it contains the 79-page paper and Lean package, but **contains no numerical certificate data and no interval-arithmetic verifier**. The certificate hash is stated in the paper/submission record; the paper says the certificate will be released. The README also says the patched Lean package was not rebuilt when the repository snapshot was assembled.

The Lean README says a full build covers roughly 2,270 files / 600,000 lines and requires substantial memory and time. Its declared toolchain and Mathlib revision are pinned above. The README's suggested build path is `lake exe cache get` followed by `lake build`; this is not a reason to run it on the currently storage- and load-constrained X48.

**Consequence:** the public source snapshot still does not permit independent certificate verification. Do not treat a paper hash, source-level Lean review, or successful build of an unpatched revision as numerical certificate verification.

## 2. Theorem 1.1: paper conclusion versus formal statement

The authors' Lean README identifies `Challenge.lean` declarations `breakdown_on_space` and `breakdown_on_torus`. Their common hypothesis is `PeriodicSimilarityProfileExists`: smooth profile velocity and pressure, divergence-free velocity, nonzero profile, and recurrence
[
W(s+P,y)=R W(s,R^{-1}y)
]
for a period and linear isometry (possibly orientation-reversing).

The formal hypothesis asks for more explicit decay than the paper's displayed profile bound: it includes
[
|\nabla^j W(s,y)|\le C(1+|y|)^{-1-j},\quad j=0,1,2,
\qquad |\nabla q(s,y)|\le C(1+|y|)^{-3}.
]
The Lean README says the derivative bounds follow from the velocity bound by an interior estimate (paper Remark 1.2), and the pressure-gradient bound is a standard consequence of the profile equation.

The formal conclusions are global nonexistence statements for smooth bounded-energy solutions (space) and smooth periodic-velocity solutions (torus), for the corresponding smooth initial data. The paper's Theorem 1.1 states more about the constructed solution: it is smooth up to a finite time, blows up at the rate
[
\|\nabla u(t)\|_{L^2}\asymp (T-t)^{-1/4},
]
and converges to the profile in similarity variables. Those quantitative rate and convergence conclusions are **not** encoded in the formal theorem statements described by the README.

The formal proof also spells out the passage from the paper's theorem to global nonexistence using viscosity scaling and uniqueness/regularity facts (including Tao's results). The paper does not write out that passage in the same form.

## 3. Theorem 7.1 / Corollary 7.2: the weak-profile gap

The authors' Lean README identifies:
- `ExtendedCertificateChallenge.lean`: `extended_certificate_orbit`;
- `CertificateChallenge.lean`: the earlier `certificate_orbit`.

The formal conclusion is existence of a **weak periodic-similarity profile**. In the README's description, this weak profile has uniform-in-(s) (L^6) velocity and (L^2) gradient bounds, second derivatives square-integrable over one period, distributional profile equation tested against divergence-free fields, recurrence up to an isometry, and nontriviality.

The authors explicitly identify a paper/formalization difference: the formal statement stops at a weak profile. It does not state the paper's closeness of the constructed profile to the approximate candidate or the smoothness conclusion. The paper supplies the smoothness in Proposition 7.11: integral formulation, regularity theory of Koch–Nadirashvili–Seregin–Šverák, and decay via Chae–Wolf. The Lean library proves a weak-profile-to-profile theorem for the torus and obtains the space breakdown conclusion directly from the weak profile.

**Audit obligation:** the paper's Proposition 7.11 and the weak-profile-to-smooth-profile passage must be checked as a standalone analytical argument, with exact hypotheses and decay. Do not silently identify the weak profile in the formal statement with the smooth profile used in the paper's blow-up-rate/convergence conclusions.

## 4. Certificate definition and Appendix B

The Lean README states that the formal certificate asks at least as much as the paper's definition in Sections 7.1–7.3 and records thirteen differences between the definitions. The README gives examples, not a full enumerated list:
- formal approximate profiles are continuously differentiable in all variables;
- a weak second derivative has an additional decay bound;
- the residual is one explicit field;
- the auxiliary fields (e_k) are orthonormal with weights.

Do not invent the remaining differences. A future detailed audit must enumerate all thirteen from the actual definitions, mapping each to the corresponding paper condition and checking whether the stronger formal assumption is genuinely implied by Appendix B data or simply narrows the theorem's scope.

The Lean README says Appendix B proves Proposition B.14 (Appendix-B-form data satisfying the conditions are a certificate), except for two statements supplied only in the formalization:
- Proposition B.1, the multiplier inequality (`PieceMultiplierDensityWeakHolds`);
- Proposition B.4, the one-cell inequalities (`IsCellFormBound`).

These two formal-only ingredients need explicit paper-to-Lean explanations. The certificate data and interval-arithmetic verification remain absent from the public repository snapshot.

## 5. Formal package scope and build discipline

The root README distinguishes statement files (with `sorry` placeholders) from `Solution.lean` and the `Breakdown/` proof library. Comparator JSON files pair statements and proofs and permit only `propext`, `Quot.sound`, and `Classical.choice`. This is a useful formal consistency mechanism, but it does not validate missing external certificate data or paper-to-formal semantic correspondence by itself.

The package also contains fractional-dissipation statements. The authors' NOTICE describes these as a different equation with (
u(-\Delta)^\alpha), (1<\alpha<5/4). They are **not** the classical Laplacian result in the paper and must remain out of the classical blow-up evidence ledger.

No full build was attempted in this audit. The exact pinned toolchain/revision must be used in a resource-admitted clean environment; the authors specifically note the package's substantial size.

## 6. Required next audit tasks

1. Obtain the actual certificate files and independently reproduce the published SHA-256.
2. Obtain the exact external Arb/FLINT verifier source, commit, dependencies, serialization and arithmetic settings.
3. Enumerate all thirteen formal-versus-paper certificate-definition differences.
4. Trace every Appendix B condition to its exact Lean predicate and verifier field, including Proposition B.1 and B.4.
5. Rebuild the patched Lean package from a clean checkout with the pinned toolchain and Mathlib revision; run all comparator checks and record axioms/build logs.
6. Audit Proposition 7.11 and its use of the weak profile, including integral formulation, smoothness, pressure, far-field decay, and convergence topology.
7. Separately audit the global profile-to-solution construction and the finite-time blow-up rate/convergence claims.

## 7. Evidence labels

| Item | Current label |
|---|---|
| Authors' paper and Lean source inspected | Source snapshot inspected |
| Lean theorem statements reviewed through README | Statement-level correspondence partially described by authors |
| Patched Lean package rebuilt | Not checked |
| All thirteen certificate-definition differences enumerated | Not checked |
| Certificate bytes/hash independently reproduced | Not checked; data absent |
| Arb/FLINT verifier independently replayed | Not checked; verifier absent |
| Paper's Proposition 7.11 independently audited | Not checked |
| Unforced smooth-data blow-up theorem independently established | Not established by this audit |

**Primary sources:** `https://github.com/tristanbuckmaster/navier-stokes`, especially root `README.md`, `lean/README.md`, `lean/NOTICE`, and `lean/lakefile.toml`.
