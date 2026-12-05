# Outward-interval real signed-tree inertia receipt (2026-12-05)

Extends the exact real-point integration of PR #571 to rational outward
interval enclosures. This is a normalized reference schema, not the
unpublished original certificate or its complex realification parser.

## Sound local and global chain

Every scalar matrix/vector entry is a closed rational interval; matrix
realizations are symmetric by construction. Each child front, leaf and
negative column is assigned exactly once to its tree owner. Compute the
interval node input from owned leaves and child fronts. For each node
use the real-point residual and errors of REAL_SIGNED_TREE_RATIONAL_
CERTIFICATE_20261205.md, evaluated by interval addition, multiplication
and exact square enclosures on Gram diagonals. Let K^+_ij be the sum
of upper absolute residual and two enclosure errors. Every actual
weighted row cost is bounded above by

    K^+_ii + sum_(j!=i) (w_i^+ / w_j^-) K^+_ij.

The diagonal weight ratio is exactly one. Require this upper bound
<=rho_i^- and all w_i^->0, rho_i^->=0. On each pivot require
0<s_i^- <= s_i^+ <= delta_i^- - rho_i^+. These suffice for every
realization of the local signed inequality.

For the root-front interval box, let C be its rational midpoint and
R_ij its entrywise radius. Symmetry and 2|x_i x_j|<=x_i^2+x_j^2
imply front_root >= C-diag(sum_j R_ij). Check this lower matrix PSD
with exact point Schur elimination, including singular cases.
This is sufficient, not necessary.

Telescoping the local bounds gives, for every consistent actual
realization, totalForm >= rootForm >= D-YY^T. The fixed positive
diagonal D uses the sums of pivot slack LOWER endpoints; the real
columns Y retain all uncertainty intervals and multiplicity. The
same index and quotient-metric theorems therefore apply uniformly.
No independent common subspace is required. No correlation is
assumed beyond symmetry and repeated tree objects; interval
overestimation may cause failure but never permits a false pass.

A gauge coordinate is discarded only when every entry in its row
of the assembled rootForm interval is exactly [0,0]. This is a
sufficient structural test; cancellation identities may require a
more refined correlated representation. IsState for the actual
totalForm, Q(v0)<=0 and leaf/PDE correspondence remain assumptions.

## Nonpoint synthetic example

Two pivot coordinates with delta=2, radius=1/4 and slack=7/4,
root and base zero, weights one. The leaf and approximate input
are fixed diag(339/200,-7). Negative columns are (s,0), (0,3),
where s in [1/2,3/5]. The first residual absolute upper bound is
11/200 and the second zero. All local row bounds pass. The
normalized Gram bad index at tau=1/2 is one, despite two columns
and a budget of one. With L=0, the conditional retained-state
lower metric is 7/8. The fixed synthetic state Q(z)=339 z^2/200
satisfies the state inequality.

## Reproduction and limits

    python3 -B research/test_real_interval_signed_tree.py

Exact rational endpoints with bounded syntax, dimension n<=8,
at most six columns, sixteen nodes and thirty-two leaves. Uses
existing exact Schur and basis-free terminal code. It is not a
complete interval solver, a scalable upstream parser, or a Lean
proof. A rejected or inconclusive receipt is not a disproof.
No actual certificate artifact, IsState/PDE correspondence, Lean
build, native acceleration or worker dispatch is claimed.
