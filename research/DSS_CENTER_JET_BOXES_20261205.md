# Periodic center-jet bounds for the DSS Gaussian gate

Status: exact conditional interval arithmetic, not verified PDE data. Extends
PRs #569, #594, #608 and #626. No live Moana changes or dispatch.

On each positive-duration cell of length h, use normalized time u in [0,1].
Supply exact rational polynomial c(u), polynomial approximations v(u) and
G(u) to U(c(s),s) and its spatial gradient, and uniform rational interval
error hypotheses for each entry. The center is an arbitrary exact C1
periodic test path, not a presumed characteristic. Physical derivative is
dc/du divided by h. Exact C0 and C1 periodic joins of c are required;
endpoint compatibility of velocity and gradient error boxes is necessary
for continuous periodic true data, but is not sufficient proof of it.

The derived drift is B=I/2+grad U(c(s),s), and the defect is
h_center=c/2+U(c(s),s)-c'. The latter may be nonzero.

## Whole-cell enclosures

For p(u)=sum_k a_k u^k of degree n, Bernstein coefficients are

    b_j=sum_(k<=j) a_k binom(j,k)/binom(n,k).

The Bernstein basis is nonnegative and sums to one, so min b_j <= p(u)
<= max b_j on the entire cell. Exact de Casteljau bisection gives this same
bound on each subcell. Add the supplied uniform error interval. For the
diagonal gradient entry, independently enclose the polynomial
-sum_(j!=i) G_jj and its summed error interval, using incompressibility
tr grad U=0. Intersect the two bounds before further interval trace
tightening. Forming the alternative polynomial before taking the hull
preserves correlations such as G_11+G_22=0. Empty intersections reject
inconsistent hypotheses. This is not a proof of incompressibility of the
underlying velocity; it uses incompressibility as a hypothesis.

## Center-defect energy

For a defect component with nominal polynomial p and error [l,u], put
g=p+(l+u)/2 and r=(u-l)/2. Pointwise, (p+error)^2 <= g^2+2r|g|+r^2.
If b are Bernstein coefficients of g, then on normalized time,

    mean |g| <= sum_j |b_j|/(n+1)
    mean g^2 = sum_ij b_i b_j binom(n,i) binom(n,j)
                / ((2n+1) binom(2n,i+j)).

The second identity integrates the product of two Bernstein basis
functions. Integrate this bound on each subcell, sum over components
and divide by the full period. The result bounds H=mean_s |h_center|^2
used in the center-defect debt. Exact zero-error data yield exact H.
Subdivision can reduce the absolute-value overestimate.

## Implementation and validation

The code emits bounded whole-cell ODE input for PR #626, the defect boxes,
the full period and a rational upper bound on H. Degree <=8, at most 64
output cells, split depth <=6. Eight local exact-rational unit tests
passed, including exact center derivative cancellation, joins across
unequal durations, trace correlation, error energy, malformed inputs
and full synthetic center-jet -> ODE -> Gramian composition.

Run: python3 -B research/test_dss_center_jet_boxes.py

All source verification, full PDE and dispatch flags stay false.
To use on an actual candidate, independently bound the velocity and
gradient errors uniformly along c, establish the PDE residual, control
the global nonlinear spatial remainder and weighted tails, and prove
the required stability/finite-energy reconstruction. The synthetic
zero center test is not a nonzero profile or a blow-up example.
