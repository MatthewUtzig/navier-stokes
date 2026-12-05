# Rational interval complex-node realification with weighted penalties

This implements a bounded local sufficient condition matching the algebra of
ComplexSignedSlackBound, CoordinateSlack and ComplexNodeRealBound in
lean/Breakdown/CertCell/CertificateStatements.lean and the coordinate
definitions in StatementDefs.lean. It is a reference check, not an upstream
certificate parser or proof that the actual node conditions hold.

## Local inequality

For Hermitian M,S, pivot set P, real pivot values delta, positive weights
w, nonnegative radii r, and complex column matrices Fp,Fm, set

    R = M-S-diag_P(delta)-Fp Fp*+Fm Fm*.

If w_i sum_j |R_ij|/w_j <= r_i, then

    R >= -diag(r).

Indeed, for any complex z, |z*Rz| <= sum_ij |R_ij||z_i||z_j|;
weighted Young's inequality gives the required diagonal bound, using
Hermitian symmetry. Dropping the nonnegative Fp Fp* gives

    M >= S-diag_{not P}(r)+diag_P(delta-r)-Fm Fm*.

For an exact coordinate matrix E with row z_j=y_a+i s_j y_b
(absent indices contribute zero), require s_j in {-1,1}, and distinct
real/imaginary indices on pivot rows. With nonnegative t,

    t Re(E* M E) >= t Re(E*(S-diag_{not P}(r)) E)
                    + diag(g) - sum_c t (a_c a_c^T + b_c b_c^T),

where g_k=t sum_{j in P owning k}(delta_j-r_j),
a_c+i b_c=E* f_c. The coordinate ownership sum includes repeated
coordinates from different rows; it is not a disjointness assumption.
The columns are retained with both real/imaginary labels, even when
zero or duplicate. Their factor stays an explicit rational weight,
not a rounded square root (see PR #588).

## Interval checker

The input has n_real, coords (triples [real index or null, imaginary
index or null, sign]), factor, input, base, pivots, pivot_value, weight,
radius, positive_columns and negative_columns. Real scalar intervals
are [lo,hi]; complex intervals are [real_interval,imag_interval].
Matrix boxes must pair conjugate entries and have exact real diagonals.

The checker bounds the absolute complex residual by an outward rational
square-root enclosure of the sum of squared component maxima. Perfect
rational squares are exact; otherwise round upward on the 2^-32 grid
using integer square root. The diagonal weight ratio is exactly one.
Every row upper cost must not exceed its radius lower endpoint.

It returns boxes for the actual real input/front expressions, lower
endpoints of the aggregate signed slack, split-column boxes, and
factor intervals. Therefore the returned local inequality holds for
every realization consistent with the enclosure; sign and factor
correlations may be forgotten, conservatively. Negative or zero
individual gains are permitted: a later global check must verify
strictly positive total slack on retained coordinates.

The Lean PassesComplexNodeEnclosure also requires comparison of the
actual real tree node input/front to these expressions (possibly with
error terms E,F), actual pivot identification, slack comparison and
injective column ownership. This local routine does NOT claim those
hypotheses. A later mixed-tree assembly must establish them before
using the global terminal test.

## Tests

python3 -B research/test_complex_node_weighted_realification.py

Non-square factor t=2, repeated coordinate ownership, outward
nonpoint column/factor, exact row-cost boundary, independent exact
complex quadratic/column-split identities, and input rejection.
No upstream data, Lean build, worker dispatch or native build.
