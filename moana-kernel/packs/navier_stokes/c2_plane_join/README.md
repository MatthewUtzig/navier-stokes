# Piecewise C2 plane-join verifier — reference schema

This Moana pack checks exact one-sided endpoint jets for scalar functions joined
across the plane interface `eta = 0`. It is designed as an executable
reference for the matching conditions represented by a Lean
`IsJoinedScalar 2` hypothesis.

**Scope warning:** this is not an upstream certificate parser. A passing
reference input does not prove that the upstream (D_\ell), (Z_\ell), or
other coefficient functions have the supplied jets, and it does not verify
regularity away from the interface.

## Mathematical condition

For one-sided (C^2) functions (f_-) and (f_+), the piecewise function is
(C^2) across (eta=0) exactly when

[
f_-^{(j)}(0)=f_+^{(j)}(0),\qquad j=0,1,2,
]

where both derivatives are taken with respect to the same global coordinate
(eta).

The input records the right jet in global (eta). The left jet declares its
coordinate convention:

- `global_eta`: the left jet is already differentiated with respect to
  (eta), so no conversion is needed.
- `reflected_s`: the left branch is represented using (s=-eta). Its jet
  ((a_0,a_1,a_2)) converts to the global-(eta) jet
  ((a_0,-a_1,a_2)).

The sign change in the first derivative is essential; the second derivative
does not change sign. All comparisons use canonical exact rational arithmetic.
Non-degenerate interval overlap is deliberately not accepted as proof of
equality.

## Run

From the repository root:

```bash
python3 -B moana-kernel/packs/navier_stokes/c2_plane_join/verify.py --self-test
python3 -B moana-kernel/packs/navier_stokes/c2_plane_join/verify.py certificate.json
```

A successful result is always labelled `reference-only-verified` and sets
`upstream_mapping_verified=false`.

## Remaining work before upstream use

- Identify the exact serialized fields for each piecewise coefficient in the
  published certificate.
- Derive the left and right jets from those fields using the upstream
  parameterization, rather than entering jets manually.
- Confirm the parameter orientation for every piece and apply the reflected
  coordinate sign only where the certificate actually uses (s=-\eta).
- Integrate these joins with the local interval verifiers and the full
  Appendix B certificate audit.

The pack checks only the interface jet equalities. It does not prove the
one-sided (C^2) regularity assumptions needed to use the matching criterion.
