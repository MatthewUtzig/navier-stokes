# B.41 grouped terminal preflight pack (Moana M1)

Unsigned, experimental reference protocol. No runtime execution or
remote-dispatch authorization. No network, native build or hardware
claim. All results explicitly mark dispatch_authorized,
state_hypotheses_verified and pde_blowup_verified false.

Mathematical references: PR #585 (adaptive cover), PR #651 (grouped
index and support matching) and PR #663 (anisotropic terminal metric).
The three Python mathematical modules are vendored byte-for-byte as
manifest-bound supporting artifacts. This is not a verifier of the
authentic upstream Appendix B certificate.

## Job and tasks

A job gives positive rational diagonal d, rational entry interval
matrix y, a complete disjoint partition of columns into groups,
a rational state map j, and optionally excluded coordinates (the
field is required, but may be an empty list). Each rational is a
JSON integer pair [numerator, positive_denominator]. All fractions
are normalized before hashing; group and column ordering is retained.
Each group specifies columns, tau and bad. Row supports are derived
from exact zero intervals. A rank-only group has tau=0 and bad at
least its rectangular rank bound; it does not require a search task.

For s positive-threshold groups, the planner allocates 511 search
nodes by quotient and remainder among those s groups (zero nodes
when s=0). Every task binds the version, normalized whole job hash,
group index, inferred supports, one CPU thread and local node budget
to a SHA-256 task ID. Hashes are identities, not authentication.
No routing, leases, scheduler, VPC attestation or enforcement of
physical CPU/RAM/time limits is provided. Such controls must be
independently supplied by the admitted Moana runtime.

Use the same job for every operation:

    python3 -B verify.py example.json

op=plan returns bounded task identities. op=solve takes job and
task_id and returns a local binary cover or INCONCLUSIVE.
op=aggregate takes job and receipts (including [] for no tasks).

## Hub replay

The hub reconstructs the original partition and all task identities,
requires exactly one local receipt for every task, enforces the
local complete-tree node budget, and independently verifies each
local binary cover. It never trusts worker-supplied supports, loads,
ranks or a metric. It then computes the augmented support-matching
bound, checks positive retained row weights and calculates the
exact SPD inverse of the quotient Gram matrix. Even if every
local task succeeds, global composition may fail.

CONDITIONAL_METRIC_CERTIFIED means only that this finite-dimensional
receipt is valid under the external H>=D-YY^T, H nonpositive on
ker(j), state and exact gauge reduction assumptions. The returned
metric is not an assertion that the upstream data or assumptions
are verified. INCONCLUSIVE is not a refutation. All arithmetic is
exact rational; the reference inherits dimension, bit and node
caps. The JSON reader caps requests at 65536 bytes and rejects
duplicate fields and noninteger numeric literals. Schema checks
describe structure; the Python verifier enforces mathematical
semantics.

    python3 -B test_verify.py

Seven focused tests cover the synthetic overloaded-star example
(three local tasks, quotient metric (3/5)I), invalid/forged/duplicate
and missing receipts, global failure despite valid local covers,
rank-only zero-task jobs, an adaptive rotating positive subspace,
canonical hashing and strict JSON. The synthetic tests do not
replace authentic data, independent replay or a Lean/PDE proof.
