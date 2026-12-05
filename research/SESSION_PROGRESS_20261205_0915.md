# Navier–Stokes research session progress — 2026-12-05 09:15 UTC

## Mathematical results

1. PR #141 merged at 09:11:05 UTC, merge commit 8b9d7d026f352c70e6d4a028390ec21796064f38. The periodic H1 vorticity estimate now uses the symmetric strain envelope alone and gives a conditional temporal dissipation supremum.
2. New positive-part periodic supremum lemma derived in NONNEGATIVE_PERIODIC_SUP_BOUND.md. It exploits \(D\geq0\) to replace the negative tail of the backward comparison profile by zero. The exact inverse uses a Lambert-W W_{-1} branch; an explicit algebraic upper bound follows from a rational logarithm inequality. The exact-rational/Decimal regression is check_nonnegative_periodic_sup_bound.py.

## Validation

- Seven regression groups pass: rational logarithm derivative, rational square-root enclosures, both alpha=0 branches and transition, Lambert-W inverse and algebraic bound, beta=0 branch, periodic trigonometric examples, and dominance over the untruncated envelope.
- py_compile passes.
- git diff --check passes.
- Tests ran on ip-10-74-16-123 with nice, ionice -c3, and taskset -c 0; no parallel CPU fan-out.

## Fleet / Moana status

- The documented X48 coordinator candidate ip-10-75-48-125 was observed with elevated load, approximately 32% I/O pressure, and 23 D-state processes. It is not safe for compute dispatch.
- Two IP-only X24 candidates are healthy enough for light local work, but the live Moana roster does not match them to authenticated worker identities. Two other candidates are I/O saturated.
- The separate gary-i8g48 host is not authenticated as the documented X48 coordinator and must not be substituted.
- The shared Moana tracker/worker lease endpoint is unavailable in the connected environment; no distributed job was dispatched and no worker identity or certificate was fabricated.
- No subagent-spawn tool is exposed in the connected tool set. No claim of subagent execution is made.
- Zig is not required for the current tests: the one-core Python checker is not CPU-saturated. The Moana kernel remains a separate architecture track; no kernel or runtime swap was attempted.

## Remaining mathematical obligations

- The positive-part lemma is a scalar a priori improvement, not a profile construction.
- The H1 closure still requires quantitative profile bounds M_S, B_*, and Dbar.
- The Alpöge–Buckmaster numerical certificate and external interval verifier remain unavailable in the public repository snapshot.
- Next: merge the positive-part lemma after review; then use the sharpened D_* bound in the weighted strain second-moment/superlevel obstruction and assess whether the resulting certificate threshold is attainable.
