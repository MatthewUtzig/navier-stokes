# B.41 exact sign-product corner compression (2026-12-05)

Conditional finite-dimensional result. Companion to
[B41_BOX_VERTEX_POSITIVITY_20261205.md](B41_BOX_VERTEX_POSITIVITY_20261205.md).
No upstream certificate or unforced PDE existence theorem is verified.

## Lemma

Assume q(x) >= x^T D x - ||Y^T x||^2, D positive diagonal, and
Y=C+Delta with independent entry intervals |Delta_ij|<=R_ij, R>=0.
Fix an n-by-k rational basis K and eta>=0. Let G=K^T D K.
Then G-K^T Y Y^T K-eta I is SPD for every Y in the box iff it is
SPD for every sign-product corner Y=C+diag(s) R diag(t),
s in {-1,1}^n, t in {-1,1}^m.

Proof: fix nonzero z, x=Kz. For column j the maximum over its
entry intervals of |Y_j^T x| is |C_j^T x|+sum_i R_ij |x_i|.
Take s_i=sign(x_i) and t_j=sign(C_j^T x), with sign(0)=1.
This corner attains those maxima simultaneously, including when
x_i or C_j^T x vanishes. Thus it maximizes ||Y^T x||^2 for
this fixed x. Strict positivity at all sign-product corners yields
strict positivity at every Y for every nonzero z. Conversely these
corners are in the box. SPD also forces K injective. Consequently
q(Kz)>eta||z||^2, and the normalized B.41 lower bound gives a
positive-index lower bound k when all its other hypotheses hold.
The same box test is sufficient, not necessary, for a correlated
subset of the box or for an actual q only bounded below by this form.

## Counting distinct corners

Take the bipartite graph with edge (i,j) iff R_ij>0. Discard
isolated vertices; write v for the number left and c for the number
of components. Two sign assignments have identical corner matrices
iff their pointwise sign ratios agree at the ends of every edge,
i.e. the ratio is constant on each component. Fixing one sign per
component enumerates exactly 2^(v-c) distinct corners. There are
2^e full vertices, where e is the number of edges; v-c<=e.
For a forest, no reduction occurs. For a dense n-by-m box with
n,m>0, the count falls from 2^(nm) to 2^(n+m-1).

For 4-by-4 D=K=I with all centers zero and radii 1/10,
the full-box oracle exceeds its 4096 vertex cap. The new oracle
checks 128 corners with eta=3/4. Independently,
||Y||_2^2<=||Y||_F^2<=16/100<1/4, so this margin is rigorous.
The new oracle also permits the asymmetric nonzero-center boxes
used by the original vertex checker.

## Reproducibility and limits

    python3 -B research/test_b41_sign_product_vertices.py
    python3 -B research/test_b41_box_vertex_positivity.py

Uses exact rational arithmetic and the existing strict Schur pivot
routine. The bounded enumeration is still exponential; budget
failure is inconclusive. The smallest pivot is only a diagnostic,
not a spectral lower bound. The work cap is an operation-count
estimate, not a bit-complexity or wall-time guarantee.
Differential tests compare pass/fail against the complete vertex
oracle on 64 deterministic small rational instances, with both
positive and negative cases. The original oracle is unmodified.

Actual B.39/B.40 interval enclosures, normalization, and the
local-to-global B.41 implication remain proof obligations.
