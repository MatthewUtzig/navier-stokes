# Interval-matrix Neumann invertibility certificate

This pack checks a rigorous finite-dimensional lemma used by computer-assisted
existence proofs. It is a conditional verifier primitive, not a verifier for
the missing Alpöge–Buckmaster certificate.

## Mathematical statement

Let (Vinmathbb R^{n	imes n}) be enclosed entrywise by the supplied
closed rational interval matrix, and let (Binmathbb Q^{n	imes n}) be a
rational approximate inverse. Compute an outward enclosure of

[
R=I-VB.
]

If the induced infinity-norm bound satisfies

[
qgeq |R|_infty,qquad q<1,
]

then (VB=I-R) is invertible by the Neumann series. Since (V) and (B)
are square, (V) is invertible, and

[
|V^{-1}|_infty
leq rac{|B|_infty}{1-q}.
]

The checker computes (R), (q), and the inverse-norm bound itself using
exact rational interval arithmetic. It never trusts a supplied (q).

## Run

From the repository root:

```sh
python3 moana-kernel/packs/navier_stokes/interval_matrix_neumann/verify.py --self-test
python3 -B -W error -m unittest moana-kernel/tests/test_interval_matrix_neumann.py -v
```

The synthetic 2x2 example has (q=1/200), (|B|_infty=3), and
(|V^{-1}|_inftyleq 600/199).

## Status semantics

- `example-only-invertible`: the synthetic example passes.
- `conditional-invertibility-certified`: every real matrix in the supplied
  interval box is proved invertible, conditional on that box enclosing the
  intended matrix.
- `inconclusive`: the computed upper bound is at least one. This does not
  imply singularity.

## Safety and proof boundary

- Input is bounded to 64 KiB, dimension 32, and 128 characters per rational.
- Duplicate JSON keys, non-standard NaN/Infinity tokens, noncanonical
  rationals, malformed dimensions, and unknown fields are rejected.
- Evidence hashes are syntax-checked but not rehashed.
- The source of the interval enclosure is not independently validated.
- The exact matrix represented by any paper/Lean field must be mapped
  separately. In particular, do not assume a third-party `V_invertible`
  field is the same matrix as Lean's `frame_unit` without a source crosswalk.
- The result does not verify a PDE residual, Appendix B as a whole, a profile,
  or Navier–Stokes blow-up.

The pack is unsigned development material. The Moana M1 lifecycle does not
execute pack entrypoints or dispatch jobs.

## Exact interval predicates

The reference Interval type also exposes explicit zero-containment/exclusion, exact-singleton equality, definite ordering/disjointness, and sign-safe interval multiplication. It intentionally does not overload object equality as equality of represented real values. The regression suite includes the binary64 collision 1 versus 1 + 2^-60: both convert to the same float, but are distinct exact rationals. See research/INTERVAL_EQUALITY_AND_SEPARATION_AUDIT_20261205.md for the proof boundary.

## Two-sided Neumann check

The verifier computes both right and left residuals, I - V B and I - B V. Either strict infinity-norm bound below one certifies invertibility. If both pass, the smaller resulting inverse-norm bound is selected. This can certify nonnormal matrices for which one orientation has a large residual and the other a small one. See research/TWO_SIDED_NEUMANN_INTERVAL_MATRIX_CERTIFICATE_20261205.md for the proof and exact example.

## Weighted infinity-norm certificates

Certificates may optionally supply a strictly positive rational weight vector. When omitted, the verifier explicitly defaults to the identity vector and records that no weight witness was supplied. The checker evaluates the induced norm ||D^-1 R D||_infinity for both product orientations and converts the weighted Neumann estimate back to the ordinary infinity norm using the exact weight condition ratio. Unweighted tests are always retained, so a poor weight vector cannot invalidate an existing unweighted certificate. See research/WEIGHTED_NEUMANN_INTERVAL_MATRIX_CERTIFICATE_20261205.md.
