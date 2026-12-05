# Source-shaped complex B.39/B.40 node enclosure and realification

2026-12-05. Conditional exact-rational reference verifier. This addresses
the complex-node branch omitted by the real normalized tree checker
(PR #634/#642). No actual upstream certificate data or full formal replay.

## Lean-side correspondence and restrictions

Inspected CellLayerChallenge.lean declarations SignedTree,
CoordinateRealification.matrix, pivotImage, slackOn, ComplexNodeData,
realColumns and PassesComplexNodeEnclosure (roughly lines 2050–2250,
file at fork commit 79b0ccba5614cda1de65ea9586315b515050d958).
The source branch is Hermitian, uses the complex magnitude in B.40,
and scales real restrictions by a nonnegative factor t. It requires
an injective assignment of the two realified copies of each complex
negative column to the global real column table. Values must match
sqrt(t) times the real and imaginary parts of E^H times the column.

This implementation checks a sufficient bounded interval subclass:
each row of the fixed complex coordinate matrix E has one optional
real coordinate and one optional imaginary coordinate with sign ±1.
On pivots their owned coordinates must be distinct when both exist.
Lean only requires the sign-square/ownership condition on pivots;
requiring ±1 also on nonpivots is a restriction of this verifier.
The raw complex input/base must be actual Hermitian matrices enclosed
in the supplied symmetric interval structure. A point/interval factor
t must be nonnegative. All source data correspondence remains a
separate obligation.

## B.40 in source coordinates

Let H,K be complex Hermitian input/base, P the pivot set, p pivot
values, m radii, w positive weights, U+,U- the source columns.
Let A,B be the symmetric entrywise-nonnegative input/front errors.
Enclose
  R = H - diag_P(p) - U+ U+^H + U- U-^H - K.
For complex interval z use the upward dyadic square-root enclosure
of maxabs(Re z)^2+maxabs(Im z)^2. The squared lower/upper dyadic
endpoints are checked by integer comparisons; exact dyadic roots
(including zero) require no upward rounding. Verify each row bound
  sum_j (|R_ij|^+ + A_ij^+ + B_ij^+) w_i^+/w_j^- <= m_i^-.
For arbitrary complex z, the weighted Young inequality implies
the real quadratic residual and the two error terms together cost
at most sum_i m_i |z_i|^2. The weight orientation in this row bound
is the source orientation, not its reciprocal.

## B.39 comparisons in global real coordinates

Write z=E x for real x. Reconstruct global real node input N from
leaves and child fronts (the caller supplies the enclosure here).
The two source conditions are
  q_N(x) >= t Re(z^H H z) - t |z|^T A |z|,
  t Re(z^H (K-diag_nonpivot(m)) z) >= q_V(x)-t |z|^T B |z|.

Compute the real restrictions by sparse exact complex interval
congruence. For each source row i, define a nonnegative linear lower
bound on |z_i| using |x|: coefficient 1 if it owns just one coordinate,
coefficient 7/10 on each when it owns both. The latter is justified by
(7/10)^2 (a+b)^2 <= (98/100)(a^2+b^2) for a,b>=0.
Absent coordinates contribute zero. The resulting matrix L has
|E x| >= L |x| componentwise. Since t,A,B are nonnegative
entrywise in these error terms, t^- L^T A^- L and t^- L^T B^- L
are sufficient lower error forms. Use these lower forms in the
existing real B.39 weighted comparisons, with independent positive
global comparison weights. Lower (rather than upper) error bounds
are essential here because an increased error makes the source
comparison easier. Sparse accumulation is O(source_dimension^2)
for the congruences and error forms, apart from dense outputs.

## Local real receipt

Combining the two comparisons and source B.40 yields
  q_N >= q_V + t sum_(i in P) (p_i-m_i)|z_i|^2
                + t ||U+^H z||^2 - t ||U-^H z||^2.
The pivot ownership rule gives |z_i|^2 as the sum of the two
owned squares (or a single square). Sum signed p_i-m_i over all
owners of each global pivot before scaling and checking its slack;
a source row's individual difference need not be positive.
The image of the pivot set is required to equal the supplied global
pivot set. For each global pivot the positive slack upper endpoint
is at most the lower bound on t times the sum of its source slacks.

For each complex column u, compute E^H u and enclose both
sqrt(t) Re(E^H u) and sqrt(t) Im(E^H u). The dyadic sqrt enclosure
uses integer isqrt, with lower and upper endpoints valid for all t
in the box, without floating-point arithmetic. Preserve one real
copy per part, including zero vectors, in the source sum-type order
(all real copies, then all imaginary copies). Since
  t |u^H E x|^2 = (x^T sqrt(t) Re(E^H u))^2
                   + (x^T sqrt(t) Im(E^H u))^2,
the projected receipt is
  N >= V + diag(global_slack) + Z+Z+^T - Z-Z-^T.
The actual projected columns are correlated with the source data;
the returned boxes are enclosures, not arbitrary replacement
columns in this inequality.

The checker returns a local receipt only. It does not verify the
global-column injection, the expected complete global inventory,
actual leaf assembly, or the source interval provenance. Extra
global negative columns at a node may be subtracted safely as PSD
Gram terms, but the source injection and exact identification of the
required columns must be established before claiming correspondence.

## Validation

  python3 -B research/test_b39_b40_complex_node.py

Nine focused tests cover exact factor/embedding, irrational scaling,
100 independent exact square-root endpoint checks, 64 independent
quadratic-congruence evaluations, complex residual magnitude,
sufficient lower B.39 error, repeated pivot ownership, interval
factor, and malformed input. No authentic source certificate,
formal build, worker dispatch, native build or policy change.
