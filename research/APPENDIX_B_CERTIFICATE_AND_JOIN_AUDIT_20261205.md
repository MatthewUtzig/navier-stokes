# Appendix B certificate and proof-to-formalization audit — 2026-12-05

**Target:** Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations* (20 November 2026), especially Appendix B.
**Classification:** open verification objections and reproducibility gaps. This note does not establish that the claimed theorem is false.

## 1. Load-bearing dependency

The unforced blow-up claim proceeds through a nonzero periodic self-similar profile. The Appendix B cell-system data are the numerical/certificate input intended to establish the extended-certificate hypotheses. The Lean package proves conditional implications from CellSystemCondition to breakdown, but its own README and NOTICE say no certificate data are included and the interval-arithmetic verification is outside the formalization.

Therefore a Lean build alone cannot discharge the numerical hypothesis. Independent reproduction needs the actual certificate bytes, a complete manifest, and the Arb/FLINT interval verifier.

## 2. Certificate release and identity remain unresolved

The upstream repository README states that:
- the certificate is not included;
- only a hash is printed in the paper;
- the 128-bit Arb/FLINT interval computation is not included;
- the source of the paper is not included;
- the patched Lean package was not rebuilt when the repository was assembled.

As of 2026-12-05, upstream issues #8 and #9 remain open. Issue #8 asks for the hash algorithm, exact byte serialization, and complete file list. Without those, a later release cannot be unambiguously matched to the printed digest. Issue #9 reports that an independent 128-bit Arb/FLINT verifier with a controlled failure probe is ready, but the certificate is still not public and no release timeline is given.

Required release bundle:
1. Certificate file(s) and complete file manifest.
2. Named digest algorithm (e.g. SHA-256), exact serialization, canonical ordering, and per-file hashes.
3. Versioned schema and units for every field.
4. The independent interval-arithmetic verifier and exact python-flint/FLINT/Arb versions.
5. A clean reproducibility command and expected per-condition evidence output.
6. Rebuild of the patched Lean package from a clean checkout and comparator statement checks.

## 3. Appendix B.1 interface-join objection

Upstream issue #3 gives an axisymmetric test of the D term in (B.20). It takes, near the circle \(r=1,z=0\),
\[
D=\frac12+\frac{|z|}{4|y|},
\qquad [\partial_zD]_{z=0}=\frac1{2r}.
\]
The proposed integration by parts then has a plane contribution
\[
\int_{z=0}\frac{|\nabla v_3|^2}{2r}\,dS.
\]
The issue describes a stream-function test
\[
\psi_\varepsilon=\varepsilon z\,
a((r-1)/\varepsilon)\,a(z/\varepsilon),
\]
with \(a\) an even bump and \(a(0)=1\). The asserted scaling is a positive surface contribution of order \(\varepsilon\) against bulk error \(O(\varepsilon^2)\), making the right side of (B.20) exceed the left for sufficiently small \(\varepsilon\).

Important qualification from the official 25 November paper PDF: Appendix B.1, page 54 (PDF text lines 3824–3834), explicitly states that D_l and Z_l are piecewise polynomials in (sigma, |eta|) of class C^2. The cusp D displayed above is not C^1 across z=0, so it is outside that stated class if it is intended to model D_l. Therefore issue #3 does not by itself refute Proposition B.1 as printed; it demonstrates that the C^2 join condition is load-bearing. The surface-term calculation in APPENDIX_B_INTERFACE_SURFACE_TERM.md verifies the interface contribution for this inadmissible cusp only.

### Formal side

In lean/CellLayerChallenge.lean, IsJoinedScalar imposes matching time breaks and the parity-correct plane_joins relation for every derivative order o ≤ a. The cell-layer data use IsJoinedScalar 2 for the strainWeight and vorticityWeight fields and IsJoinedScalar 0 for eps/mu weights. This is consistent with the paper's C^2 regularity requirement for D_l/Z_l, including the first-normal-derivative join that excludes the cusp example. The remaining check is to map the paper's D_l/Z_l to the exact certificate fields and verify that the released data satisfy the same joins.

### Required resolution

1. Confirm the exact field mapping from paper D_l/Z_l to certificate strainWeight/vorticityWeight.
2. Verify that the actual certificate schema and eventual data satisfy the paper's C^2 join requirement at every interface, especially eta=0.
3. Compare the paper's C^2-in-|eta| condition with the parity-correct IsJoinedScalar 2 / plane_joins encoding line by line.
4. Keep the explicit cusp test as a negative schema test: the certificate parser should reject it because it is not C^1 at the plane.
5. Once the certificate is released, run the independent interval verifier and include a check for all required join equalities.

## 4. Broader proof/formalization distinctions

The Lean README records several additional differences:
- The formal PeriodicSimilarityProfileExists hypothesis includes derivative and pressure-gradient decay bounds beyond the displayed paper assumption, justified there by an interior estimate and pressure recovery.
- The formal certificate definition is described as asking for at least as much as the paper's Sections 7.1–7.3, with thirteen definition-level differences.
- The formal statement of Theorem 7.1 stops at a weak profile and omits the closeness/smoothness conclusion stated in the paper; the formal route instead derives breakdown directly from a weak profile.
- The rate and convergence to the profile in Theorem 1.1 are not part of the formal statements.
- Appendix B.1 and B.4 statements are proved in the formalization but are not named as Lean declarations in the paper.

These differences may be mathematically reconcilable, as the README argues, but they need an explicit proof-to-formal correspondence table and independent review.

## 5. Current status and next decisive action

The certificate is still absent from the upstream repository; the independent verifier is ready but cannot be run on the real data. The issue #3 cusp example is outside the paper's stated C^2 class, so it is not a counterexample to Proposition B.1 under the printed hypotheses. The remaining join audit is to verify the exact certificate-field mapping and actual data. No full Lean build or certificate verification was run in this session because the certificate is missing and Moana/Kukulu admission is unavailable.

**Priority:** obtain the actual certificate/manifest, verify all C^2 joins against the paper and Lean schema, and run the independent interval verifier. Do not treat the unforced blow-up claim as independently verified until the numerical certificate and proof-to-formal correspondence are independently checked.


## Sources
- Official 25 November paper PDF, Appendix B.1, page 54: https://github.com/tristanbuckmaster/navier-stokes/blob/main/paper/finite-time-blow-up-navier-stokes.pdf
- Upstream issue #3 (D-term interface calculation): https://github.com/tristanbuckmaster/navier-stokes/issues/3
- Lean cell-layer join structure: https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/CellLayerChallenge.lean
- Certificate manifest/hash questions: https://github.com/tristanbuckmaster/navier-stokes/issues/8
- Independent verifier readiness / missing certificate: https://github.com/tristanbuckmaster/navier-stokes/issues/9


## 6. B.41 global-condition reference verifier

The Lean side already states the global hypotheses in
`PassesPivotCount` and proves the conditional orthogonal-complement
positivity result in `CertPivotCount.lean`. The new Moana pack
`navier-stokes.b41-global-conditions` supplies an executable, exact-rational
reference check for those hypotheses:

- Every global variable in (A\sqcup B) is pivoted at some node.
- Every node/variable pivot has strictly positive rational slack.
- The root front matrix has an exact Gram witness (V_{root}=GG^T).
- The global column table is exactly the disjoint union of local (Y_\xi)
  columns, with each complex column contributing separate real and imaginary
  columns.
- The total realified global column count is at most (|B|), the free-variable
  count. Equal vector values are not deduplicated.

The dimension step is explicit: for the map (F:\mathbb R^{A\sqcup B}\to
\mathbb R^C) of inner products against global columns,
[
\dim\ker F\ge |A|+|B|-|C|\ge |A|.
]
On this kernel the column penalty in B.41 vanishes; positive pivot slacks and
complete pivot coverage then give strict positivity for nonzero vectors,
assuming the local B.41 inequality.

**Verification boundary:** this pack checks a normalized reference schema.
The actual numerical certificate is still unavailable, its upstream field
mapping is not established, and the Gram-witness requirement is sufficient
rather than necessary for root-front PSD. The pack does not verify local
B.39/B.40 interval inequalities, C2 joins, or Arb interval semantics. Its
output always reports `upstream_mapping_verified=false`.

Next step: map the released certificate fields to this reference schema and
integrate the global gate with the local interval and plane-join verifiers.


## 7. Piecewise C2 plane-join reference checker

Added the Moana pack `navier-stokes.c2-plane-join`. It checks the exact
one-sided jet equalities
[
f_-^{(j)}(0)=f_+^{(j)}(0),\qquad j=0,1,2,
]
for a piecewise scalar represented by rational endpoint jets. The left-side
coordinate convention is explicit: if the left branch is expressed in
(s=-\eta), its global-(\eta) jet is ((a_0,-a_1,a_2)). This prevents the
common sign error in the odd derivative at the interface.

The pack is a reference-schema checker only. It does not establish that the
unpublished upstream (D_\ell) or (Z_\ell) fields produce the supplied
jets, does not prove one-sided (C^2) regularity, and does not validate
interval overlap as equality. Upstream field mapping remains open.


### 6.1. Rank-based dimension generalization

A further mathematical improvement is now implemented in B.41 pack version
0.2.0. The paper uses (|C|\le |B|), where (C) is the global real column
index set. This is sufficient but not necessary for the kernel dimension
argument.

Let (Y\in\mathbb Q^{n\times m}) have the global columns and define
(F=Y^T:\mathbb R^n\to\mathbb R^m). Since
(operatorname{rank}(Y^T)=operatorname{rank}(Y)),

[
\dim\ker F=n-\operatorname{rank}(Y)
=|A|+|B|-\operatorname{rank}(Y).
]

Therefore the weaker condition
[
\operatorname{rank}(Y)\le |B|
]
still gives (dim\ker F\ge |A|). The raw paper condition implies it because
(operatorname{rank}(Y)\le m=|C|\le |B|), but dependent columns allow the
rank condition to hold even when (m>|B|).

The pack now computes this rank by exact rational Gaussian elimination. It
reports both the raw column count and rank, distinguishes the original paper
condition from the rank-based generalization, and accepts only when the rank
bound holds. Regression tests cover repeated columns, non-identical dependent
columns, and an independent extra column that exceeds the rank budget.

**Formalization boundary:** the existing Lean `PassesPivotCount` theorem
still assumes (|C|\le |B|). The rank-based condition is a valid
linear-algebraic extension of the dimension argument, but it has not yet been
connected to a separate Lean theorem over the repository's `SignedTree`
structures. Exact-rational rank also does not certify interval-valued columns
unless an additional validated rank witness is supplied.
