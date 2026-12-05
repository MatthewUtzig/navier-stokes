# Polynomial free-copy witness and pointwise inertia lift

The free-copy polarization and hyperbolic congruence theorem in
B41_FREE_COPY_HYPERBOLIC_CONGRUENCE_20261205_MASTER applies
pointwise to a symmetric polynomial form M_t(s). Its witness

    chi_*(s,p)=E^T M_t(s)(p+E(f-f')/2)

is now polynomial in the parameter with linear dependence on
the state and free coordinates. With polynomial old L(s),
substitution of the old graph gives polynomial state maps A(s)
and L_new(s). The old free restriction C remains constant.
The new slaved map vanishes at the base state. The pointwise
coordinate change is invertible without any determinant lower
bound: recover d=f-f', then h=chi-chi_*(s,p). Thus the inertia
increment (+c,+c,0) holds uniformly even if copy rows vary.

The implementation constructs the augmented form, verifies
the diagonal restriction, recomputes the entire polynomial
hyperbolic congruence, and checks the equality of old and new
graph pullbacks. It exports a step to the polynomial-map state
chain; the step is rejected if its derived map terms exceed
that chain's input degree or rational-string limits.

Schema navier_stokes.polynomial_free_copy.v1 uses fields
schema, old, copied, initial_slaved, duplicate_form_terms.
The old state uses polynomial L_terms. The four-dimensional
augmented cap is inherited, but the theorem is independent of
dimension. No sampled equality or numerical eigenvalue claim.

Example: use the earlier duplicated matrix with off-diagonal
entries M_t[0,1]=1-y and M_t[0,2]=2+y. On the duplicated
diagonal these cancel to 3, preserving the old form exactly.
The constructed new slaved state is (z0,(2+y)z0), previously
rejected by the constant-copy-row constructor. The full
polynomial state chain and signed tree certify the declared
synthetic quadratic model Q=(5+x)z0^2. This is not actual
PDE state or certificate provenance.

Run:
    python3 -B -m unittest discover -s research -p 'test_b41_polynomial*.py' -v

Thirteen tests passed (six new): varying copy row, end-to-end
polynomial chain, correlated nonzero old map, output cap,
diagonal mismatch, schema/dimension limits.

No upstream certificate mapping, actual PDE IsState,
Lean build, worker dispatch or blow-up theorem is established.
