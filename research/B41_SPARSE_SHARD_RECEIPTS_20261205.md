# Sparse support-component shard receipts

An offline, deterministic reference protocol complementary to the
adaptive interval-cover shards already in Moana Kernel. The mathematical
partition here is the exact disconnected coordinate support decomposition
of PR #615, not a subdivision of an interval box.

The canonical job digest binds every normalized rational input,
including inactive columns and lower weight endpoints, threshold,
dimension budget, omission witness, protocol and verifier-source
fingerprint. Column order and multiplicity are preserved; each
column's stored entries are sorted by row. Every active component
gets a content-addressed task, with explicit original row and column
indices and a locally indexed payload. Coordinates without active
columns are recorded separately as zero-bad-index isolated rows.
Nonnegative weights are frozen at their certified upper endpoints.

Logical slots 0..3 receive tasks by deterministic greedy allocation
of a simple sparse-work estimate; these are abstract labels, not
authenticated devices or enforced resource limits. The planner
does not copy, dispatch, open network connections or acquire leases.

A worker may propose a local omission witness for principal dominance.
The receipt binds the task, job, protocol and source fingerprint and
states its upper bad index. X48's reference reducer reconstructs the
complete original plan, rejects missing, foreign or duplicate receipts,
and independently replays the mathematical checker on each submitted
witness. It sums only recomputed results; no claimed worker bound is
trusted. Isolated rows contribute zero. All comparison flags remain
reference-only. Hashes are integrity identifiers, not signatures,
authenticated admission or proof of private routing.

The protocol intentionally duplicates the cheap reference verification
at the hub. It does not claim speedup from the current small tests;
the eventual purpose is to allow workers to search for useful
witnesses and return compact verifiable receipts.

Run: python3 -B research/test_b41_sparse_shard_receipts.py

Five tests cover deterministic exact cover, reversed receipt order,
four logical slots, worker omission-witness gain, changed task content,
missing/duplicate/foreign/forged receipts, zero tasks and invalid
discarded inputs. No actual upstream mapping, native build, remote
transport or worker dispatch is claimed.
