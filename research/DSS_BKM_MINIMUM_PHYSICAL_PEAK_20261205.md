# Exact minimum physical vorticity peak from interval receipts

Date: 2026-12-05. Status: conditional scalar reduction and exact-rational
parameter certificate; no Navier–Stokes solution constructed.
Parents: the overlapping BKM budget (PR #485) and two-sided interval
constraint theorem (PR #498).

## 1. Physical-time formulation

Let \(u\) be a classical unforced incompressible Navier–Stokes solution
on \([0,T)\) with smooth finite-energy data and the hypotheses of the
usual smooth continuation criterion. Set \(f(t)=\|\operatorname{curl}
u(t)\|_\infty\ge0\). Under backward similarity scaling the integral of
\(f(t)\,dt\) equals the integral of the rescaled vorticity maximum
\(g(s)\,ds\). Thus independently certified BKM receipts can be
expressed in physical time.

Suppose a finite set of lower and upper interval mass bounds is
available on one fixed physical trajectory, with all endpoints in
\([0,T)\). Let \(t_0<\cdots<t_m\) be their distinct endpoints. Let
\(K_*\) be the infimum of \(\|f\|_{L^\infty([t_0,t_m])}\) among all
nonnegative scalar densities realizing the bounds. This is an abstract
optimization, not an existence assertion for a PDE solution.

To impose the unknown peak cap \(K\ge0\), augment the two-sided
interval graph from PR #498 by a backward edge \(j\to j-1\) with
weight \(-K(t_j-t_{j-1})\) for every elementary cell.
An actual cap implies these cell mass inequalities. Conversely a
feasible nonnegative cell-mass vector realizes the cap by taking the
density constant on each cell, equal to mass divided by its duration.
Consequently the graph feasibility criterion is both necessary and
sufficient for the abstract finite cap problem.

## 2. Sharp cycle-ratio formula

For each simple directed cycle \(C\) of the augmented graph write its
weight as \(A_C-K B_C\), where \(A_C\) sums the fixed original edge
weights and \(B_C\ge0\) sums the cell durations contributed by the
new cap edges. A cycle with \(B_C=0<A_C\) is an intrinsic contradiction
in the original receipts, independent of any peak cap.

If the original receipts are consistent, every cycle with \(B_C=0\)
has \(A_C\le0\). Decomposition of a closed walk into simple cycles,
and the positive-cycle feasibility theorem of PR #498, give
\[
 \boxed{K_*=\max\left(0,\max_{C:B_C>0}\frac{A_C}{B_C}\right).}
\]
An empty inner maximum is omitted. The maximum is finite: the graph is
finite and all cell durations are positive. The infimum is attained
in the scalar model by the feasible piecewise-constant construction
at \(K=K_*\). For empty receipts the value is zero.

For rational physical endpoints and masses the optimum is rational.
In particular, no rounding or arbitrary selection of a continuation
parameter is required. A positive ratio cycle certifies a lower bound
on every possible peak, and a feasible mass vector at that cap
certifies optimality. If \(K_*=0\), nonnegativity is the lower certificate.

Example: lower mass 2 on each of [0,2) and [1,3), and upper mass zero
on [1,2). Each lower receipt alone forces peak at least 1; total
mass at least 4 over length 3 only forces peak at least 4/3. The
cycle-ratio optimum is 2: zero mass on the overlap forces mass at
least 2 in each of the two unit-duration outer cells.

## 3. Exact iterative certificate search

First check the original receipts for intrinsic inconsistency. Starting
at \(K=0\), run the two-sided graph checker with the cell capacities
\(K(t_j-t_{j-1})\). If feasible, stop. Otherwise it supplies a positive
cycle with \(B_C>0\), and update \(K\leftarrow A_C/B_C>K\).
Each step is a necessary lower bound on the true optimum. The
contradiction checker extracts a simple cycle, so the sequence strictly
increases through a finite set of cycle ratios; absent a resource
limit it terminates exactly at the optimum. A configured iteration
limit must report noncompletion, never an uncertified optimum.
No polynomial iteration bound is asserted here.

The returned certificate is independently checked using the two-sided
mass verifier and the exact ratio of a closed witness walk.
Intrinsic inconsistency is separately checked with the original graph.

## 4. Blow-up relevance and limitations

For an actual classical trajectory on [0,T), if finite families of
sound physical-time receipts give \(K_*\to\infty\), a smooth extension
through \(T<\infty\) is impossible: any such extension has a finite
vorticity maximum on the compact time horizon under the specified
regularity assumptions. It suffices to show unbounded required peak
caps, not to guess or fix one finite candidate cap. The lower-bound
mechanism does not on its own prove divergence of the scalar BKM
integral; that conclusion for a classical Navier–Stokes trajectory
follows separately by the continuation criterion.

When converting similarity endpoints to physical time, certify the
time transformation \(t=T(1-e^{-s})\) with exact or sound interval
arithmetic. Do not treat floating-point exponential evaluations
as exact rational times or infer upper capacities from an unsound
duration underestimate. The checker operates on exact rational
physical endpoints; it does not implement that conversion.

All receipts must refer to the SAME trajectory, time origin and
solution class; their mathematical provenance must be checked
externally. No actual profile, stable manifold, unforced trajectory,
or infinite sequence of certified witnesses is supplied by this note.

Reproduce with python3 -B -m unittest -q test_dss_bkm_minimum_peak.
The implementation uses check_dss_bkm_two_sided_intervals.py from
PR #498. It is pure standard-library scalar arithmetic, not a worker
admission or dispatch service.
