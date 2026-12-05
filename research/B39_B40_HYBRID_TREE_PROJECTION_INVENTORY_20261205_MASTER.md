# Mixed real/complex tree and injective projection inventory

2026-12-05. Conditional normalized reference composition of PR #656
(complex local enclosures) with #634/#642 (global tree and full metric).
No authentic source data, upstream column equality or Lean replay.

## Normalized hybrid tree contract

A real node uses the existing exact real B.39/B.40 checks.
A complex node has global id, parent, pivots, front, slack, comparison
weight, complex_witness, and projected_column_ids. Its witness is the
source-shaped data of PR #656. The IDs are ordered as all real copies
then all imaginary copies, exactly two per source negative column.
Distinct IDs are required across every node and every explicit entry.
The global expected negative-ID set (obtained separately) must equal
the union of those generated IDs and the explicit global entries.
If any node is complex, each explicit global entry must be a single
real column with its own ID. Equal vector values and identically zero
real or imaginary copies are not deduplicated. The real-column order
is recorded: explicit entries in input order, then projected entries
in node order and source part order. This identifies the selected
column indices used for the spectral witness.

For each complex node, the local checker generates the projected
column boxes from source data rather than accepting a second set of
independently supplied projected vectors. This is a normalized
reference definition of the global columns, so the injection is
well-defined and no generated projection can be replaced by a
different explicit vector with the same ID. The actual Lean
PassesComplexNodeEnclosure.columns condition is stronger in one
respect: the generated values must equal the independently identified
global source column values. That upstream equality/serialization
mapping is still unverified.

## Mathematical composition

For each node the checked local real lower form is
  N >= V + diag_P(slack) + positive Gram - negative Gram.
For a complex witness the positive and negative Grams are exactly
the real restrictions of the factor-scaled complex Grams (actual
columns lie in the returned projection enclosures). Any additional
explicit global negative column assigned to that complex node can
be subtracted in this lower bound, since its Gram is PSD.
These extra global columns are not inserted into the source complex
B.40 residual, in agreement with the injective (not necessarily
surjective) columns condition of the Lean definition.

A global sum cancels each nonroot front. Root PSD, complete pivot
coverage, positive slack and optional retained positive Gram lower
forms are checked as before. Then either literal rank count or
selected-column spectral slack yields the positive index/margin.
The receipt now separately reports literal_column_count_condition:
a successful spectral improvement when this is false does NOT
discharge the original Lean PassesPivotCount.column_count field.
Formal use in that situation would require a new theorem replacing
the count hypothesis by the positive-index certificate. The data
source mapping and state-terminal hypotheses remain necessary.

## Validation

  python3 -B research/test_b39_b40_hybrid_tree.py
  python3 -B research/test_b39_b40_b41_interval_tree.py
  python3 -B research/test_b41_full_metric.py
  python3 -B research/test_b39_b40_complex_node.py

Eight new focused tests cover mixed-node spectral success beyond
the literal count, rank, extra global columns, retained projected
positive Gram, zero-copy preservation, duplicate/missing/incompatible
IDs and complex local failures. All previous tests in the three
related suites pass. Synthetic reference data only; no actual
upstream certificate, formal replay, dispatch or policy change.
