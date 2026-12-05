# B.41: exact local-frame covers

Conditional reference verifier on the unit square. The actual upstream PDE correspondence and complete numerical certificate remain unverified.

Given C(x,y), a threshold tau, and target positive index r, one can choose different polynomial rectangular frames on different closed dyadic cells. Each local frame uses normalized cell coordinates (u,v) in [0,1]^2; the checker reconstructs C(x0+h*u,y0+h*v) by exact binomial expansion, not a caller-supplied local matrix. Each local exact or weighted-debt block-index proof gives at least r eigenvalues of C strictly above tau on its cell. A complete prefix-free dyadic quadtree cover guarantees the conclusion at every point, including shared boundaries. No compatibility or continuity of frames on cell boundaries is required for this pointwise statement.

Input schema navier_stokes.local_frame_cover.v1:
- dimension 1..16, upper-triangular form_terms, canonical rational threshold, min_positive 1..dimension, max_depth 0..6, max_cells 1..256.
- leaves: exact objects with path, frame_dimension, frame_terms, blocks, weights. Null weights use exact block separation; a list of positive rational weights uses the weighted debt checker.
- path digits 0,1,2,3 mean (lower x, lower y), (lower x, upper y), (upper x, lower y), (upper x, upper y), respectively. Paths must be prefix-free with exact Kraft sum one. The root path is empty.
- the global budget includes all outer quadtree nodes and each local block search's nodes. Successful inner covers are independently replayed. Arithmetic caps remain in force.

Example C=diag(3/4-x,x-1/4): a first-coordinate frame certifies the left half, and a second-coordinate frame certifies the right half. Neither of those fixed coordinate frames is positive on the full square. Four depth-one leaves give a uniform strict positive-index lower bound of one.

Six focused regressions cover changing frames, wrong local frame, incomplete/overlapping paths, global budget and target, two-axis affine restriction, and weighted debt. No dispatch authority or full certificate claim.
