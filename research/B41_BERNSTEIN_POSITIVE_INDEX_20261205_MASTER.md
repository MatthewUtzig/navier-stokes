# Correlated Bernstein characteristic positive-index cover for B.41

Conditional reference theorem; no authentic Appendix B certificate, Lean
replay, or PDE blow-up verified. Base bdae9b5b1dd354a55daaa86f663e15e79689881c.
Combines the characteristic sign-count idea of B41_DESCARTES_INDEX_20261205.md,
the adaptive index cover, and BERNSTEIN_CHARACTERISTIC_PSD_20261205.md,
without treating a varying positive subspace as a common basis.

## Theorem

Let C(s) be a real symmetric n-by-n polynomial matrix on the compact
parameter square [0,1]^2 (or a finite-dimensional box). Its characteristic
polynomial P_s(t)=det(t I+C(s)) is monic and real-rooted. Its nonnegative
roots count exactly the nonpositive eigenvalues of C(s), with multiplicity.
For each parameter cell, bound each coefficient by the minimum and maximum
of its exact rational tensor Bernstein coefficients. The maximum of
Descartes sign variation (zeros removed) plus trailing zero count over
all allowed coefficient signs is a rigorous upper bound for that index.
A complete dyadic cover with bound <=b<n therefore proves that each
C(s) has at least n-b strictly positive eigenvalues. The positive
subspace may vary with s; coefficient correlations are preserved before
the final sign enclosure, unlike independent entry box propagation.

For B.41, if an independently verified normalized inequality
H(s)>=D-Y(s)Y(s)^T holds, with positive diagonal D, polynomial Y, and
0<tau<=1, apply the test to C(s)=tau D-Y(s)Y(s)^T. On the certified
positive subspace H(s)>(1-tau)D in strict quadratic-form order. Alternatively
apply it to tau I-Y(s)^T D^(-1)Y(s); since tau>0 the nonpositive
index of that column-space form equals the number of normalized
row Gram eigenvalues >=tau. The n-b dimensional conclusion then uses
the row dimension, not the column dimension. The basis-free terminal
metric theorem may consume this index under its separate state and
gauge hypotheses. The polynomial model, coefficient transformation,
signed-tree assembly and upstream normalization must be verified separately.

## Completeness of uncapped adaptive search, including coefficient zeros

Suppose the nonpositive index is <=b at every parameter point. Fix a
point, write its characteristic polynomial as P(t)=t^z R(t) with
R(0)!=0, and list R's coefficients in ascending order. Every internal
zero coefficient is isolated and has nonzero neighbors of opposite sign.
Indeed, starting at the nonzero constant, if r_j=0 and r_(j-1)!=0,
then f=R^(j-1) is real-rooted, f(0)!=0 and f'(0)=0. For its real
roots rho_i (none at 0), logarithmic differentiation yields
f''(0)/f(0)=-sum_i 1/rho_i^2<0. Hence r_(j+1) is nonzero and has
opposite sign to r_(j-1). Induction proves the assertion. The leading
coefficient is nonzero, and all derivatives used here have positive
degree.

Allow every internal zero coefficient to take an arbitrary sign.
Across each such gap the variation remains exactly one, independent
of that sign. The z trailing zero positions in descending order can
increase variation plus trailing zero count by at most z: each newly
nonzero coefficient adds at most one variation, and the trailing zeros
use only the remaining positions. Thus the maximum over ALL completions
of the original zero signs equals the exact nonpositive index, by
Descartes equality for real-rooted polynomials with zero roots counted
separately. This includes singular matrices and does not require shifting
the threshold or fixing a sign pattern for a coefficient that vanishes.

All nonzero coefficients at the chosen point retain their signs in a
neighborhood. Moreover, on shrinking dyadic boxes containing the point,
every Bernstein coefficient of a fixed polynomial converges to the
value there. To see this, restrict to the unit square by affine scaling:
all positive-degree power coefficients tend uniformly to zero on the
compact domain, and the constant coefficient tends to the value at the
point. The fixed-degree power-to-Bernstein linear map preserves constants
and is continuous. Eventually every nonzero coefficient's sign is fixed
throughout its Bernstein enclosure, while the zero signs can remain
arbitrary. The preceding completion lemma then makes the local test pass.
If the uncapped finitely branching subdivision tree failed to terminate,
an infinite nested branch would converge to a point, contradicting this
local result. Finite mathematical termination follows; the bounded
implementation can still return INCONCLUSIVE.

## Strict examples

C(x)=[[2x-1,4x(1-x)],[4x(1-x),1-2x]] has trace identically zero and
determinant -(2x-1)^2-16x^2(1-x)^2 strictly negative on [0,1].
Thus each realization has inertia (1,1,0). No common positive line
exists, since C(0)=-C(1). The characteristic cover proves the result
after subdivision despite the identically zero internal coefficient.
The root enclosure alone is insufficient.

A direct full-rank B.41 example takes D=I, tau=1, and columns of Y
equal to 2(1-x,x) and (1/2)(-x,1-x). Their squared norms are respectively
4 h and h/4, where h=(1-x)^2+x^2 lies in [1/2,1], and they are orthogonal.
The two eigenvalues of C have strict opposite signs throughout the
interval. The endpoints again forbid a common positive line.

## Reproduction and limits

    python3 -B research/test_b41_bernstein_positive_index.py

Standalone wrapper of the existing exact Bernstein/Descartes routines.
Input schema is navier_stokes.bernstein_positive_index.v1 with the
existing matrix-polynomial fields and an integer max_nonpositive.
Inherited bounds: dimension <=4, characteristic bidegrees <=12,
dyadic depth <=6 and visited cells <=256, canonical rational input
strings <=96 characters. Only a fully discharged cover is accepted;
no partial cover, floating point or worker admission is used. Tests
exercise exact inertia, zero-sign completions, singular and threshold
cases, correlated examples, malformed input and budget exhaustion.
Nonacceptance is inconclusive. No authentic numerical certificate
or unforced Navier-Stokes trajectory is instantiated.
