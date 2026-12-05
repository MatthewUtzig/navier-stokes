# Scalable exact Hermitian interval coercivity by diagonal uncertainty load

Classification: sufficient exact-rational reference criterion, not an actual
certificate replay. Complements the complete small-dimensional phase-order
test of PR #528. Lean CellLayerChallenge.lean contains 12-dimensional
complex local matrices (CellCalculus localMatrix), as well as complex
PosDef/PosSemidef matrix conditions in Assembly.RowConditions and
Assembly.EliminationConditions. This tool handles normalized matrices up
to dimension 16; it does not establish the Lean-field crosswalk.

## Two PSD gates

For a Hermitian interval box H, choose H0 to have every diagonal at its
lower endpoint and every off-diagonal at its complex rectangle midpoint.
For i<j let r_ij>=sqrt(a_ij^2+b_ij^2), where a,b are the real/imaginary
half-widths. Let R be symmetric with these entries and zero diagonal.
The default r=a+b is rational; tighter rational candidates are accepted
only after the exact squared inequality is checked.

For any z, each diagonal difference H-H0 is nonnegative, and

    z*(H-H0)z >= -|z|^T R |z|.

Indeed each conjugate off-diagonal pair has magnitude bounded by
2 r_ij |z_i| |z_j|. Thus if a nonnegative real diagonal D satisfies

    D-R is real PSD,
    H0-lambda I-D is Hermitian PSD,

then z*(H-lambda I)z >= 0 for every z and every H in the box. The
test remains sufficient if the true family is correlated but enclosed
by this box. It cannot validate that enclosure's provenance.

## Automatic weighted loads and explicit loads

For any strictly positive rational vector w, define
d_i=(R w)_i/w_i. Then D=diag(d) automatically satisfies D-R PSD:
for all real a,

    a^T(D-R)a =
      sum_{i<j} r_ij (sqrt(w_j/w_i) a_i - sqrt(w_i/w_j) a_j)^2 >= 0.

No square roots are computed by the checker. It verifies both PSD
gates by exact rational Schur recursion, using realification from
PR #528 for the Hermitian gate. The default w=1 gives row-sum loads.
Alternatively, an explicit nonnegative rational diagonal load may
be supplied and independently checked by the same two PSD gates.

Example: H0=diag(1/4,4), real off-diagonal in [-1,1].
Unweighted row loads (1,1) fail. Choosing w=(4,1) yields D=(1/4,4),
which passes both gates, even at the singular boundary. Thus the
weighted test improves on a uniform uncertainty bound. In dimension
12 the two PSD checks use a 12x12 real comparison matrix and a 24x24
realification, rather than 4^11*11! phase/order sectors.

The number of exact rational arithmetic operations in the PSD
decisions scales cubically in n; this is not a bit-complexity or
runtime guarantee. Failure of a sufficient bound is INCONCLUSIVE.
Only if the actual admissible H0 has a negative quadratic form is
BOX_COUNTEREXAMPLE reported. The explicit complex rational witness
is independently evaluated from H0.

## Reproduction

    python3 -B -m unittest discover -s research -p test_hermitian_interval_diagonal_load.py -v
    python3 -B research/hermitian_interval_diagonal_load.py input.json

Schema navier_stokes.hermitian_interval_diagonal_load.v1:
dimension 1..16, complete upper triangle entries
[row,col,re_lo,re_hi,im_lo,im_hi,radius_upper_or_null],
rational threshold, weights (null or positive rational vector),
diagonal_load (null or nonnegative rational vector). At most one of
weights and diagonal_load may be non-null. Rational strings are
canonical and <=48 characters; JSON input <=64 KiB. Diagonal imag
intervals must be zero; diagonal radius upper is null or zero.
Only CERTIFIED returns exit 0. Rejection or INCONCLUSIVE never
authorizes any certificate. No actual local matrix inequality,
polynomial cell variation, integral enclosure, or blow-up theorem
has been instantiated by this reference tool.
