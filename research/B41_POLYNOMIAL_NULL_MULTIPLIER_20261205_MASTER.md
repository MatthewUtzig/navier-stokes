# Polynomial null-form multipliers and exact saddle inertia

Source interface: StateNullFormStep in
lean/Breakdown/CertCell/CertificateStatements.lean.
The constructor establishes algebraic identities and exports a
candidate transport step. It does not assume the reachable-state
relations merely because the multipliers have a full-rank form.

Let the old slaved/free form be M, with z=z0+L u. Introduce a
slaved negative-form candidate N and a constraint C z=0, with C
having r rows. Let H=M+diag(N,0). The augmented form is

    q_new(z,u,lambda)=q_H(z,u)+2 lambda^T C z.

On the actual reachable graph, the separate hypotheses
z^T N z <=0 and C z=0 imply the old state bound transfers to
the new one, with the same slaved state and extra free multiplier
coordinates. These conditions are independently checked by the
polynomial state chain on its composed reachable map; construction
alone does not certify them.

## Exact constrained inertia identity

Supply K,J,W such that

    C K=0, C J=I, W K=I, W J=0, K W+J C=I.

Thus z=K y+J t is an invertible parametrization, with y=Wz and
t=Cz. This holds pointwise for polynomial matrices; it does not
depend on an approximate singular-value bound. In coordinates
(y,u,t), the form H has block matrix B with retained coordinates
eta=(y,u). The augmented quadratic is

    eta^T B_etaeta eta + 2 t^T B_teta eta
    + t^T B_tt t + 2 lambda^T t.

Set h=lambda+B_teta eta+B_tt t/2. The invertible multiplier
shift removes both coupling and t-square terms, proving congruence
to diag(B_etaeta, [[0,I],[I,0]]). Hence its positive and negative
indices each exceed those of the restriction of H to C z=0
by exactly r, with unchanged nullity. This does NOT assert an
increment relative to the unrestricted original M.

## Reference example

Take z=(z1,z2), M=diag(0,1), C=(1,-x), J=(1,0)^T,
K=(x,1)^T and W=(0,1). A preceding transport from xi to
(x xi,xi) proves the reachable constraint. The restriction
has form [1], so the saddle has inertia (2,1,0) at every x.
The polynomial state chain certifies the resulting declared
quadratic model Q=xi^2. Changing the preceding state map to
(0,xi) breaks the relation and rejects at the multiplier step.
Adding positive N on the reachable graph also rejects despite
a successful algebraic construction.

Schema navier_stokes.polynomial_null_multiplier.v1. Fields:
schema, old, initial_slaved, constraint_count,
negative_form_terms (slaved symmetric form), constraint_terms,
right_inverse_terms, kernel_terms, kernel_left_terms.
Map terms use the polynomial-chain sparse rectangular format.
Ambient augmented dimension<=4, including multiplier variables.
The checker reconstructs H and the saddle, verifies the full
polynomial congruence and exports a bounded candidate step.
It explicitly reports reachable_constraint_verified=false and
reachable_negative_form_verified=false. They are not certified
until the independent state-chain comparison passes.

Run:
    python3 -B -m unittest discover -s research -p 'test_b41_polynomial*.py' -v

Thirteen focused tests passed in the isolated checkout, six new.
No authentic PDE initial state, upstream mapping, Lean build,
worker execution or blow-up theorem is established.
