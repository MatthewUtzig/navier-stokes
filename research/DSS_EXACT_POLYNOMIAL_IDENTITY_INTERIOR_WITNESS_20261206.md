# Exact polynomial identity and interior-witness kernel

Date: 2026-12-06
Status: reference implementation and adversarial unit tests; not connected to the unavailable Alpöge–Buckmaster certificate.

## Mathematical contract

For a finite bivariate polynomial with rational complex coefficients,
identical vanishing is decided by exact canonical coefficient inspection.
A nonzero-on-open-cell claim is witnessed by a rational point strictly inside
the cell at which exact rational-complex evaluation is nonzero.

This is stronger and simpler than floating tolerances or finite-grid sampling:
the witness is an exact proof of the existential predicate for the represented
polynomial. It does not claim that the undisclosed upstream planeValue fields
use this polynomial representation.

## Implementation

- `certificate_polynomial_witness.py`: sparse canonical polynomial,
  rational open rectangle, exact complex-rational evaluation, exact identity
  and interior witness decisions.
- `check_certificate_polynomial_witness.py`: adversarial tests.

The decision is deliberately one-sided: a missing/non-interior/zero witness
returns no certificate. It does not infer identity from failed witnesses.

## Tests

Run from this directory:

```sh
python3 -B -W error check_certificate_polynomial_witness.py
```

## Scope and limitations

This is a reference kernel for a declared rational polynomial schema only.
It does not implement the authors' coefficient serialization, planeValue
basis, cell geometry, interval arithmetic, certificate hash, or Appendix B.
Before integration, those upstream representations must be obtained and
matched field-for-field. No Navier–Stokes profile or blow-up theorem is proved.
