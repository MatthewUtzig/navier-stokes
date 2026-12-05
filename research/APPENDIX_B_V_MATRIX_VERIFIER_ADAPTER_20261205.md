# Appendix B: fail-closed V-matrix verifier adapter

**Status:** local implementation on an isolated X48 worktree; synthetic tests only.
The real Appendix B certificate and its V-matrix entries have not been supplied.

## 1. Proof obligation

Section 7.2 uses an invertible real matrix V in the parameter update (7.30).
At the fixed point, the columns of V annihilate the total auxiliary forcing
vector. Invertibility is what turns those n scalar equalities into cancellation
of the entire forcing vector. A Boolean field named `V_invertible` is not a
proof of this hypothesis.

The independent Arb/FLINT verifier currently labels this check
`asserted by input`: it tests the supplied `V_invertible` flag. Its dummy
certificate sets that flag to true and contains no V-matrix data. Its published
schema likewise has no `V_matrix` field. See:

- Paper, Section 7.2, equations (7.29)--(7.31):
  https://wcook04.github.io/library/navier-stokes/pdf/navier-stokes-adapted-v8.pdf
- Independent verifier:
  https://github.com/JCMax1A1/ns-cert-verifier
- Its current `verify_certificate.py` and dummy-certificate generator.

## 2. Exact-rational criterion

The adapter reuses `interval_matrix_nonsingularity.py`. Given a square
interval matrix [V], it forms the exact rational midpoint V0 and computes
R = V0^{-1} over Q. It then encloses B = I - R[V] using exact interval
arithmetic and computes

  q = max_i sum_j max(|lower(B_ij)|, |upper(B_ij)|).

If q < 1, then for every represented point matrix V,

  ||I - R V||_infinity <= q < 1.

The Neumann series makes RV invertible. Since R is invertible, V is
invertible. If the midpoint is singular or q >= 1, the answer is
**inconclusive**, not a proof of singularity.

## 3. Matrix input and proof companion

`appendix_b_v_matrix.schema.json` describes the matrix-input file. It carries
`V_matrix` and the `d_j) list copied from the source certificate; the adapter
requires an exact match of the coefficient list and matrix order.

`appendix_b_v_matrix_proof.schema.json` describes the companion proof consumed
by the independent verifier. It contains only:

- `schema_version`: `appendix-b-v-matrix-proof.v1`;
- `source_certificate_sha256`: SHA-256 of the original certificate bytes;
- `V_matrix`: the interval enclosure of the matrix;
- `V_preconditioner`: the exact rational midpoint inverse.

An entry in `V_matrix` may be an integer, a rational/finite-decimal string, a
two-element array of endpoint scalars, or a bracket string such as
`"[1.99, 2.01]"`. Floating-point JSON numbers and Boolean entries are
rejected. Decimal strings are parsed exactly as rational numbers. The endpoints
must already be outward enclosures of the true V entries; this adapter does
not reconstruct the defining integrals or certify that the supplied endpoints
are outward.

The companion is separate from the original certificate, so its bytes and
published SHA-256 are not changed. The legacy `V_invertible` field is optional
metadata. A true value without matrix data remains inconclusive; a false value
is not overridden by a separate positive claim.

## 4. Receipt and use

Run from the repository root:

  python research/appendix_b_v_matrix_adapter.py certificate.json \
    --matrix-input v_matrix_input.json \
    --proof-output v_matrix_proof.json \
    --output v_matrix_receipt.json

If the matrix is already embedded in the certificate, `--matrix-input` may be
omitted. The proof file is written only when the exact interval criterion
certifies nonsingularity. Its source hash binds it to the original certificate.
The independent verifier consumes it using:

  python verify_certificate.py certificate.json --full \
    --v-matrix-proof v_matrix_proof.json

The receipt reports the matrix order, exact q, rational preconditioner,
residual interval matrix, source and matrix-input hashes, proof-file hash,
evidence class and reason. Exit codes are:

- 0: exact interval criterion certified V nonsingular;
- 2: inconclusive; do not accept the invertibility obligation;
- 3: malformed input or unreadable certificate.

The independent verifier recomputes the interval Neumann residual using its
Arb/FLINT implementation. The existing checks for d_j, S and the other B4
inequalities remain separate.

## 5. Validation

`test_appendix_b_v_matrix_adapter.py` tests Boolean-only rejection,
exact identity, a nontrivial interval box with signed inverse entries,
two-endpoint arrays, singular-containing boxes, singular midpoints,
legacy-flag conflicts, dimension mismatches, malformed intervals, float
rejection, malformed roots and SHA-256 receipt binding.

The combined suite runs 23 tests in normal, optimized and fully optimized
Python. A deterministic exact-determinant property test checks 24,880 matrix
vertices and rational interior samples across certified 2x2 and 3x3 boxes.
The JSON Schema extension also validates against a synthetic sample.

These are synthetic integration tests. They do not run the missing paper
certificate and do not close the other Appendix B obligations.

## 6. Scope and remaining work

This is a fork-owned compatibility layer. It does not modify the third-party
`JCMax1A1/ns-cert-verifier` repository. The actual certificate is still
unavailable; the published hash alone cannot supply V. The certificate
producer must publish the V entries (or the finite-sum fields and a separate
rigorous integral enclosure procedure). The adapter's result then needs to be
integrated into the independent verifier and reproduced against the actual
certificate.

No conclusion about the Navier--Stokes blow-up theorem follows from these
synthetic checks.
