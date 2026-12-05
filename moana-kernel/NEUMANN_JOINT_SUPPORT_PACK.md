# Moana Kernel: pinned joint-support Neumann reference pack

The mathematical checkers from #548, #552 and #558 form a small exact
rational verification chain. This assembler makes the chain portable
without duplicating research source code in the repository or trusting
unversioned imports from an external checkout.

From a trusted checkout containing the exact pinned source versions:

    python3 -B moana-kernel/build_neumann_joint_support_pack.py /approved/scratch/new-pack
    python3 -B moana-kernel/registry.py /approved/scratch/new-pack

The output directory must not already exist. The assembler verifies the
SHA-256 of every dependency before creating the directory; source
symlinks and digest changes fail closed. It copies the exact source
bytes and retains their relative layout, which makes the reference
entrypoint self-contained apart from Python's standard library. The
generated schema narrows the base certificate to dimensions 1..5.
Manifest and artifact bytes are deterministic across builds.
If a pinned source changes, independently review and retest it before
updating the pins.

The generated pack is unsigned-development, experimental and
runtime_execution=false. Its resource profile allows one CPU thread,
128 MiB, 30 seconds and low priority; these are declarations, not an
execution sandbox. Network, native builds and remote dispatch are
false. No pack code is run by the assembler or registry. A trusted
operator may separately invoke the bundled reference self-test under
an approved local resource bound; neither this assembler nor the
registry grants admission, a fenced lease, identity, or private routing.

A passing pack only proves its structural manifest/hash validity.
A passing verifier only proves a conditional interval-matrix lemma.
The real numerical enclosure provenance and upstream theorem
correspondence remain unverified. Never interpret the result as
a validated Appendix B certificate or proof of blow-up.

The Python implementation remains the reference; a Zig backend is
disabled until profiling and differential verification justify it.
No X24 role, live runtime, scheduler, trust store, or policy changes.
