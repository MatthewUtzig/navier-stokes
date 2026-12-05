# Moana Kernel: pinned B.41 exterior witness reference pack

This offline assembler packages the exact-rational research checkers from
PR #559 and PR #564, plus their pinned exterior-moment dependency and a
bounded JSON entrypoint. It is an experimental preflight-only pack.

From a checkout with the exact approved source bytes:

    python3 -B moana-kernel/build_b41_exterior_witness_pack.py /approved/scratch/new-pack
    python3 -B moana-kernel/registry.py /approved/scratch/new-pack

A separately authorized local reference check (not runtime or fleet admission):

    python3 -B /approved/scratch/new-pack/verify.py < /approved/scratch/new-pack/example.json

The assembler verifies pinned SHA-256 source bytes, rejects symlink sources,
refuses existing output directories, generates deterministic schema and manifest
bytes, and verifies artifact hashes. It does not execute the entrypoint.
The adapter accepts at most 32 KiB of JSON with no duplicate fields, 2..6
rows, 1..6 columns, canonical reduced rational strings of at most 256 bits
per numerator/denominator, a positive diagonal D, interval box, budget b,
rational witness W and threshold tau. It reports the actual successful
criterion (rank, exterior, leading-product, aggregate), or inconclusive.
For the aggregate criterion it returns the additional exact lower moment.
The reported metric margin is requested, not established on inconclusive
inputs. JSON schemas are descriptive; the adapter checks cross-field shapes,
rational canonicality and the exact conditional mathematical predicates.

No certificate provenance, B.39/B.40 assembly, upstream Lean theorem, PDE
solution or blow-up proof is verified by this pack. The example is synthetic.
The manifest sets runtime_execution, network, remote_dispatch and native_build
false; the registry reports trusted, execution_allowed and dispatch_authorized
false. The one-thread, 128 MiB, 30 s resource declaration is not a sandbox.
Zig and ARM64 backends are disabled pending profiling and exact differential
verification. No live roles, trust keys, policy, scheduler, or network changed.

Focused tests:

    python3 -B moana-kernel/tests/test_b41_exterior_witness_pack_builder.py

They exercise deterministic bytes, strict input and equality rejection,
aggregate receipt, artifact/source tampering, symlink rejection, and the
fail-closed registry. Re-review and retest before changing pinned hashes.
