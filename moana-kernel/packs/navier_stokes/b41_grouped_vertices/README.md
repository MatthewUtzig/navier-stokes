# Moana Kernel: conditional B.41 grouped vertex pack

Unsigned experimental M1 preflight pack. Registry validation checks artifact
hashes and manifest shape, but does not execute code, grant trust, start a job,
or authorize any X24 worker. No network, native build or remote dispatch.

The mathematical contract is the conditional normalized lower bound
q(x)>=x^T D x-||Y^T x||^2 and a supplied interval box covering Y.
The groupwise exact PSD checks and strict aggregate positivity check follow
PR #504; the fixed-subspace vertex identity follows PR #497. These are
synthetic/reference checks, not validation of the missing upstream
Alpoge-Buckmaster certificate or a blow-up theorem. The normalized inequality
and all actual B.39/B.40 and B.41 data are assumptions.

The two vendored checker modules are byte-identical to the research sources
at merge 21abcc5d34dee7d55481e2b824b37a4d40155ff6. They are manifest
supporting artifacts so the pack is self-contained. Keep equivalence checks
when updating either research source. The wrapper requires exact rational
strings, explicit dimension, bounded dimensions/vertices, full column
partition, strict margin and a unique-key JSON document. The receipt hashes
the exact input bytes. Its minimum pivot is diagnostic, not an eigenvalue.

Manual, bounded operator validation from repository root:

    python3 -B moana-kernel/registry.py moana-kernel/packs/navier_stokes/b41_grouped_vertices
    python3 -B moana-kernel/packs/navier_stokes/b41_grouped_vertices/test_verify.py
    python3 -B moana-kernel/packs/navier_stokes/b41_grouped_vertices/verify.py moana-kernel/packs/navier_stokes/b41_grouped_vertices/example.json

No production trust, sandbox or resource enforcement is supplied by this
module. Actual fleet scheduling requires fresh signed admission, roles,
fenced leases and independently verified private transfer paths. Python
remains the exact reference; Zig and ARM64 backends are disabled pending
profiling, proof of arithmetic equivalence and approved ABI.
