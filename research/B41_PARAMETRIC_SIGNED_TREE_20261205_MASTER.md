# Correlated polynomial signed-tree and terminal receipt

Conditional source-aligned reference checker. Base
65024d8ef3401118161537873150c36873145dd5. Follows PRs #603/#609.
No authentic upstream cell data, actual state correspondence, Lean
rebuild, or PDE blow-up verified.

## Source interface

In lean/Breakdown/CertCell/StatementDefs.lean, SignedTree.nodeInput
is the sum of leaf forms assigned to a node and its child fronts.
In CertificateStatements.lean, IsSignedTree requires root/parent
conditions and the local quadratic comparison, and SignedTree.rootForm
is the root front plus pivot gains minus all global outer products.
CertTreeLowerBound.lean proves the corresponding telescoping bound.
The StateTerminalTest theorem accepts a positive subspace and gauge
independence; it does not require the raw negative-column count.

## Correlated polynomial assembly

Take one shared parameter s in [0,1]^2. For each node v supply a
polynomial front F_v, aggregate leaf form L_v, diagonal slack S_v
(supported on the declared pivot coordinates, or choose all coordinates
with zero slack allowed), and polynomial negative columns c_vk.
Define G_v=S_v-sum_k c_vk c_vk^T and construct, not trust,

    N_v=L_v+sum_(child u of v) F_u,
    R_v=N_v-F_v-G_v,
    H=F_root+sum_v G_v,
    T=sum_v L_v.

Check a finite rooted ownership tree and exact polynomial PSD of every
R_v by the existing characteristic Bernstein verifier. Every passed
local condition is exactly a sufficient condition for IsSignedTree at
each parameter point. Coefficientwise telescope:

    T-H = sum_v R_v >= 0.

The code also checks this polynomial identity. Leaf aggregation does
not establish the mapping from actual cell/physical leaf fields;
that is external. This direct route does not assert PassesPivotCount,
the B.39/B.40 enclosure-field predicates, or IsTreeCertificate.
It instead checks the local quadratic inequalities those data must imply.

## Terminal implication with varying positive subspaces

Let n=a+b with a slaved, b free coordinates and E a subset of slaved
gauge indices. Check that all rows and columns of H indexed by E
vanish identically as polynomials. The principal restriction H_R
then represents H on the retained coordinates. If a'=a-|E|>0,
apply PR #603 with threshold lambda>=0 to H_R and bad-index budget b.
Use PR #609 to replay the complete certified root cover.

For each s, H has a positive subspace of dimension at least a'
obtained by embedding the retained positive subspace. On it,
q_H(x)>lambda||x||^2 for nonzero x. By T>=H, the independently
established IsState Q v0 z0 L T transfers to H. Gauge independence
holds for H, not necessarily T. Under Q(v0)<=0, the Lean
StateTerminalTest hypotheses are now satisfied at the level of
the declared finite-dimensional model. This is a mathematical
implication, not a new checked Lean theorem.

In fact, on retained coordinates write J=[I,-L_R]. The state
inequality at v0 gives q_H<=0 on ker J. Thus J is injective on the
a'-dimensional positive subspace, and hence an isomorphism onto the
retained slaved space. For retained z=z0_R(v), choose its preimage x
in that subspace. Then Q(v)>=q_H(x)>lambda||x||^2 for nonzero z,
and the minimum squared Euclidean norm among Jx=z is
z^T(JJ^T)^(-1)z. This gives the strict quantitative bound for nonzero z
and nonnegativity for z=0. The matrix L need not be supplied to prove
this conditional implication. If all slaved coordinates are gauge,
take u=0 directly in the state inequality for H, obtaining Q(v)>=0.

The checker can therefore allow indefinite root fronts, negative or
zero pivot slacks and arbitrary column count within its resource cap:
it tests the actual root positive index, not the sufficient pivot-count
criterion. It does not infer IsState, Q(v0)<=0 or a PDE trajectory.

## Exact examples

A two-node tree with root loss (0,2)(0,2)^T, root free slack 2,
child front diag(0,-2), child slack (1,1), and one child leaf
diag(1,-1) has both local residuals identically zero and root form
diag(1,-1). A root margin lambda=1/2 passes. Changing the leaf's
first diagonal from 1 to 0 fails the local comparison even though
the root index would still pass.

The rotating indefinite matrix from PR #603 also passes a one-node
tree when its leaf equals its front. No common positive line exists.
A three-coordinate example cancels a parameter-dependent gauge row
exactly between the front and a negative outer product; changing that
front coefficient leaves a PSD local residual but fails gauge
independence, as required.

## Reproduction and bounds

    python3 -B research/test_b41_parametric_signed_tree.py
    python3 -B research/b41_parametric_signed_tree.py INPUT.json

Input schema navier_stokes.parametric_signed_tree.v1, implicit integer
node indices, <=8 nodes, ambient dimension <=4, <=16 negative columns
and <=4 per node. Front/leaf/slack tensor degree <=2 in each parameter;
negative columns degree <=1 in each, hence outer products degree <=2.
Canonical rational strings, inherited characteristic degree/bit-size
restrictions, depth <=6. One search-cell budget <=256 is shared by all
local PSD and root-index searches; root replay is separately bounded
by the remaining root search cap. Generated coefficient strings must
also pass the parent parser. A failed or exhausted test is inconclusive.
Local PSD subdivision is sufficient, not generally complete for
semidefinite polynomials with zeros. No worker dispatch or native build.
