# Exact phase-order corner reduction for Hermitian interval coercivity

Classification: exact finite-dimensional mathematical reference theorem.
No actual Appendix B interval provenance or source-field mapping asserted.

## Why this is needed

At upstream source revision ad53419de079eb8f95f60313473374624a348546,
lean/CellLayerChallenge.lean states complex matrix PosDef/PosSemidef
conditions in Assembly.EliminationConditions (row_weight_pos,
row_full_dominates) and Assembly.RowConditions (gram_pos,
weight_dominates). The real interval checker from PR #510 does not by
itself cover complex Hermitian boxes. This note covers a normalized
Hermitian interval matrix after its integrated entries and interval
provenance have been independently obtained.

## Theorem

Let H be Hermitian of dimension n. Each upper-triangle off-diagonal
entry is independently enclosed in [r-,r+] + i[m-,m+], each diagonal
in a real closed interval. The lower triangle is the conjugate of the
upper. Let lambda be real. To certify H >= lambda I for every matrix
in the box it suffices, and is necessary, to test at most

    4^(n-1) (n-1)!

specific endpoint matrices, independent of the widths. Duplicates may
be skipped. The naive off-diagonal endpoint enumeration (even after
selecting every diagonal lower endpoint) has 4^(n(n-1)/2) matrices.

Proof. For any z, write z_j = rho_j exp(i theta_j). A common phase
rotation leaves z* H z invariant; set theta_0=0 (if z_0=0 give it this
artificial phase). Decompose theta_j modulo 2pi as q_j pi/2 + phi_j,
q_j in {0,1,2,3}, 0<=phi_j<pi/2. Thus q_0=0, phi_0=0. Enumerate the
4^(n-1) possible quadrant labels and every strict order of phi_1,...,
phi_(n-1), with index 0 first. Ties may be broken arbitrarily while
keeping index 0 first.

For i<j, theta_j-theta_i lies in the quadrant
(q_j-q_i - 1_{phi_j<phi_i}) mod 4, up to its boundary. The coefficient
of Re H_ij in z*Hz is 2 rho_i rho_j cos(theta_j-theta_i); that of
Im H_ij is -2 rho_i rho_j sin(theta_j-theta_i). Hence take the real
lower endpoint for quadrants 0,3 and real upper otherwise. Take the
imaginary upper endpoint for quadrants 0,1 and imaginary lower otherwise.
At a boundary one trigonometric factor vanishes, so either adjacent
quadrant selection yields the same minimizing form. Zero rho causes
no difficulty. Always take the diagonal lower endpoint. The selected
endpoint matrix minimizes the quadratic form for z term by term.
Therefore positivity of all these endpoint matrices implies positivity
for all z and H. Conversely each selected matrix is an actual member
of the independent box, so robust positivity implies every check.

For n=2,3,4 the bounds are 4,32,384 rather than 4,64,4096.
No floating-point phase calculation is needed: integer quadrants and
permutations enumerate the sectors exactly.

## Exact PSD checks and witnesses

For H=A+iB, Hermitian symmetry gives A^T=A and B^T=-B. For z=x+iy,

    z*(H-lambda I)z =
    (x,y)^T [[A-lambda I,-B],[B,A-lambda I]] (x,y).

The real block matrix is symmetric; equivalence of PSD follows because
every real (x,y) represents a complex z. The checker applies the exact
rational Schur recursion of PR #500, including singular PSD matrices
and zero-pivot witnesses. A negative witness is independently evaluated
from the original complex upper triangle, without approximate eigenvalues.
The coefficient box is assumed independent; a box counterexample does
not refute a narrower correlated enclosure or the actual upstream matrix.

## Reproduction and limitations

    python3 -B -m unittest discover -s research -p test_hermitian_phase_interval_psd.py -v
    python3 -B research/hermitian_phase_interval_psd.py input.json

Input schema: navier_stokes.hermitian_phase_interval_psd.v1. Complete
upper-triangle entries [row,col,real lower,real upper,imag lower,imag upper],
canonical rational strings, dimension 1..4, rational threshold and
max_matrices 1..384. The full upper triangle is mandatory; non-real
diagonal boxes, reversed intervals, duplicates and missing entries fail.
CERTIFIED proves robust H >= threshold I (strictly positive threshold
implies PosDef). BOX_COUNTEREXAMPLE returns an actual endpoint matrix,
complex rational vector and negative shifted quadratic. INCONCLUSIVE
never accepts. Output records no upstream mapping or interval provenance.

The code covers normalized finite matrices only, not the entire
CellSystemCondition, arbitrary correlated uncertainty, polynomial cell
variation or the actual certificate. The matrix box must first be
constructed and proved to enclose the correct Lean-side operator.
