# Real signed-tree inertia and terminal receipt (2026-12-05)

This connects the existing real-point signed-tree local comparisons
to PRs #547, #551 and #560. It does not replay upstream interval
data or verify a concrete Navier–Stokes state.

## Conditional chain with checked finite-dimensional inputs

The original REAL_SIGNED_TREE_RATIONAL_CERTIFICATE_20261205.md gives
the weighted row-cost local comparison. At each tree node, it implies

    nodeInput >= front + Diag_pivot(slack) - Y_node Y_node^T.

Check all local costs, positive pivot slacks, root-front PSD, complete
pivot coverage and rooted ownership. Telescoping cancels every nonroot
front and gives totalForm >= rootForm >= D-YY^T, where D is the sum
of pivot slacks and Y contains every real negative column with
multiplicity. No raw column-count hypothesis is used in this step.

The refactored assemble_real_point_tree returns exactly these
matrices and costs without asserting a dimension conclusion.
The original verify entrypoint still enforces len(columns)<=b and
returns its prior count-based receipt. Its tests remain unchanged.

The separate verify_tree_terminal first checks every local condition,
then additionally verifies totalForm-rootForm PSD by exact Schur
elimination. It computes the normalized index input from the actual
checked slacks and columns, rather than trusting user-supplied D/Y.
The new inertia bound is an alternative sufficient dimension test,
not a silent modification of the upstream count predicate.

For a slaved gauge E, exact zero rows of rootForm establish the
quadratic independence condition on rootForm. Independence of
totalForm is unnecessary: IsState for totalForm, if independently
established, transfers to rootForm by the checked comparison.
Apply the basis-free terminal metric to rootForm and the retained
coordinates. A passing receipt therefore yields Q>=0 and the strict
weighted retained-state estimate of PR #560 **conditional on the
actual IsState and Q(v0)<=0 hypotheses**. Neither is checked here.
For an all-gauge slaved space the terminal result is trivial under
the same state hypotheses.

## Strict synthetic example

Two coordinates, one slaved and one free. Let the child front be
diag(0,-8), the root front zero, child pivot slack 1 in coordinate
0, and root pivot slack 1 in coordinate 1. The child negative
column is (1/2,0); the root negative column is (0,3). One leaf has
form diag(3/4,-8), and all local row costs are zero.

The root and total forms equal diag(3/4,-8). The raw count condition
2<=1 fails. D=I and the normalized Gram eigenvalues are 1/4 and 9.
At tau=1/2 there is exactly one bad direction. For L=0 the receipt
certifies the conditional terminal bound Q(z)>z^2/2 for z!=0.
The explicit synthetic state Q(z)=3z^2/4 satisfies the state bound.

## Limits and tests

    python3 -B research/check_real_signed_tree.py --self-test
    python3 -B research/test_real_signed_tree_inertia_terminal.py

The alternative is capped by the inertia reference dimensions
(n<=16, m<=6). This is a real-point checker only, not an interval
tree assembler or complex realification parser. It does not
validate the actual upstream fields, leaf/PDE correspondence,
full Lean theorem or any finite-time singularity. No automatic
Moana execution or fleet dispatch is enabled.
