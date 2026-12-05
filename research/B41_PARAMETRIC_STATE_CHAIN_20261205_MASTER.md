# Correlated parametric state transport to the signed-tree terminal bound

## Pointwise conditional theorem

Fix s=(x,y) in the normalized unit square. Let M_j(s) be the
symmetric polynomial state form, and let L_j be a constant exact
rational free-variable matrix. Assume the initial state inequality

    Q_s(v) >= (xi(v)+L_0 u,u)^T M_0(s) (xi(v)+L_0 u,u)

for every v,u, with xi(v0)=0 and Q_s(v0)<=0. Neither of these PDE
hypotheses is supplied by the checker. At step j the slaved state is
Z_j xi, with Z_0=I. Let A,B,C be constant rational witnesses and set
Z_next=A Z_j, u_old=B xi+C u_new. Compute

    P_old = [[Z_j+L_j B, L_j C], [B,C]],
    P_new = [[Z_next,L_next], [0,I]].

A certificate of P_old^T M_j(s) P_old -
P_new^T M_next(s) P_new >= 0 on the square transports the state
inequality and preserves vanishing at v0. This is the same
pointwise graph argument as the interval STATE_TRANSPORT_CHAIN
lemma, but all correlated parameters cancel in exact polynomial
arithmetic before any Bernstein enclosure. It never assumes
independence of coordinates duplicated from xi.

For the final state form M and signed tree, reconstruct the actual
tree total T as H+sum_v R_v using the exact telescoping identity
already checked by prepare. Independently verify M-T >= 0 over
the square. Certify the tree's local residuals, root gauge
independence and strict positive index with the existing checker
and exact cover replay. Consequently Q_s(v)>=0 for every v,s.

## Quantitative quotient receipt

Let R denote retained slaved coordinates, Z_R and L_R their rows,
and let tau>=0 be the tree's certified strict spectral threshold.
With a nonzero retained state z=Z_R xi, the positive subspace
projects bijectively onto the retained slaved quotient: its
kernel would lie in the free graph, where the base-state inequality
requires nonpositivity. The least Euclidean norm of a vector
(p,u) satisfying p-L_R u=z has square

    z^T (I+L_R L_R^T)^(-1) z.

Indeed the minimum-norm solution is W^T(WW^T)^(-1)z for
W=[I,-L_R]. Therefore the certified positive subspace gives

    Q_s(v) >= xi^T K xi,
    K=tau Z_R^T (I+L_R L_R^T)^(-1) Z_R,

strictly when Z_R xi is nonzero (including tau=0), with K=0
when all slaved coordinates are gauge. The reference checker
computes the exact rational metric; it makes no claim that the
actual PDE state has the declared maps.

For a declared finite-dimensional model Q_s(xi)=xi^T Q(s)xi,
the initial state inequality can itself be checked via

    diag(Q(s),0) - [[I,L_0],[0,I]]^T M_0(s) [[I,L_0],[0,I]] >= 0.

The base state is xi=0. A passing model receipt does not verify
the actual PDE IsState. If model_q_terms is null, both initial
state hypotheses remain external assumptions.

## Interface and regression

Schema navier_stokes.parametric_state_chain.v1. Exact fields:
schema, initial, steps, model_q_terms, tree, max_depth, max_cells.
State fields: a,b,form_terms,L. Step fields additionally:
state_map,free_from_initial,free_from_new. Polynomial matrix terms
use the existing upper-triangle sparse format and bidegree-two
cap. Maps are rectangular constant rational string matrices.
The final tree uses the original strict parametric signed-tree
schema. All ambient and comparison dimensions <=4, at most
eight transports, one global search budget <=256 cells, depth<=6,
bounded point arithmetic, and independent root replay as before.
The output metric is an exact rational string matrix. Failure
of any comparison, or an exhausted search, is not certification.

Strict improvement over independent interval subtraction:
M_old=M_new=diag(1+x,-1) and identity transport have comparison
zero identically. Separately enclosing the two copies of 1+x
would leave the diagonal interval [-1,1], which cannot verify
the cancellation. The correlated reference verifies it directly.

Run from repository root:
    python3 -B -m unittest discover -s research -p 'test_b41_parametric*.py' -v

Nineteen focused methods passed, seven new: correlated equality,
external assumptions and terminal binding, reachable duplicated
coordinates, free quotient metric, nontrivial free lift,
gauge and budget/shape rejection, and exact signed cross terms.

No upstream certificate mapping, actual PDE initial state,
full Lean build, blow-up theorem, or fleet execution authorized.
