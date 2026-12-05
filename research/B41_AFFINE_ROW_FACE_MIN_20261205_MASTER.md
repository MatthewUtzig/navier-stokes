# B.41 correlated affine-row decision by exact stationary faces (2026-12-05)

Classification: conditional finite-dimensional extension and bounded rational
reference checker. Builds on PR #599, merge
83d5b4f7623fc1bbe23d820ec67381c4023cac7f.
No upstream Appendix B certificate, Lean replay or PDE blow-up verified.

## Exact constrained quadratic minimum

Let B be a nonempty compact rational coordinate box in R^p, allowing
degenerate sides, and F=B intersect {E x=e}, with rational E,e.
Let q(x)=x^T Q x+2g^T x+c, where Q is rational symmetric (possibly
indefinite), and all coefficients are rational.

For each coordinate face (free, fixed to lower, fixed to upper; a
degenerate coordinate is fixed), combine its fixed equalities with Ex=e
into A x=a. Skip inconsistent systems. Let N be a rational basis of
ker A. Impose the further linear stationarity equations

    N^T (Q x+g)=0.

Keep the solution only if this combined rational system has a unique
solution and that solution belongs to B. Take the least exact q among
the retained points. If there are no retained points, F is empty.
This needs at most 3^p face systems (two rational eliminations per face).

Proof: if F is nonempty, select a global minimizer x_* with the maximum
possible number of active coordinate bounds among global minimizers.
Use exactly those active bounds as the face equations. All other
coordinates are strictly interior, so every direction in ker A permits
small motions of both signs. First-order optimality gives the stated
stationarity equations. If the combined system has a nonzero null
direction d, then A d=0 and N^T Q d=0. Because d lies in ker A, one
has d^T Q d=0, and stationarity at x_* gives d^T(Q x_*+g)=0.
Consequently q(x_*+t d)=q(x_*) for all real t. The box is bounded, so
following the line to its first new boundary preserves feasibility and
the minimum, increasing the number of active coordinates. Contradiction.
Thus this face has a unique stationary solution, namely x_*, and it is
rational. Every retained point is feasible, so taking the minimum gives
the exact global minimum. This proof also handles flat and singular Q,
degenerate boxes, and redundant affine constraints. No convexity assumed.

## Application to B.41

Under PR #599's external normalized lower bound H>=D-YY^T, now let
one row vary as a+sum_h x_h b_h over the box, with all other rows
constant. The same rational fixed-block congruences reduce
tau D-YY^T to a constant block of positive index r and residual

    [[0_j, v(x)], [v(x)^T, s(x)]],

where v is affine and s quadratic. If r>=n-bad_budget the test passes.
If r+1<n-bad_budget every parameter fails. Otherwise, the necessary
and sufficient condition is s>0 on F=B intersect {v(x)=0}, since a
nonzero coupling gives one positive direction regardless of s.
The constrained quadratic algorithm above decides this condition,
treating empty F as vacuous success and rejecting equality. Failure
returns a rational bad parameter for the lower form, not a counterexample
to H or to the PDE. The subspace may depend on x; a uniform positive
eigenvalue gap follows from compactness but its magnitude is not computed.

Correlations within the uncertain row are represented exactly by its
affine parameterization, rather than enclosing each entry independently.
This is not a method for arbitrary multirow uncertainty.

## Validation

    python3 -B research/check_b41_affine_row_schur.py
    python3 -B research/check_b41_affine_row_face_min.py

X48 scratch: 244 deterministic rational cases with one, two and three
parameters (91 accepted, 153 declined), 774 independent characteristic-
polynomial inertia comparisons, 120 one-parameter oracle comparisons.
Explicit tests cover an interior minimum, a flat direction, empty
feasible set, constrained minimum, indefinite form, singular coupling
and strict equality rejection. The face theorem proves interior
soundness; grid comparisons are regressions only. Reference limits:
p<=4, n,m<=12, 128-bit input rationals and checked 4096-bit work
rationals, with invalid or oversized inputs rejected by exception.
No fleet dispatch, Zig acceleration, or actual upstream numerical input.
