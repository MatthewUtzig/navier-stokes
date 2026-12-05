# B.41 interval inertia reference pack

Experimental unsigned-development pack for the Moana Kernel M1 registry.
Combines the exact characteristic-sign and certified Schur-inertia methods
merged in PRs #547 and #551. The two packaged reference sources must remain
byte-identical to their research/ counterparts. The included test checks
parity; the manifest pins all artifacts by SHA-256.

A receipt assumes H >= D-YY^T, positive diagonal D, and outward interval
enclosures for Y. It does NOT establish their origin or the mapping of any
actual upstream B.39/B.40/B.41 numerical data. A result marked
reference-only-verified certifies the conditional positive index and strict
D-metric margin only; an inconclusive result is not a disproof. The
reported dimension is per realization, not a common trial basis.

Manual local reference checks from the repository root:
    python3 -B moana-kernel/registry.py moana-kernel/packs/navier_stokes/b41_interval_inertia
    python3 -B moana-kernel/packs/navier_stokes/b41_interval_inertia/test_verify.py
    python3 -B moana-kernel/packs/navier_stokes/b41_interval_inertia/verify.py moana-kernel/packs/navier_stokes/b41_interval_inertia/example.json

The JSON wrapper accepts at most 8 rows and 4 columns, canonical bounded
rational strings (12 digits per numerator or denominator) and 32 KiB of
input. Exact arithmetic may still incur denominator growth; no untrusted
production execution is authorized. Local reference tests are not a
signature, a worker admission, or a resource enforcement mechanism.

The manifest requests one thread, low priority, no network, no native
build, no remote dispatch, and runtime_execution=false. The Zig and ARM64
backends remain disabled until profiling, equivalence and ABI validation.
No worker role, active policy, lease, or live Moana deployment is changed.
