# One-sided second-order cell matrix certificate

Date: 2026-12-05. Conditional fork-owned reference result; not an actual
Appendix B certificate or a proof of blow-up. Complements scalar PR #492
and matrix Bernstein PR #500 without relying on their implementations.

## Theorem (rectangular curvature certificate)

Let A be a symmetric real matrix-valued C^2 function on
R=[a,b] x [c,d]. Assume A_xx <= Kx I and A_yy <= Ky I in Loewner
order, Kx,Ky nonnegative. Write Lxy A for bilinear interpolation of
its four corner values. Then on R,

    A(x,y) >= Lxy A(x,y)
       - [Kx (x-a)(b-x) + Ky (y-c)(d-y)] I / 2.

In particular, if each corner matrix is >= (lambda+delta) I with

    delta = (Kx (b-a)^2 + Ky (d-c)^2)/8,

then A >= lambda I everywhere, including the boundary.

Proof: for any real v, subtract Kx ||v||^2 x^2/2 from v^T A v;
the resulting function is concave in x. Its chord inequality gives
the x interpolation bound with the displayed quadratic correction.
Apply the y bound to the x endpoint values and use their nonnegative
interpolation weights. The x correction is independent of y, so the
two errors add. Bilinear interpolation is a convex combination.
Each quadratic factor is at most one fourth the squared side length.
The one-dimensional factor 1/8 is sharp for A(x)=Kx(x-mid)^2 I/2
on a symmetric interval. No mixed derivative bound is required.

Only upper curvature matters; negative curvature helps the lower
bound. Affine and bilinear matrices need no curvature penalty.

## Exact rational upper curvature

For A=sum Cij x^i y^j on the unit square, let
g(C)=max_r(C_rr+sum_{s!=r}|C_rs|). By the symmetric Gershgorin
bound C<=g(C)I (also directly by 2|v_r v_s|<=v_r^2+v_s^2).
On each closed nonnegative rectangle, the monomial in each second
derivative lies between its values at the lower and upper corner.
Multiply its upper endpoint by g if g>=0, its lower endpoint if
g<0. Multiply by i(i-1) or j(j-1), sum over terms, and clamp at
zero. This gives sound Kx and Ky even if the coefficient matrices
are indefinite or negative semidefinite. All quantities are rational.

A symmetric rational corner matrix is PSD iff all principal minors
are nonnegative. Necessity follows by restriction to coordinate
subspaces. For sufficiency, det(tI+M) is a polynomial whose
coefficients are sums of principal minors, with leading coefficient
one. Hence det(tI+M)>0 for t>0, excluding any negative eigenvalue.
A negative principal minor at an actual corner is a counterexample
to the proposed bound; a negative minor after the extra curvature
shift alone only signals an unresolved cell.

## Completeness under strict margin

If A>= (lambda+mu)I globally, mu>0, use the root curvature upper
bounds Kx0,Ky0 for every subcell. The local formula is no larger
because monomial extrema contract. A dyadic square of side h has
delta <= h^2 (Kx0+Ky0)/8. Hence every leaf passes at any depth D with

    4^D >= (Kx0+Ky0)/(8 mu).

This gives quadratic convergence, rather than a first-order
variation estimate, and an explicit uniform-depth bound. Adaptive
subdivision may need fewer cells. A finite budget or zero margin
can remain inconclusive. If a strict violation exists, continuity
and density of dyadic vertices detect it in the unbounded method.

## Reference implementation

    python3 -B -m unittest discover -s research -p test_cell_matrix_curvature.py -v
    python3 -B research/cell_matrix_curvature.py input.json

Schema navier_stokes.cell_matrix_curvature.v1 accepts dimension,
terms [row,column,x exponent,y exponent,canonical rational],
threshold, max_depth, max_cells. Only upper triangular entries are
provided; they are mirrored exactly. Bounds: dimension <=4, degree
<=6 each, depth <=6, visits <=256, 64 KiB input. CERTIFIED exits 0;
COUNTEREXAMPLE and INCONCLUSIVE exit 1; invalid input exits 2.
The certificate uses no floating point and checks every leaf.
The method can accept matrices with negative coarse Bernstein
coefficients, e.g. (x-1/2)^2+1/16 at threshold 1/16 on the root.
Conversely Bernstein can certify cases this sufficient bound misses.

The actual upstream coefficients, interval/transcendental mapping,
cell coverage and entire certificate are not verified. No claim of
PDE existence, instability, or finite-time breakdown follows.
