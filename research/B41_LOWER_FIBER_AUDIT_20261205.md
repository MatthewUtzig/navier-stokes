# B.41 pointwise lower-form state-fiber consistency audit

Date: 2026-12-05. Conditional exact finite-dimensional obstruction
and lower metric. No authentic Appendix B data or actual PDE proof.

## Necessary consistency conditions

Suppose H >= H0 = D-YY^T, D positive diagonal, and state testing
has the form x=(z+Lu,u), where z is an attainable slaved state
and u ranges over all free coordinates. Assume Q(z) is finite and
Q(z)>=x^T H x for every u. The actual state map may have a
restricted image; we do not assume every z is attainable.

Use the lift R=[I;0], free graph K=[L;I], and the rational blocks

    A=R^T H0 R, B=R^T H0 K, C=K^T H0 K.
    x^T H0 x = z^T A z + 2 z^T B u + u^T C u.

If C has a strictly positive direction, the base state z=0
has an infinite lower-form supremum. Thus the normalized lower
form and the finite base-state hypothesis are incompatible.

If C is nonpositive, for any v in ker C the free shift u+t v
gives a linear term 2t z^T B v. A finite Q(z) therefore requires

    z^T B v = 0 for all v in ker C.

This is a necessary linear restriction on every *attainable*
state, not an assertion of inconsistency when the actual state
image is contained in this kernel. It is additional to the
base-state sign. A valid positive-index certificate alone does
not check this restriction.

## Exact negative-pivot elimination

For a strictly negative diagonal pivot p of C, maximize over
its free coordinate while holding z and the others fixed.
Writing c=C_pp<0 and J for the remaining free indices gives
the exact reduced blocks

    A' = A-B_p B_p^T/c,
    B' = B_J-B_p C_pJ/c,
    C' = C_JJ-C_Jp C_pJ/c.

The supremum over that coordinate is attained. C' remains
nonpositive by congruence. If a nonpositive C has no strictly
negative diagonal, it is zero (apply nonpositivity to e_i+te_j).
Repeating until the free residual is zero yields an exact
metric A_final and residual coupling B_final. The lower-form
supremum is infinite unless B_final^T z=0; on that linear
subspace it is exactly z^T A_final z. Consequently Q(z) must
dominate this metric on attainable states satisfying the
necessary constraints. In the nonsingular negative case this
recovers the Schur complement A-B C^-1 B^T. The metric need not
be positive definite, and a finite lower-form supremum is NOT
proof that the actual H has a finite supremum.

This is a pointwise audit. For an interval box a witness can
be used only at a realization with independently established
provenance; a contradiction at a hypothetical box point
does not refute a distinct unknown actual realization. No
interval-wide conclusion is drawn by sampling.

## Separation examples

* D=I_2, Y=(1,-1)^T, L=0. H0=[[0,1],[1,0]] has one
  strictly positive eigenvalue and is zero on the base free
  graph. Nevertheless its state-fiber quadratic is 2zu,
  unbounded for every z!=0. Any actual state bound above this
  lower form must have attainable z=0.
* D=I_2, Y=(1,2)^T, L=0. The free pivot is -3, giving the
  exact lower terminal metric 4/3. The base state is compatible.
* D=I_3, Y with rows (0,1,0),(1,1,0),(1,0,1), L=0.
  The free block is [[-1,-1],[-1,-1]]. After one negative pivot,
  residual coupling forces z=0. Replacing the first row by
  (1,0,0) makes the coupling vanish and gives metric 1.

## Reproduction

    python3 -B research/test_b41_lower_fiber_audit.py

Seven exact focused tests cover the positive free obstruction,
null coupling before and after elimination, compatible singular
and negative free blocks, zero free dimension, malformed input,
and 100 independent rational stationary-point/maximality checks.
The implementation uses the existing bounded exact inertia and
rational dimension/bit caps; arithmetic failure is inconclusive.
Actual H0 normalization, the free graph and the attainable state
map, gauge reduction, IsState and the authentic numerical
certificate still require independent verification.
