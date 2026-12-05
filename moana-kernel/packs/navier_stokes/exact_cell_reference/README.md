# Moana exact cell reference pack

This experimental unsigned pack pins the exact Python reference modules
for two independent normalized research gates: the linked local
tail-budget chain and the rationally scaled mode-energy evaluator.
The envelope requires schema navier_stokes.exact_cell_reference.v1,
kind tail-budget or scaled-mode-energy, and the corresponding nested
certificate. See the matching research documentation. The envelope
schemas describe the outer protocol; the pinned verifiers enforce the
nested mathematical conditions. REFERENCE_CHECK_PASSED is deliberately
not a full-certificate status. No linkage between the two lanes is
asserted. The actual upstream certificate, full source mapping, and
clean Lean solution rebuild remain open.

The registry is preflight-only. It validates artifact hashes, but does
not trust or execute the pack or admit workers. Python is a local
reference backend only; runtime execution, remote dispatch, network
and native build are disabled. Limits in the manifest are declared
admission limits, not an implemented process sandbox. Zig and assembly
remain disabled until measured bottlenecks and exact equivalence tests.

Snapshot files are copied byte-for-byte from the research tree at the
pack's source commit; future updates require explicit new digests and
regression checks. Local development validation:
python3 moana-kernel/registry.py moana-kernel/packs/navier_stokes/exact_cell_reference
python3 -m unittest discover -s moana-kernel/tests -p test_exact_cell_reference.py
