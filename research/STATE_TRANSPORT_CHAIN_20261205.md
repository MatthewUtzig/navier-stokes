# Exact rational state transport and terminal-tree binding

This is a normalized sufficient reference for the state-transformation
part of the Appendix B argument. It uses the algebra of IsState in
lean/Breakdown/CertCell/CertificateStatements.lean, not the actual
unpublished state data.

## State transport proposition

Suppose the initial state satisfies z_0(v_0)=0 and

    Q(v) >= [z_0(v)+L_0 u; u]^T Psi_0 [z_0(v)+L_0 u; u]

for every state v and every free vector u. Write xi=z_0(v).
At step j the current slaved map is Z_j xi. A proposed next map
is Z_(j+1)=A_j Z_j, with next free matrix L_(j+1). To compare old
and new states, choose a linear witness for the old free vector

    u_old = B_j xi + C_j u_new.

The two state graph pullbacks from (xi,u_new) are

    P_old = [[Z_j + L_j B_j, L_j C_j], [B_j,C_j]],
    P_new = [[A_j Z_j, L_(j+1)], [0,I]].

If P_old^T Psi_j P_old - P_new^T Psi_(j+1) P_new is PSD, the old
state inequality implies the new one for every v,u_new. Also the
new slaved map vanishes at v_0. Induct over the steps.

This permits exact lower-form, free-variable restriction, coordinate
change, duplication, elimination and other linear transports whenever
a witness of the displayed form exists. It does not claim to encode
every Lean state operation: in particular any newly introduced state
component not linear in the initial xi needs an enlarged initial
state or separate proof. Tracking Z_j allows relations between copied
coordinates to be used without falsely assuming they hold on all
independent vectors. The comparison may be strictly easier than
testing each transformation on an unconstrained current slaved space.

The implementation encloses the pullbacks for symmetric rational
interval Psi_j and uses the robust PSD lower test. Matrix maps and
free lifts are exact rational witnesses. It does not infer equality
of independent interval realizations.

## Binding to the mixed tree

At the final step require matching slaved/free dimensions, and verify
Psi_final >= T, where T is the actual assembled mixed-tree leaf form.
The checked local tree and terminal inertia conditions then apply
with the transported L. If M is the retained terminal lower metric
and Z_R the corresponding rows of the accumulated Z, then

    Q(v) >= xi^T Z_R^T M Z_R xi,

strictly if Z_R xi is nonzero, conditional on the initial IsState
and the base-state inequality Q(v_0)<=0.

For an explicit finite-dimensional model only, Q(xi)=xi^T Q0 xi,
the initial inequality is also checkable as

    diag(Q0,0) - [[I,L],[0,I]]^T Psi_0 [[I,L],[0,I]] >= 0.

The base state is xi=0. A checked finite-dimensional model is not
a proof that the actual infinite-dimensional PDE state has this form.

## Schema and tests

initial: slaved, free, form (symmetric interval box), L (point matrix).
Each step adds state_map, free_from_initial, free_from_new. Empty
free dimensions use explicitly empty rows/matrices. Intermediate
state size and transport parameter size <=16, at most 32 steps,
bounded rational syntax and intermediate arithmetic. The mixed-tree
limits still apply. The checker fails closed on unverified comparison
or shape. Actual initial IsState/PDE and upstream mapping flags
remain false, including for synthetic finite-dimensional models.

Run: python3 -B research/test_state_transport_chain.py

Seven tests cover lower/restrict/change, initial-dependent free lift,
reachable copied-coordinate relations, nonpoint intervals, a full
synthetic terminal binding, 64 independent point pullback identities,
and rejected witnesses. No Lean build, native build or fleet dispatch.
