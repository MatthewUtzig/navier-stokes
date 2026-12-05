# Sharp two-sided interval certificates for similarity-time BKM

Date: 2026-12-05. Status: conditional scalar reduction; exact-rational
certificate checker. Complements the lower-only overlap theorem in PR #485.
Not a Navier–Stokes trajectory construction or an unconditional blow-up proof.

## 1. Receipt model

For one actual unforced classical Navier–Stokes trajectory and one fixed
similarity scaling, let \(g(s)=\|\operatorname{curl}U(s)\|_\infty\ge0\).
Physical BKM mass equals similarity-time mass (see PR #485). Suppose
finitely many independently certified interval inequalities are available:
\[
 \int_{a_i}^{b_i} g(s)\,ds\ge l_i,\qquad
 \int_{c_i}^{d_i} g(s)\,ds\le u_i .
\]
All endpoints are finite, nonnegative, strictly ordered within each interval;
all masses are nonnegative. Lower bounds may be obtained from signed curl
witnesses. Upper bounds must be separately proved or certified on the SAME
trajectory; neither the lower witness nor the verifier creates such a bound.

For example, lower weights 2 on both [0,2) and [1,3) yield a sharp
lower-only bound of 2. If the independently justified overlap upper bound
on [1,2) is 1, inclusion-exclusion raises the sharp bound to 3.
If the overlap upper bound is zero, the sharp bound is 4.

## 2. Difference-constraint graph

Let \(t_0<\cdots<t_m\) be all distinct endpoints and define
\(F_j=\int_{t_0}^{t_j}g\), so \(F_0=0\). Encode an inequality
\(F_v\ge F_u+w\) as a directed edge \(u\to v\) of weight \(w\).
The graph has three kinds of edges:

- monotonicity \(j-1\to j\) with weight 0;
- lower receipt \(a_i\to b_i\) with weight \(l_i\) (endpoint indices);
- upper receipt \(d_i\to c_i\) with weight \(-u_i\).

Every vertex is reachable from vertex 0. If a directed cycle has
strictly positive total weight, summing its inequalities gives
\(0\ge\text{positive}\), so no nonnegative scalar density can realize
all receipts. Such a cycle is an independently checkable contradiction.

Conversely, if no positive directed cycle exists, let \(D_j\) be the
maximum weight of a directed walk from vertex 0 to vertex \(j\).
Every walk can be shortened to a simple path without decreasing its
weight, by removing nonpositive cycles. Thus each maximum exists,
\(D_0=0\), and \(D_v\ge D_u+w\) for every edge. Monotonic edges
give \(D_j-D_{j-1}\ge0\). Define a piecewise-constant density
\[
 g_*(s)=\frac{D_j-D_{j-1}}{t_j-t_{j-1}}
 \quad(t_{j-1}\le s<t_j),
\]
zero elsewhere. It realizes every interval inequality exactly in the
sense of satisfying its bound.

Every admissible density has \(F_j\ge D_j\), by summing inequalities
along a maximizing path from vertex 0. Therefore the optimal universal
lower bound on the total mass is
\[
 \boxed{\inf_g\int_0^\infty g(s)\,ds=D_m.}
\]
The density above attains the infimum in the abstract scalar model.
This is not a claim that it is an actual PDE vorticity profile.

The proof yields two forms of certificate:
1. a positive directed cycle, proving the receipts are inconsistent;
2. a path from 0 to \(m\) of weight \(D_m\), together with nonnegative
   cell masses of total \(D_m\) satisfying all receipts.

The empty input has optimum zero. With no upper receipts all edges go
forward in time; the longest-path recurrence reduces to the weighted
disjoint-window packing theorem in PR #485. Upper receipts permit
backward edges and can produce stronger bounds than disjoint packing.

## 3. Implication for the completion program

Sound receipts on one actual trajectory with unbounded finite feasible
optima imply divergence of the physical BKM integral. A positive-cycle
certificate rejects inconsistent premises. It is NOT by itself a
blow-up theorem: one must show which premise is contingent on smooth
continuation and which other premises hold independently.

A continuation-dependent upper bound can, for instance, be justified
from a hypothesized finite physical vorticity maximum on a compact time
interval. The change of variables then gives an upper receipt on the
corresponding similarity-time window. To exclude continuation, the
proof must treat the upper-bound parameter as unknown and discharge
all possible finite values, not pick a convenient small value.

## 4. Reproduction and evidence boundary

The companion standard-library checker accepts an object with arrays
"lower" and "upper"; each element has exact rational "start", "end",
and "mass" fields. Integers or rational strings are accepted; floats
and booleans are rejected. It uses finite longest-walk relaxation and
returns a positive-cycle certificate or a matching lower path and
feasible cell-mass certificate. Verification is separate from search.

Run: python3 -B -m unittest -q test_dss_bkm_two_sided_intervals

This module is scalar proof infrastructure, not a fleet admission
service. No remote worker receipt, identity, signature, trajectory
hash, interval enclosure, profile existence or certificate replay is
established by these arithmetic tests.
