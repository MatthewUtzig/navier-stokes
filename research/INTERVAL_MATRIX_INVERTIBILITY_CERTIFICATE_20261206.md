# Exact interval determinant enclosure for certificate invertibility obligations

**Date:** 2026-12-06
**Status:** rigorous small-matrix enclosure helper; not yet applied to the unpublished certificate.

## Motivation

The static audit of the independent verifier found that its `V_invertible` field is accepted as a Boolean assertion rather than derived from the matrix. The exact-rational interval kernel now includes a determinant enclosure that can replace such a declaration when the actual interval matrix is supplied.

## Method

`interval_matrix_determinant()` computes the Leibniz expansion using subset dynamic programming in O(n*2^n) interval operations. Each endpoint operation is exact rational arithmetic. The returned interval encloses the determinant of every real matrix whose entries lie in the input intervals.

`interval_matrix_certifiably_invertible()` returns true only if the determinant enclosure excludes zero. If the enclosure contains zero, the result is inconclusive; it does not assert singularity. This is conservative and fail-closed.

## Verification

The suite has 23 tests, including exact 2x2 determinants, positive interval diagonal matrices, singular and inconclusive matrices, non-square rejection, and all previous Arb endpoint and square-root checks.

## Limitations

The dynamic program is intended for small certificate matrices; interval dependency can widen the determinant enclosure. The helper has not been run on the actual unpublished certificate because no matrix data are available. A future integration must read the actual matrix from the certificate and must not retain a caller-supplied `V_invertible` flag as proof.