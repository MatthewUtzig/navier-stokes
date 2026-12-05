# Moana Kernel B.41 correlated Bernstein replay reference pack

Follows merged PRs #603 and #609. This is an experimental, unsigned,
preflight-only scientific pack, not a live worker or a PDE certificate.

The builder copies exactly the eight SHA-256-pinned regular source
files from the checkout. It rejects changed or symlinked sources
before creating an output directory; it refuses to overwrite existing
outputs. The manifest declares a Python reference backend, one CPU
thread, 128 MiB memory and a 30-second target resource envelope.
These metadata are not an OS resource-enforcement mechanism.
Runtime execution, networking, native builds and remote dispatch
remain false. The Zig and ARM64 backends remain disabled until a
measured bottleneck and exact differential tests justify promotion.

The stdin entrypoint accepts at most 65536 bytes of JSON, rejects
duplicate keys and extra fields, and calls the bounded rational replay
rather than the adaptive search. A correct input digest and a complete
prefix-free cover are necessary but not sufficient: all numerical
leaf predicates are recomputed. It reports synthetic example-only or
conditional positive-index certification, never authentic upstream
mapping or full certificate verification. The manifest hashes bind
bytes, not provenance or signature trust.

## Build and inspect in a permitted offline environment

    python3 -B moana-kernel/build_b41_bernstein_replay_pack.py NEW_OUTPUT_DIR
    python3 -B moana-kernel/registry.py NEW_OUTPUT_DIR
    python3 -B NEW_OUTPUT_DIR/verify.py < NEW_OUTPUT_DIR/example.json
    python3 -B moana-kernel/tests/test_b41_bernstein_replay_pack.py

Manual reference tests do not invoke the Moana runtime or grant
worker admission. No scheduler integration, signed fleet enrollment,
lease, network transfer or deployment is introduced. Input/output
JSON Schemas describe structural bounds; the exact Python parser
enforces cross-field arithmetic and coverage constraints.

The next scientific dependency remains the authentic Appendix B
certificate and proof that its local inequalities and assembly
produce the normalized rational polynomial matrix being checked.
