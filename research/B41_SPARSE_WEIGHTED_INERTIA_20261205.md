# Sparse weighted B.41 inertia certificate

Removes the six-column global ceiling for sparse reference diagnostics.
The implementation is bounded at 4096 rows, 8192 columns, and 65536
stored entries, with rational input and intermediate arithmetic caps.
No full upstream matrix or actual certificate has been supplied.

## Exact support decomposition

Let A=D^(-1/2) Z U Z^T D^(-1/2), where D is positive diagonal and U
contains nonnegative upper weights as in PR #588. Construct a graph of
coordinates: connect all rows in the nonzero interval support of each
positive-upper-weight column. Omitted entries are exactly zero.
For every realization, A is block diagonal over these connected
components (isolated rows without active columns contribute zero).
The number of eigenvalues >= tau therefore adds over the components.

For each component, take the minimum of the following independent
upper bounds for the number of bad eigenvalues:

* number of rows;
* number of active columns (rank bound);
* floor(trace_upper/tau), since A is PSD and tau>0;
* the principal coordinate dominance bound below;
* exact interval Schur inertia on the ambient matrix tau D - Z U Z^T
  when the component has at most six rows;
* exact interval Schur inertia on tau U^-1 - Z^T D^-1 Z when the
  component has at most six columns.

Both small-matrix tests follow by congruence and nonzero spectral
correspondence. Thus a component with many columns but few rows
can use ambient inertia; a component with many rows but few columns
can use column inertia. Point inputs have exact small-matrix inertia.
If starting endpoint bit sizes exceed the small-matrix budget,
only the other rigorous bounds are used.

## Sparse principal dominance

For a proposed set S of coordinates, let a_ij be the upper bound
on |z_ij| and define

    L_i(S) = sum_j u_j a_ij sum_{k in S} a_kj.

This is an upper bound for the absolute row sum of the penalty
restricted to S. Keep only those rows i in S with L_i(S)<tau d_i.
Restricting further decreases all these loads, so the shifted
matrix tau D - Z U Z^T is strictly diagonally dominant with
positive quadratic form on the retained coordinate space. This
follows directly from symmetric Young's inequality; it does not
require constructing the dense Gram matrix. If g rows are kept
in a component of size n_c, its bad index is at most n_c-g.

The optional omit_rows witness proposes coordinates excluded from
S. It does not reduce the ambient target dimension or change b.
Even without a good witness, the other component bounds remain valid.
Threshold equality is always treated as bad.

The sum of the component minima is an upper bound for all admissible
realizations. If it is <= b, the positive subspace dimension is at
least n-b, with strict D-margin (1-tau) for H>=D-Z W Z^T, W<=U.

## Input, complexity, tests

Each column has {"weight":[lo,hi],"entries":[[row,lo,hi],...]}.
Duplicate row entries within a column are rejected; distinct columns
remain distinct, even with identical values. All input intervals,
including zero-weight columns, are validated.

Support union-find, sparse trace and dominance traverse stored
entries without forming a global Gram matrix. Only small components
use dense rational matrices. Intermediate sums have a 4096-bit
cap; larger starting endpoints skip small elimination. This is
not a production large-scale performance claim.

Run: python3 -B research/test_b41_sparse_weighted_inertia.py

Seven tests cover 256 columns on one row, 32 disconnected blocks,
a large connected sparse dominance witness, equality and zero
weights, 80 independent exact rectangular inertia cases, interval
corners, and malformed inputs. A successful diagnostic does not
establish actual upstream mapping, IsState, or PDE blow-up.
