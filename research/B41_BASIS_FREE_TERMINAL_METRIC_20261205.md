# B.41 basis-free uniform state-terminal metric (2026-12-05)

Conditional mathematical bridge from PRs #547/#551 to the terminal
interface. Complements B41_QUANTITATIVE_STATE_TERMINAL_MARGIN_20261205.md
and B41_GAUGE_QUOTIENT_TERMINAL_MARGIN_20261205.md, whose quantitative
bounds use an explicitly supplied positive-subspace basis.

## Exact hypotheses and conclusion
At fork baseline e0013d3982d13eeea84acf703de8aa5717da91c3,
lean/Breakdown/CertCell/CertificateStatements.lean defines IsState as
z0(v0)=0 and q_H(z0(v)+Lu,u)<=Q(v) for all states v and free u.
StateTerminalTest additionally assumes Q(v0)<=0 and IsIndependentOf
H on a gauge set E of slaved coordinates, and a positive subspace
with dimension >= a-|E|. CertTerminalTest.lean proves the corresponding
nonnegativity theorem. No Lean build or new formal proof is claimed.

Let a,b be the slaved and free dimensions, and let H be the symmetric
form entering IsState. Assume H>=D-YY^T with D positive diagonal
(e.g. after independently proving local tree bounds and transferring
SignedTree.rootForm's lower form to H). Gauge independence must hold
for H, not merely its midpoint or a different form.

Let R retain all free coordinates and the slaved coordinates A'=A\E.
Independence factors the quadratic form through R. Its principal
submatrix H_R obeys H_R>=D_R-Y_R Y_R^T. Write a'=|A'| and
J=[I,-L_A'], G=J D_R^(-1) J^T, M=G^(-1). G is SPD when a'>0.

Suppose the sign-count or Schur-inertia bound applied to the reduced
matrix Y_R certifies at most b eigenvalues >=tau in its normalized
Gram matrix, for 0<tau<=1. Then with delta=1-tau,

    Q(v) >= delta z0_A'(v)^T M z0_A'(v),

strictly if z0_A'(v) is nonzero. This includes strict Q(v)>0 for
nonzero retained state when tau=1. In particular Q(v)>=0 always.
If a'=0, gauge independence and the state inequality at u=0 give
Q(v)>=q_H(0)=0 without a positivity check. Q(v0)=0 in all cases.

## Proof
The certified index gives a subspace S in the reduced (a'+b)-space
of dimension a' with q_HR(x)>delta x^T D_R x for x in S nonzero.
The state inequality at v0 and Q(v0)<=0 give q_HR<=0 on ker J.
Thus S intersects ker J trivially; J|S is an isomorphism onto R^a'.
For each z=z0_A'(v), choose its unique preimage x in S. Lift the free
coordinates x_B and use gauge independence: q_HR(x)<=Q(v).

For ANY x with Jx=z, define x*=D_R^(-1) J^T M z. Then Jx*=z,
x* is D_R-orthogonal to ker J, and

    x^T D_R x = z^T M z + (x-x*)^T D_R (x-x*) >= z^T M z.

Consequently the asserted bound is uniform over all interval
realizations, even if S depends on the realization. The weighted
quotient metric M is the exact minimum over all preimages, not a
heuristic norm estimate. If z=0 choose x=0. No common trial basis,
eigenvector enclosure, or basis inverse is needed.

This proves the conditional hypothesis needed for the existing
StateTerminalTest as well as a quantitative slaved-state bound.
It does not supply the actual normalization, gauge independence,
IsState, B.39/B.40 enclosures, or any PDE regularity claim.

## Example
D=diag(2,3), a=b=1, L=1/2, Y=(0,3)^T, tau=1/2.
The Gram bad-index bound is 1 and
G=1/2+(1/2)^2/3=7/12, M=12/7. Thus Q(v)> (6/7)z0(v)^2
for nonzero z0(v), under all the stated hypotheses.
For an independent gauge coordinate, deleting its row and column
recovers the same result irrespective of its entry in L.

## Validation
Run python3 -B research/test_b41_basis_free_terminal_metric.py.
The checker computes the rational metric and certificate bound; it
does not accept unverified gauge independence or state hypotheses as
proof of a concrete upstream receipt. Matrix and input budgets inherit
the existing reference limits. Failure is inconclusive. No worker
dispatch, native build or Lean replay is involved.
