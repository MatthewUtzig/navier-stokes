# Exact chart weight predicates and Bernstein nonnegativity

**Dependency:** PR #484 (full polynomial joins), Lean CellLayerChallenge.lean
at upstream ad53419de079eb8f95f60313473374624a348546.
**Scope:** real-rational normalized reference, not actual certificate data.

## Formal predicates covered

From IsWeightValues, selected individual scalar conditions are:

| Field | Join order | Decay | Shape | Nonnegative |
| --- | --- | --- | --- | --- |
| strain | 2 | 0 | IsConstantCore | required |
| vorticity | 2 | 0 | IsConstantCore | not required by this predicate |
| eps | 0 | 1 | IsFlatAtOrigin | required |
| mu | 0 | 2 | IsFlatAtOrigin | required |

This tool enforces the table instead of trusting an input join order or
nonnegativity flag. It reuses the complete polynomial join checker.

For a positive central radius that occurs in the common t mesh, enumerate
every cell with right t endpoint <= radius, on both halves. IsConstantCore
is equivalent to all those polynomials having no nonzero nonconstant
coefficients and the same constant coefficient. The mesh condition
guarantees this set is nonempty. For IsFlatAtOrigin the same statement
holds for the t=0 trace polynomials on the first t row, for every x cell
in both halves. These are exact identities over the rational subset.

## Sound nonnegativity proof

On a rectangle [a,b] x [c,d], substitute t=a+(b-a)s, x=c+(d-c)z
with s,z in [0,1]. For degree n and 0<=i<=n,

    (a+(b-a)s)^i = sum_{k=0}^n A[k,i] B_{k,n}(s)

where B_{k,n}(s)=binom(n,k)s^k(1-s)^(n-k) and

    A[k,i]=sum_{r=0}^{min(i,k)}
      binom(i,r) a^(i-r)(b-a)^r binom(k,r)/binom(n,r).

Indeed s^r=sum_k binom(k,r)/binom(n,r) B_{k,n}(s), by the binomial
identity and partition of unity, and expansion gives A. Use X[l,j]
for [c,d] analogously. The tensor coefficient for P(t,x)=sum c_ij t^i x^j
is beta[k,l]=sum_ij A[k,i] X[l,j] c_ij, implemented as two exact transforms.

Since every Bernstein basis function is nonnegative and the tensor basis
sums to one, the polynomial value lies in the closed interval
[min beta,max beta]. A nonnegative minimum proves nonnegativity on the
entire rectangle. The four corner coefficients are actual point values;
a negative corner is a genuine counterexample for that piece, not a
rounding artifact. A negative noncorner coefficient alone is NOT proof of
a negative value. The checker optionally splits each unresolved rectangle
into two equal rational subrectangles, alternating t and x axes, and accepts
only if all leaves pass. The union of leaf boxes is the original cell.
Closed-cell coverage implies HasNonnegValues for either boundary cell
selection convention. A negative corner of a continuous polynomial on a
nondegenerate cell also gives a negative value inside that cell.

Example: (t-1/2)^2 has degree-two Bernstein coefficients
(1/4,-1/4,1/4) on [0,1]. One t split gives (1/4,0,0) and (0,0,1/4).
The certificate proves the nonnegative polynomial without false rejection
at that resolution. Failure at a finite subdivision cap remains unresolved
unless a genuinely negative value is found.

## Run and limitations

    python3 -B research/spline_weight_predicates_audit.py weight.json
    python3 -B -m unittest discover -s research -p test_spline_weight_predicates_audit.py -v

Input keys:
- schema = navier_stokes.spline_weight_predicates.v1
- kind in strain/vorticity/eps/mu; decay exact integer
- central_radius canonical rational string for core fields, null for flat
- max_subdivision_depth integer 0..4
- chart = complete normalized chart of PR #484

Bounds: original checker budgets, Bernstein degree <=8 per variable and
at most 2048 total box checks. Larger/unresolved inputs fail closed; these
implementation limits are not Lean hypotheses. The Bernstein test is sound
but incomplete for general nonnegative polynomials (especially zeros).
The tool does not establish IsChartParams, class/mirror identity,
positive step data, all field counts, physical-coordinate regularity,
Lipschitz constants, the actual upstream mapping, or any blow-up theorem.
Reports explicitly mark upstream_mapping_verified=false and
full_certificate_verified=false.
