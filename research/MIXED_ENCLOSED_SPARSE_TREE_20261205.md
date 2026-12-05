# Mixed tree: explicit complex errors and sparse terminal inertia

Integrates the standalone sparse inertia diagnostic (PR #615) and
complex comparison-error checker (PR #623) into the bounded mixed
reference tree from PR #605.

The new node kind "complex_enclosed" has local keys node, input_error,
front_error, allocation. The first is the complex-node schema; the
errors are symmetric nonnegative interval boxes in complex coordinates.
Allocation may be null for the default rational norm witness. The
actual input box is reconstructed from child fronts and owned leaves,
rather than supplied by this local node. The actual front is the
node's own front box. Both comparisons and the combined residual/error
row budget are checked before any gains or columns are accumulated.

The weighted terminal path now converts split negative columns into
the sparse schema and uses exact support decomposition and component
inertia bounds. It retains the previous small-column sufficient
test when applicable. Omit rows are optional principal-subspace
witnesses, not a change in target dimension. Gauge reduction removes
only the certified exact zero rows of the lower form and is applied
before the sparse index bound. The quotient metric is unchanged.

The global mixed-tree column cap is now 16 nodes times 6 local real
columns = 96, instead of six. The standalone sparse diagnostic allows
larger inputs; the mixed tree remains restricted to eight real rows,
six complex local rows, sixteen nodes, and thirty-two leaves. The
standalone sparse terminal metric remains limited to sixteen rows
because of the dense quotient metric computation.

Run:
    python3 -B research/test_mixed_enclosed_sparse_tree.py
    python3 -B research/test_mixed_interval_signed_tree.py

Three new tests cover a mixed tree with both nonzero comparison errors,
a twelve-column tree passing the sparse path, and sparse gauge/free
quotient behavior including rejection of malformed discarded inputs.

No actual upstream tree, numerical certificate, PDE state, Lean
build, native build or worker dispatch is asserted.
