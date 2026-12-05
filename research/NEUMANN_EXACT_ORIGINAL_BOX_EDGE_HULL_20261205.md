# Exact original-box residual-square hull by edge reduction

2026-12-05. Conditional theorem and opt-in small-dimensional verifier.
Predecessors: #524 and #533 (signed and grouped residual squares).
This is stronger than an independent residual-entry box enclosure: it
keeps the correlations induced by the fixed approximate inverse.
No actual Appendix B numerical certificate or blow-up theorem is verified.

## Exact extremum reduction

Let V vary over an independent entrywise closed interval box and fix
rational B. Set R=I-VB. Rows of V, hence rows of R, are mutually
independent; columns within each residual row need not be independent.
Write C for the midpoint residual and D for the entrywise half-width
matrix (if V has midpoint A and radius E, C=I-AB, D=E|B|).

Fix i,j and choose the i-th row of V, x. Let r_k(x)=R_ik.
For each k != i, R_kj ranges exactly over [C_kj-D_kj,C_kj+D_kj].
These scalar ranges are achieved independently in distinct other rows.
Consequently, the conditional exact upper/lower endpoints for (R^2)_ij
are the two functions

    f_±(x) = r_i(x) r_j(x)
              + sum_{k != i} (C_kj r_k(x) ± D_kj |r_k(x)|).

The global lower endpoint is min_x f_-(x); the global upper endpoint is
max_x f_+(x).

**Edge theorem.** Both extrema can be realized with at most one original
row coordinate not at an endpoint of its interval.
Indeed, if an extremizer has at least two interior coordinates, choose
a nonzero direction supported on two of them and preserving the affine
function r_i (one homogeneous linear constraint). The maximal closed
segment in that direction inside the current box face has endpoints
with at least one more active coordinate bound. On it r_i*r_j is affine,
the C terms are affine, and the absolute-value sum is convex for f_+
and concave for f_-. Thus at least one endpoint is no worse for the
respective maximum or minimum. Iterate until at most one coordinate is
interior. The compactness of the original box ensures extrema exist.
Degenerate intervals cause no difficulty: ignore their fixed coordinates.

Each box edge is parametrized by t in [-1,1]. Each r_k is affine in t.
Split at the roots of nonconstant r_k, k != i, that lie strictly inside
the interval. On each resulting closed segment f_± is a quadratic.
Evaluate both endpoints and, if it exists in the segment, its stationary
point. All coefficients, roots and evaluations are rational for rational
input. Enumerating n*2^(n-1) edges (possibly repeated or degenerate)
therefore computes exact scalar hulls of every squared-residual entry.
The hull entries need not attain their extrema simultaneously.

For the left residual I-BV, use the transposed right-residual calculation
with V^T and B^T and transpose the resulting square hull.

## Inverse certification

Take M to be the absolute majorant of this exact hull. Since every
attainable residual lies within its independent residual-entry box,
M is entrywise no larger than the grouped-square majorant from #533.
For any supplied positive w, Mw<w proves I-R^2 invertible. Apply the
signed numerator and two descending supersolution refinements of #524
and #533. All successful same-weight, same-orientation grouped candidates
are preserved with no worse upper bound by monotonicity of the
supersolution recurrence; the first-power baseline is retained.

## Strict rescue with nonidentity B

    V0 = [[-1/16, 7/8], [1/4, 1/2]]
    B  = [[-2,2],[1,1]]
    V_ij in [V0_ij - 1/9, V0_ij + 1/9]

The grouped-square checker with default unit weights is inconclusive.
The exact original-box right squared residual hull is

    [[[-113/324,43/108],[-31/54,2209/5184]],
     [[-4/27,25/324],[-113/324,121/324]]].

Its absolute majorant has infinity norm 35/36 < 1. The upper
off-diagonal endpoint is strictly above the maximum over full-box
vertices: examining only vertices would be unsound. The exact edge
algorithm includes the required interior stationary point.

## Reproduction and limits

    python3 -B research/check_neumann_exact_original_box.py --self-test

The optional checker caps the dimension at six because edge enumeration
is exponential; it is not a replacement for large-matrix relaxations.
Use it for small blocks, targeted audit, and adversarial regression.
No production acceptance changes. The input matrix-box provenance and
paper theorem correspondence are still unverified. Exact finite samples
are regression checks; the uniform theorem is proved by edge reduction.
No fleet dispatch or large builds are needed.
