# Skew-sensitive refinement of the trace-free cubic gradient bound

## Theorem

For every real trace-free 3x3 matrix A, with symmetric part S=(A+A^T)/2,

    |<A^2,A>_F| <= |S|_F |A|_F^2 / sqrt(6).

This refines the isotropic estimate |<A^2,A>| <= |A|^3/sqrt(6): the cubic production is reduced in proportion to the fraction of the gradient carried by symmetric strain.

## Proof

Write A=S+Omega with S symmetric trace-free and Omega skew. In three dimensions choose w so Omega x=w cross x. Then Omega^2=ww^T-|w|^2 I and |Omega|_F^2=2|w|^2. Direct expansion gives

    <A^2,A>_F = tr(S^3) - w^T S w.

The sharp symmetric trace-free bounds are

    |tr(S^3)| <= |S|_F^3/sqrt(6),
    |w^T S w| <= sqrt(2/3) |S|_F |w|^2.

Therefore, writing x=|S|_F and q=|w|^2,

    |<A^2,A>| <= x^3/sqrt(6) + sqrt(2/3) x q
               = x (x^2+2q)/sqrt(6)
               = |S|_F |A|_F^2/sqrt(6).

The zero-strain case follows directly from the same identity. Equality in the nonzero case requires the symmetric extremizer and alignment of w with an extremal eigendirection compatible with equality in the triangle bound; the estimate is strict for generic nonzero skew part.

## Navier-Stokes use and limits

For A=grad u with div u=0, this is a pointwise bound on the cubic velocity-gradient contraction. It isolates the symmetric strain factor instead of bounding everything by |grad u|^3. Potential PDE use requires a separate space-time estimate for the strain factor and the remaining pressure/diffusion terms. This lemma alone proves neither regularity nor blow-up.

## Exact regression

The companion script checks the decomposition identity and the strengthened inequality on every trace-free 3x3 matrix with entries in {-1,0,1}, using exact rational arithmetic. The proof above supplies the continuum result.
