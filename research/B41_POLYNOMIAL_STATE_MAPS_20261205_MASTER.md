# Correlated polynomial maps in the state-transport chain

The pointwise graph proof of B41_PARAMETRIC_STATE_CHAIN remains
valid when L, A, B and C depend polynomially on the same parameter
s as the state forms. In particular, for Z_next=A(s)Z(s), use
u_old=B(s)xi+C(s)u_new. The exact matrix difference of the old and
new graph pullbacks is a symmetric polynomial matrix. A certified
nonnegative difference for all s in the unit square transports
the initial inequality pointwise. Composition tracks Z exactly;
correlations cancel before any Bernstein enclosure. The original
signed-tree total is reconstructed from its root and residuals
and independently compared with the final state form as before.

## Explicit polynomial lower metric

After removing certified gauge coordinates, let Z_R(s), L_R(s)
be the retained rows. For a certified root threshold tau>=0,
the exact pointwise quotient estimate is

    Q_s(v) >= tau xi^T Z_R^T (I+L_R L_R^T)^(-1) Z_R xi,

strict for nonzero retained slaved state, as in the constant-map
proof. To avoid a rational-function matrix inversion, compute

    U = sum_(i,j) (max absolute Bernstein coefficient of L_R,ij)^2.

The Bernstein convex hull property proves ||L_R||_2^2 <=
||L_R||_F^2 <= U uniformly on the square. Consequently

    (I+L_R L_R^T)^(-1) >= I/(1+U),

by spectral inversion of the positive definite matrix, and

    Q_s(v) >= xi^T [tau/(1+U) Z_R(s)^T Z_R(s)] xi.

The bracket is a symmetric polynomial lower metric. It is zero
when all slaved coordinates are gauge; strictness otherwise is
conditional on a nonzero retained state. This may weaken the
pointwise inverse metric, but requires only exact polynomials.

## Strict examples

For q_old=xi^2+2x xi u-u^2, the polynomial lift u_old=x xi+u_new
gives q_new=(1+x^2)xi^2-u_new^2 identically. The old and new forms
have distinct cross terms, and no parameter-independent scalar B
can realize this equality for all x. The checker verifies the
entire synthetic quadratic model with Q=(1+x^2)xi^2. Another example
with L=x and M=diag(1,-2) gives U=1 and, at tau=1/2, the certified
polynomial lower metric 1/4 for Q=2 xi^2.

## Interface

Schema navier_stokes.polynomial_state_maps.v1. Same top-level fields
as the constant-map state chain. State uses L_terms instead of L;
steps use state_map_terms, free_from_initial_terms, free_from_new_terms
instead of point matrices. Sparse rectangular map terms are
[row,column,x_degree,y_degree,canonical rational]. Both directions
of an off-diagonal map entry are independent; the state-form
matrix still uses upper-triangle terms. Output metric terms contain
both triangles. At most eight steps, dimension <=4, input map
bidegree<=2, accumulated map bidegree<=6, arithmetic bidegree<=14,
2048-bit coefficient cap, inherited strict comparison degree/size
limits and one <=256-cell global search budget. Oversized
comparisons yield INCONCLUSIVE; arithmetic-cap violations reject.
Exact root replay remains separate. The input cap and canonical
rational boundary are unchanged.

Run:
    python3 -B -m unittest discover -s research -p 'test_b41_polynomial_state_maps.py' -v

Seven focused tests passed: free-lift cancellation, varying and
composed state maps, variable free metric, degree cap and malformed
maps, gauge and binding, exact polynomial cross terms.

Initial actual PDE IsState, base-state hypothesis, authentic leaf
mapping and actual upstream certificate remain unverified.
Synthetic quadratic model receipts do not establish those claims.
No Lean build, worker launch, dispatch or native backend.
