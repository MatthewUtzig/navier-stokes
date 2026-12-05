# B.41 signed projected interval margin

2026-12-05. Conditional reference result following
[B41_INTERVAL_POSITIVE_SUBSPACE_20261205.md](B41_INTERVAL_POSITIVE_SUBSPACE_20261205.md)
and [B41_ROBUST_PENALTY_CERTIFICATE_20261205.md](B41_ROBUST_PENALTY_CERTIFICATE_20261205.md).
It strictly strengthens the former sufficient test with the same basis and weights.
No actual upstream certificate or PDE theorem is verified here.

## Theorem

Assume H >= D - YY^T with D=diag(d_i)>0, n=a+b, and
Y=C+Delta, |Delta_ij|<=r_ij. All penalty coefficients must already
be included in this normalized inequality. Choose a rational n-by-k
candidate basis N with k>=a, 1<=k<=n, and positive rational w in R^k.

Set B=C^T N (signed), E=r^T |N| (nonnegative),
S=N^T D N - B^T B, and

    P = |B|^T E + E^T |B| + E^T E,
    p_i = (Pw)_i/w_i,
    M = S - diag(p).

If M is SPD, H is positive on the k-dimensional subspace im N,
uniformly over the interval box, and hence has at least k positive
eigenvalues.

Proof: write Z=Delta^T N, so |Z|<=E. The exact nominal penalty B^T B
must not be replaced by its entrywise absolute majorant. The remaining
symmetric error B^T Z+Z^T B+Z^T Z has entries bounded in absolute value
by P. For all z, weighted Young gives

    z^T (B^T Z+Z^T B+Z^T Z) z
      <= |z|^T P |z| <= sum_i p_i z_i^2.

Consequently z^T N^T H N z >= z^T M z. SPD implies N injective
and the positive-index claim follows by min-max. Exact positive LDL
pivots verify SPD without floating-point eigensolvers.

## Dominance over the earlier projected absolute-envelope test

The earlier projected interval test uses R=|B|+E and
M_old=N^T D N-diag((R^T R w)/w), with division componentwise.
For identical N,w,

    M - M_old = diag((|B|^T |B| w)/w) - B^T B >= 0.

The inequality is again weighted Young (applied to |B|^T |B|).
Thus every certificate passing the earlier test also passes this test.
At zero interval width E=0, the new test is exact for positivity
of the normalized lower form on the chosen subspace; no cancellation
is lost. Failure with nonzero width remains inconclusive.

Strict example: D=N=I_2, C=[[3/5,3/5],[3/5,-3/5]], all radii 1/100,
w=(1,1). Then S=(7/25)I, every entry of P is 121/5000,
and M=(579/2500)I. The old margin is negative: 1-4(61/100)^2.
No choice of positive w rescues the old bound here, since the
nonnegative Gram matrix has row sum 3721/2500 > 1; the largest
weighted row ratio is at least that row sum (choose a minimal w entry).
The new exact lower bound is strictly positive uniformly over all
16 interval corners (and indeed all interior points).

## Implementation and verification

Run python3 -B research/check_b41_signed_projected_margin.py.
The standalone checker uses exact rational arithmetic and computes
Pw=|B|^T(Ew)+E^T(|B|w)+E^T(Ew) without constructing P.
Nominal S and LDL require their usual finite matrix work.
Tests cover strict improvement, all 16 corners, zero radii with
signed cancellation, boundary rejection, dependent basis and
malformed inputs. No acceptance rules in the existing B.41 pack are
changed, and no Lean statement or upstream certificate mapping is
claimed. The local B.39/B.40 inequalities and actual pivot and column
enclosures are still necessary.
