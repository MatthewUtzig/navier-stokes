# Exact weighted-square extension of the parametric signed-tree checker

## Conditional lemma

For every node v, let R_v be the residual polynomial matrix reconstructed
from the original signed-tree front, child fronts, leaf and gain terms.
Suppose that, for all parameters in the square,

    R_v = E_v + sum_j alpha_vj w_vj w_vj^T,

where alpha_vj > 0 are rational constants and E_v is positive semidefinite.
Then every original R_v is positive semidefinite. This is immediate by
evaluating the quadratic form on an arbitrary real vector. The exact
telescoping identity for the ORIGINAL residuals therefore proves the
same root lower bound as in the preceding signed-tree verifier.
Gauge independence, strict positive index, and all external state
hypotheses are unchanged. No pivot-count assumption is added.

The implementation computes E_v by exact rational polynomial subtraction,
not by trusting a claimed decomposition. It checks E_v by the existing
characteristic-coefficient Bernstein certificate, then independently
replays the root index cover. A failed E_v certificate does not disprove
R_v >= 0; an excessively large witness may have caused the failure.

## Strict improvement

Use a one-node tree with front diag(1,-1) and leaf
diag(1+(x-1/3)^2,-1), and no gain. Its residual is
diag((x-1/3)^2,0). The nonzero characteristic coefficient has a zero
at an interior point of the dyadic interval containing 1/3, at every
finite subdivision depth. If all of its Bernstein coefficients there
were nonnegative, positivity of every Bernstein basis function in the
interior would force every coefficient to vanish, a contradiction.
Thus the previous method cannot certify this residual at any finite
dyadic depth. The weighted-square witness w=(x-1/3,0), alpha=1,
leaves E_v=0 and certifies it exactly. The root has one strictly
positive direction, so the conditional terminal conclusion follows
for a=1,b=1 and no gauge. This does not establish the actual PDE
state hypotheses.

## Interface and verification

Schema: navier_stokes.parametric_signed_tree_sos.v1, with exactly
schema, tree, local_squares. The tree uses the original strict schema.
local_squares is a list in original node order, containing lists
of records with exactly weight and vector_terms. Vector monomials
use the existing [coordinate,x_degree,y_degree,rational] convention.
Each variable degree is at most one, so products remain within the
tree's bidegree-two cap. At most four factors per node and sixteen total.
Weights must be strictly positive. The original global cell budget and
all original input caps remain. The original public verifier behavior
is unchanged; the internal prepared checker is not an input boundary.

Run from the repository root:
    python3 -B -m unittest discover -s research -p 'test_b41_parametric*.py' -v

Six new test methods plus the six preceding tree tests passed.
They cover the interior zero, excessive subtraction, signed
off-diagonal products, no-witness equivalence, unchanged root-index
gate, and malformed witnesses.

Status: conditional exact reference checker only. No actual upstream
certificate, PDE field mapping, full Lean build, or blow-up proved.
No worker dispatch, network transfer between workers, or native build.
