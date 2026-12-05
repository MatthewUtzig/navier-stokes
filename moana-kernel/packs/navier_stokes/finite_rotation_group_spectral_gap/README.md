# Navier–Stokes finite rotation-group spectral-gap pack

This experimental Moana research pack computes exact invariant spherical-harmonic
dimensions for a caller-supplied finite symmetry group and derives the associated
quintic-cutoff coefficient
`10/7 + 40/[L(L+1)]`.

## Inputs

The CLI accepts either:

1. A finite group represented by exact rational 3x3 orthogonal matrices. The
   verifier checks determinant, orthogonality, identity, inverses, uniqueness,
   and closure before computing Reynolds character averages. Improper
   transformations are supported.
2. An abstract finite rotation-group type: cyclic, dihedral, tetrahedral,
   octahedral, or icosahedral. Cyclic/dihedral inputs also specify their order.

Run the included examples:

```sh
python3 verify.py examples/c2-matrix-input.json
python3 verify.py examples/icosahedral-abstract-input.json
```

Run the complete regression suite:

```sh
python3 verify.py --self-test
```

## Trust and scope

The output marks `profile_symmetry_verified=false`. This pack verifies only
the finite-group representation supplied by the caller. It does not prove that
the group is a symmetry of the Alpöge–Buckmaster profile, does not verify the
missing numerical certificate, and does not prove Navier–Stokes blow-up.

For a discretely self-similar profile, only verified spatial symmetries with
zero similarity-time shift may be used as a fixed-time angular group. The
cutoff coefficient is conditional on the separate DSS localization identity.

## Moana Kernel M1 boundary

The manifest is unsigned development metadata. M1 may validate the manifest
and artifact hashes, but `runtime_execution=false`: the M1 registry does not
import or execute this entrypoint, does not issue worker leases, and does not
dispatch to X24 machines. Network, remote dispatch, and native builds remain
disabled. The Python reference implementation is bounded to one CPU thread,
low priority, and a 256 MiB memory budget.

The Zig accelerator remains disabled because the exact-rational workload is
small and has not demonstrated CPU saturation. A Zig/ARM64 backend should be
considered only after profiling and explicit Kūkülü/MauiMake admission.
