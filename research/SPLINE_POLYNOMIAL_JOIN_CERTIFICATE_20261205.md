# Exact polynomial trace certification for Appendix B chart joins

Classification: exact finite-dimensional equivalence for the normalized
real-rational chart subset; not an upstream certificate replay.

## Gap and theorem

The existing scalar-jet reference checkers (interface_join_audit.py and
moana-kernel/packs/navier_stokes/c2_plane_join) validate supplied scalar
values. Lean's CellLayerChallenge.lean, at source revision
ad53419de079eb8f95f60313473374624a348546, uses polynomial identities:
IsTensorMesh, SplineJoins a, and IsJoinedScalar a. In particular,
atFirst and atSecond preserve the polynomial in the tangential coordinate.

Let the upper/lower halves be rectangular tensor meshes of [0,1]^2 with
strict rational breakpoints, identical t breaks, possibly different x breaks,
and a complete piece array of rational polynomials P(t,x) in global chart
coordinates. For a=0,1,2 define the x derivative trace at x=b by

    T_x(b,o;P)(t) = sum_{i,j>=o} c_ij (j)_o b^(j-o) t^i,

where the sum means all i>=0 and j>=o, and (j)_o is the falling factorial
(with (j)_0=1). Define T_t analogously with i and j interchanged.

The normalized IsJoinedScalar conditions are equivalent to the following
finite tests:
1. strictly increasing meshes, endpoints 0,1, and all cells supplied;
2. for each internal time interface, all adjacent T_t traces equal for
   orders 0..a; for each internal height interface, all adjacent T_x equal;
3. common time breaks and, on every plane cell,
   T_x(0,o;upper) = (-1)^o T_x(0,o;lower), for all o<=a.

Proof: termwise differentiation and substitution give the displayed trace
coefficients, including all multiplicities. Equality of sparse coefficient
maps (after removing zeros) is polynomial equality over Q, hence also over
C via the canonical embedding. Conversely the embedding is injective and
monomials are linearly independent; the Lean polynomial identities imply
coefficient equality. The loops enumerate every interface in the stated
tensor meshes, without relying on a supplied interface list. Reflection
x=-eta accounts for (-1)^o. On each edge, differentiating the trace
identity tangentially gives all mixed partial traces of total order <=a.
Continuity extends to corners; adjacent quadrant jets agree through shared
edges. Gluing on the finite rectangular partition thus yields C^a in the
signed chart interior (one-sided derivatives on the outer boundary).
This does not by itself prove physical-coordinate regularity at chart
singularities, coefficient decay, or Lipschitz constants.

A pointwise false-acceptance example is a difference t(1-t)x: the value
and both x derivative jets agree at t=0 and t=1, but the first normal
trace differs on the interior. Even endpoint sampling at both ends is
insufficient; coefficient equality rejects this example.

## Normalized input and scope

Run:

    python3 -B research/spline_polynomial_join_audit.py normalized.json
    python3 -B -m unittest discover -s research -p test_spline_polynomial_join_audit.py -v

Input keys: schema = navier_stokes.spline_polynomial_joins.v1,
join_order in {0,1,2}, upper, lower. Each half has t_breaks, x_breaks,
pieces (array indexed by t cell then x cell). Each polynomial is an array
of distinct [t exponent, x exponent, canonical rational string] monomials;
[] is the zero polynomial. Coefficients are global chart monomials, not
cell-local coordinates. Example: [[1,1,"2"],[0,2,"3"]] is 2tx+3x^2.

Resource limits deliberately reject larger normalized inputs: 1 MiB JSON,
degree <=32 in either variable, <=256 cells and <=8192 supplied terms per
half, rational strings <=96 characters. Rejection outside those limits
is not a claim of mathematical invalidity. No numerical tolerances or
float equality are used. This real-rational subset does not cover general
complex/algebraic coefficients or an unpublished upstream serialization.
Use order 2 for strain/vorticity and order 0 for eps/mu when mapped to
the appropriate fields; the checker does not establish field identity
or completeness of the upstream collection of multipliers.

## Next dependency

Obtain the released certificate, map each multiplier's actual cell data
to this normalized representation (including chart conventions and
coefficient type), then verify all required fields and the remaining
coercivity/interval inequalities. A passing report has
upstream_mapping_verified=false and full_certificate_verified=false.
No blow-up conclusion follows from joins alone.
