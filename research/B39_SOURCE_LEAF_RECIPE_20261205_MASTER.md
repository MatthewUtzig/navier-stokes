# Source-shaped TreeEntry.Leaf inventory and interval assembly

2026-12-05. Conditional normalized source recipe feeding the mixed
B.39/B.40/B.41 verifier from PR #661. It does not identify actual
upstream certificate bytes or prove the PDE leaf-form mapping.

## Exact source structure

In CellLayerChallenge.lean (realLeafForm, TreeEntry.Leaf, pieceForm,
creditEmbed, leafForm, leafNode, TreeConditionsGiven), the finite
leaf type consists of:
* one global leaf;
* every ordered pair of parts for every cell, even empty parts;
* both signs of every null pair;
* one leaf per credit patch, with coefficient 2.

The Lean AssemblyTreeState.lean theorems sum_pieceForm_eq,
quadValue_realLeafForm_eq and quadValue_totalForm_eq express the
corresponding partition, real-restriction and total-form identities.
In particular, realLeafForm P M is Re(P^H M P). The credit embedding
takes the indicated rows from the cell embeddings, rather than an
independent user-provided embedding. The source requires symmetric
piece-node ownership for (j,j') and (j',j).

## Normalized reconstruction

The new wrapper takes the cell embedding/form interval arrays,
complete part identities and source-row assignments, the ordered
piece-owner table, the global form, signed null-pair source forms,
credit forms and their cell/row owners. Independently supplied
expected cell/part, null-pair and credit identities define the full
finite inventory. It generates leaf IDs itself using disjoint
unambiguous namespaces. It rejects missing, extra or duplicate
source IDs, asymmetric piece-owner tables and invalid credit owners.

For each source matrix entry, use its ordered pair of assigned parts
to accumulate its exact complex interval contribution
  conjugate(P_ai) M_ab P_bj
to the corresponding real leaf. This is a sparse contribution
algorithm, capped at 200,000 nonzero coefficient-pair terms, with
the same bounded dimensions/arithmetic as the reference verifier.
It does not require the individual ordered piece form to be
Hermitian. Indeed the off-diagonal pieces need not be symmetric.

For every real source form A, use sym(A)=(A+A^T)/2 as the normalized
quadratic-form enclosure. For real x, x^T A x=x^T sym(A) x, whether
or not A is symmetric. Apply this symmetrization to the real part
of each complex congruence, to the global form, and to null pairs.
Each null pair uses the same source form and its negative.
Every credit uses the specified rows of the already parsed cell
embedding, and precisely doubles the real congruence.

Thus, at actual correlated source values, the generated leaf sum
has quadratic form
  q_global(x) + sum_K Re((P_K x)^H M_K (P_K x))
      + 2 sum_j Re((P_credit,j x)^H M_credit,j (P_credit,j x)).
The null-pair sum cancels identically. Independent interval
enclosures can lose that cancellation numerically but remain sound.

The wrapper forbids arbitrary caller-supplied leaf arrays. It feeds
the derived forms and complete expected leaf ID inventory directly
to the hybrid tree verifier, which separately checks local enclosures,
pivot/slack, root PSD and literal count or stronger spectral margin.
The wrapper is still a normalized reference: authentic interval
provenance, actual finite-type enumeration, the mapping of source
creditOwner/creditCoord to the supplied cell-row indices, original
cellForm and embed values, and global column equality all remain
unverified. A spectral success outside the literal count still
requires a new formal bridge.

## Reproduction

  python3 -B research/test_b39_source_leaf_inventory.py

Seven focused tests include every ordered pair with an empty part,
nonsymmetric piece and global forms, signed null pairs and credit
factor, 49 exact total quadratic comparisons, 100 interval vertex
comparisons, an end-to-end mixed synthetic tree receipt, inventory
and owner failures, and bounded-work rejection. No authentic
certificate, Lean replay, native build, worker dispatch or policy
change.
