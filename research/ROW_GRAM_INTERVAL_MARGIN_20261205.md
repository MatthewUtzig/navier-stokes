# Quantitative interval rowGram coercivity from a selected coefficient minor

Status: source-aligned sufficient reference certificate for one declared
Fourier-label block, not an actual Appendix B certificate. Extends
ROW_GRAM_RANK_EQUIVALENCE_20261205.md (PR #549) from point-valued rational
coefficients to complex interval coefficients and a positive lower eigenvalue.

## 1. Exact moment lower bound

On a valid rational cell K=[r0,r1] x [z0,z1], use the Lean CellBox
reference coordinates X,Y in [-1,1]. Set a=(r0+r1)/2, b=(r1-r0)/2,
d=(z1-z0)/2. For bidegree (m,n) define moments I_k=0 for odd k and
2/(k+1) for even k. The real symmetric one-dimensional matrices

    R_ij = a I_(i+j) + b I_(i+j+1),   Z_kl = I_(k+l)

are positive definite, by the same polynomial-identity argument as
PR #549 (a+bX>0 on the open interval, even when r0=0).
The tensor moment matrix of r dr dz is W=b d (R tensor Z).
For any complex coefficient vector c, c*Wc is the exact weighted
squared polynomial norm. Since R and Z are SPD, their inverses are
symmetric positive definite, and their spectral norms are at most
their induced infinity norms. Thus

    mu = b d / (||R^-1||_inf ||Z^-1||_inf) > 0
    W >= mu I.

This holds for all three vector components as well. All inverses
and row-sum norms are computed in rational arithmetic; no numerical
quadrature or approximate eigenvalue is used.

## 2. Interval minor lower bound

Let M be the rectangular complex coefficient matrix with N columns
(test fields) and rows (component,radial exponent,axial exponent).
The actual Gram is M* diag(W,W,W) M. Choose N distinct coefficient
rows, let V be the corresponding N-by-N minor, and supply a rational
complex approximate left inverse B.

For an independent rectangular enclosure of each entry of V, calculate
a rigorous bound q on ||I-BV||_inf in the complex max norm, using
exact rational interval arithmetic. Bound each complex modulus by
|Re|+|Im|, and let ell be the analogous computed upper bound on
||B||_inf. For q<1 and ell>0,

    ||V x||_2 >= ||V x||_inf
              >= (1-q)/ell ||x||_inf
              >= (1-q)/(sqrt(N) ell) ||x||_2.

Because V consists of distinct rows of M, ||M x||_2 >= ||V x||_2.
Consequently the checker certifies

    G >= gamma I, gamma = mu (1-q)^2 / (N ell^2) > 0.

The bound holds uniformly over the supplied interval coefficient box.
A supplied poor left inverse, or a poor minor, may be inconclusive;
it does not imply the Gram is singular. No interval provenance is
established. The selected rows are computed from declared coefficient
columns, not accepted as a separate matrix disconnected from them.

## 3. Source mapping and use

Lean Assembly.rowGram uses measure r dr dz and CellPoly.eval in
CellBox.refR/refZ coordinates. Under a complete normalized mapping,
this certificate gives an explicit lower bound for a label block.
The separate injective/onto row map and complete Fourier-label coverage
must still be checked, and a global rowGram bound is the minimum over
all nonempty blocks. No actual coefficient data from the unpublished
certificate are available.

## Reproduce

    python3 -B -m unittest discover -s research -p test_row_gram_interval_margin.py -v
    python3 -B research/row_gram_interval_margin.py input.json

Schema navier_stokes.row_gram_interval_margin.v1: cell rational endpoints,
label integer pair, degrees [m,n] <=6, columns (1..12 tests), each a sparse
array of [component,i,j,re_lo,re_hi,im_lo,im_hi], absent slots declared zero,
witness_rows array of distinct [component,i,j] of length N, left_inverse
N-by-N array of [re,im] rational entries. The checker bounds coefficient
terms to 512, strings to 48 characters and input to 64 KiB. CERTIFIED
returns the moment, squared singular-value and Gram lower bounds.
INCONCLUSIVE or REJECTED never accepts. It is not a proof of the full
CellSystemCondition or Navier-Stokes blow-up.
