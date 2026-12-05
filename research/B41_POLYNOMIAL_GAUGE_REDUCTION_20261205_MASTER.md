# Exact polynomial gauge reduction from normalized null vectors

Source interfaces: GaugeFromNullVectors and StateGaugeStep in
lean/Breakdown/CertCell/CertificateStatements.lean.

Let M(s) be a symmetric quadratic form on slaved/free coordinates
and let N(s) have columns supported on the slaved coordinates,
with M(s)[N(s);0]=0. For a set J of c gauge coordinates, suppose
a polynomial right inverse Ki(s) satisfies N_J(s) Ki(s)=I.
Define G=N Ki. Then G_J=I and M[G;0]=0, identically. These
conditions are verified as exact polynomial identities, not
sampled rank or numerical nullspace claims.

Let R be the retained slaved coordinates. For any (z,u), subtract
the null vector [G z_J;0]. This produces gauge coordinates zero,
retained coordinates z_R-G_R z_J and the original free coordinates.
The quadratic form is unchanged because the subtracted vector is
in the kernel of the symmetric form. Let M_red be the principal
restriction to retained and free coordinates. The pointwise
invertible change of coordinates

    z_R=z_red+G_R w, z_J=w, u=u

therefore gives M congruent to diag(M_red,0_c). Its positive and
negative inertia are unchanged by reduction and its nullity
decreases by exactly c. No spectral gap or determinant bound is
needed for this explicit triangular change of coordinates.

For z=z0+L u, define A z=z_R-G_R z_J. The new state is z0'=A z0
with L'=A L, using the same old free variables. Equality of the
forms gives the conditional StateGaugeStep implication, and the
new slaved map vanishes at the base state. The actual PDE IsState
hypothesis and original field-to-form mapping remain external.

## Example and executable contract

With M_slaved=[[1,-y],[-y,y^2]], free diagonal -1, and
N columns (y,1),(xy,x), take Ki=(1-x^2,x)^T. The exact identity
(1,x)Ki=1 gives normalized null vector (y,1), despite the
parameter-dependent supplied right inverse. Reduction produces
diag(1,-1) and the new state z0_1-y z0_2. The polynomial chain
verifies the declared synthetic quadratic model with Q equal
to the square of that new state and strict threshold 1/2.

Schema navier_stokes.polynomial_gauge.v1. Fields: schema, old,
initial_slaved, gauge (sorted nonempty proper subset of slaved
indices), null_vector_count, null_terms, right_inverse_terms.
The old state uses polynomial L_terms. Null and right-inverse
matrices use sparse rectangular map terms. All arithmetic is
exact and bounded by the polynomial state-map helper. The
constructor checks the original and normalized null identities,
right-inverse identity, full congruence and graph equality,
then exports a compatible step. Derived maps beyond the chain
input cap reject. All-slaved-gauge terminal cases remain handled
by the separate tree terminal logic.

Run:
    python3 -B -m unittest discover -s research -p 'test_b41_polynomial*.py' -v

Thirteen tests ran in this isolated checkout, six new: normalized
variable nulls, end-to-end metric, variable old L, null/inverse
mutations, gauge and degree caps, hidden free coupling rejection.

No actual PDE field correspondence, authentic certificate,
Lean build, worker dispatch or blow-up theorem is verified.
