# Exact free-copy state witness and hyperbolic inertia lift

Source: lean/Breakdown/CertCell/CertificateStatements.lean,
StateFreeCopyStep. This is an algebraic reference theorem and
constructor, not a Lean proof or an instantiation of its PDE state.

## General identity

Let q(z,f,u) be a real quadratic form and q_t(z,f,f',u) a
symmetric quadratic form with matrix M_t, satisfying

    q_t(z,f,f,u) = q(z,f,u)

identically. Write p=(z,f,f',u), d=f-f', and E for the injection
of the second copy block. Let c=dim(f). Introduce chi in R^c
and define

    q_new(z,chi,f,f',u)=q_t(p)+2 chi^T d.
    chi_*(p)=E^T M_t (p+E d/2).

Exact polarization gives q_t(p+E d)-q_t(p)=2 chi_*(p)^T d.
Consequently

    q_new=q(z,f,u)+2 (chi-chi_*(p))^T d.

The coordinate transformation from (z,f,u,h,d) to
(z,chi,f,f',u), where f'=f-d and chi=h+chi_*(p),
is linear and invertible, with inverse d=f-f' and
h=chi-chi_*(p). Therefore the augmented form is congruent
to the old form plus c hyperbolic planes. By Sylvester's
law, its positive and negative inertia each increase by c
and its nullity is unchanged. This assertion holds for each
fixed parameter even if the entries vary, without definiteness
or invertibility assumptions on the old form.

For a state with slaved coordinate z=z0+L(f,u), choose the
old free variables (f,u) from the new free triple (f,f',u)
and set chi=chi_*(p). Since this is linear in z0 and the new
free variables, it defines the new slaved map and free matrix;
the new slaved map vanishes at the base point if z0 does.
The old IsState inequality implies the new one, by equality
of the pulled-back forms. This constructs the witness in the
source's existential conclusion for the supplied diagonal
and augmented-form identities. Actual initial state and PDE
leaf correspondence remain external.

## Exact reference

Schema navier_stokes.free_copy_constructor.v1. Fields:
schema, old (a,b,form_terms,L), copied, initial_slaved,
duplicate_form_terms. The copied coordinates are the first
copied free coordinates, and the duplicated form orders
(z,f,f',u). The constructor checks the diagonal restriction
exactly, constructs the augmented matrix, checks the full
congruence identity, and independently checks equality of
the two state graph pullbacks. It exports a step compatible
with the correlated parametric state-chain schema. The
initial_slaved field sizes the zero free lift in that chain.
The reference requires the second-copy rows of M_t to be
constant (other entries can remain correlated polynomials),
so the returned witnesses are constant rational maps.
The existing four-dimensional augmented cap means the
current executable covers the minimal nontrivial copy;
the algebraic identity above is dimension independent.

For a synthetic example use q_t with matrix
[[2+x,1,2],[1,-4,3],[2,3,-5]]. Its restriction has matrix
[[2+x,3],[3,-3]]. With L=0 the constructor produces
new state (z0,2 z0) and chi free map (1/2,-5/2).
The earlier state-chain checker verifies the entire declared
finite model with Q=(5+x)z0^2 and a two-positive-direction
terminal root. A false diagonal identity, nonconstant
copy row, invalid shape, or excessive dimensions reject.

Run:
    python3 -B -m unittest discover -s research -p 'test_b41_free_copy_constructor.py' -v

Six focused methods passed, including the end-to-end finite
model and a nonzero old L. No actual upstream numerical
certificate, PDE initial state, Lean rebuild, or dispatch.
