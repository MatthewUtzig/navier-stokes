# B.41: larger polynomial frames by exact block separation

Conditional reference verifier; no upstream PDE correspondence or full certificate claim.

Let C(x,y) be a real symmetric n by n matrix polynomial on the unit square and let tau be rational. Let P(x,y) be an n by k polynomial frame. Compute, using exact rational polynomial arithmetic,

    R = P^T (C - tau I) P.

Suppose R is block diagonal with blocks R_j of order at most four, and each R_j has at least r_j strictly positive eigenvalues at every parameter point. Then C has at least sum_j r_j eigenvalues strictly greater than tau at every point.

Proof: fix a point, choose positive subspaces W_j of dimensions r_j, and form their direct sum W. R is strictly positive on nonzero W. If P w = 0 then w^T R w = 0, so P is injective on W even if P is not injective on all of R^k. The image P W is a subspace of the same dimension on which C-tau I is strictly positive. Sylvester's law (or the maximal-positive-subspace characterization) gives the claimed bound. The choices may vary pointwise: no assertion of a continuous eigenbasis is necessary. No inverse or approximate rank computation is trusted.

The subtraction of tau I must occur BEFORE pullback; subtracting tau I after a nonorthogonal change of basis is generally unsound.

## Input and bounds

Schema navier_stokes.polynomial_block_index.v1:
- dimension n in 1..16, frame_dimension k in 1..n.
- form_terms: upper-triangular [i,j,x_degree,y_degree,canonical rational string] terms of C.
- frame_terms: rectangular terms of P, same encoding, tensor bidegree at most (2,2).
- threshold: canonical rational tau.
- blocks: ordered [width,min_positive] pairs partitioning k, width 1..4, min_positive 0..width, total positive request nonzero.
- max_depth <= 6, global max_cells <= 256.

The complete pulled-back polynomial is reconstructed before testing every off-block coefficient for exact zero. Blocks with zero requested index consume no cover cells and contribute zero. Other blocks use the existing exact Bernstein/Descartes index search and SHA-bound independent replay. The cell budget is global for search, with one bounded replay of each successful cover. The arithmetic and characteristic degree limits are inherited from the reference checkers. Nonzero off-block terms and exhausted cover budgets give INCONCLUSIVE, not a negative mathematical result. No claim of full inertia or ambient positive definiteness is made beyond the certified positive index.

Tests include an eight-dimensional nonorthogonal polynomial shear at nonzero tau, a rectangular positive frame, dependent frame, coupling and wrong threshold rejection, global budget, skipped block and malformed input cases.

Run: python3 -B -m unittest discover -s research -p 'test_b41_polynomial_block_index.py'
