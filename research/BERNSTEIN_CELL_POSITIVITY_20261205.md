# Exact Bernstein cell positivity for rational Appendix B reference inputs

Status: mathematical reference lemma and bounded exact checker, not a replay
of the unpublished Alpöge–Buckmaster certificate. This is a supplementary
fork-owned diagnostic. No upstream field mapping or full certificate is claimed.

## Theorem

Let P(x,y)=sum c_ij x^i y^j have rational coefficients on [0,1]^2,
with bidegree at most (m,n). Set

    b_rs = sum_{i<=r,j<=s} c_ij C(r,i)/C(m,i) C(s,j)/C(n,j).

Then P is a linear combination of products of degree-m and degree-n
Bernstein basis functions with coefficients b_rs. In particular min b_rs
<= P <= max b_rs on the square, including its boundary.

Proof: the binomial identity
x^i = sum_{r=i}^m [C(r,i)/C(m,i)] C(m,r) x^r(1-x)^(m-r)
follows by factoring x^i and applying the binomial theorem at degree m-i.
Apply independently in y and sum the monomials. The basis weights are
nonnegative and sum to one. Thus the result is a convex-combination bound.

Dyadic subdivision preserves the exact polynomial. For one coordinate the
de Casteljau triangle starts from a_0,...,a_m and repeatedly replaces
adjacent pairs by their arithmetic means. Its left edge and reversed right
edge give the Bernstein coefficients of the restrictions to [0,1/2] and
[1/2,1], reparametrized to [0,1]. To see the identity, use the multi-affine
symmetric blossom of a Bernstein curve: its value on r copies of 1 and
m-r copies of 0 is a_r; replacing a copy by 1/2 averages the two values.
After k averaging steps the left edge is the blossom with k half-points
and m-k zeros, the reversed right edge with k ones and m-k half-points.
The same argument applies to the second coordinate. A finite quadtree
whose every leaf has all coefficients >= L proves P >= L globally.
A corner coefficient below L is an exact counterexample at that corner.

## Strict-margin completeness of the unbounded subdivision method

Suppose P >= L + mu on the square, mu>0. On a dyadic subcell with lower
corner (a,b) and side h, expand P(a+hX,b+hY)=sum d_pq X^p Y^q.
The constant is P(a,b), and

    sum_{p+q>=1} |d_pq| <= h C,
    C = sum_{i,j} |c_ij| (2^(i+j)-1).

Indeed each nonconstant local term carries h^(p+q)<=h, and the other
powers of a,b lie in [0,1]. Sum the absolute binomial coefficients, omitting
the constant term. Each Bernstein conversion multiplier belongs to [0,1].
Thus every subcell Bernstein coefficient is at least P(a,b)-h C >= L+mu-h C.
Any depth with 2^(-depth) C <= mu suffices (C=0 is immediate).

This proves finite termination in the ideal unbounded strict-margin case,
not under arbitrary resource caps. At zero margin the sufficient test may
remain inconclusive, and that is not a refutation. If P<L somewhere,
continuity and density of dyadic corners supply an exact counterexample
in the unbounded method. The implementation returns INCONCLUSIVE when
its depth or cell budget prevents a decision.

## Why this matters

The existing exact polynomial trace checker addresses equality of spline
interfaces; local inequality verification remains a distinct obligation.
For a rational polynomial inequality on a normalized rectangular cell,
this method avoids binary64 conversion, point-sampling false acceptance,
and ambiguous comparison of overlapping interval endpoints. A positive
polynomial can have a negative coarse Bernstein coefficient, so subdivision
is essential. Example: (x-1/2)^2+1/16 has coefficients 5/16,-3/16,5/16;
one dyadic subdivision certifies the true lower bound 1/16.

The checker does not establish that the actual Appendix B inequalities
reduce to these polynomial forms. Rational chart transformations,
denominator signs, interval/transcendental coefficient enclosures, matrix
inequalities, field identity and complete cell coverage need independent
proof. No absent upstream certificate is assumed.

## Reproduction

    python3 -B -m unittest discover -s research -p test_bernstein_cell_bound.py -v
    python3 -B research/bernstein_cell_bound.py input.json

Example normalized input:
    {"schema":"navier_stokes.bernstein_cell_bound.v1",
     "terms":[[2,0,"1"],[1,0,"-1"],[0,0,"5/16"]],
     "threshold":"1/16","max_depth":4,"max_cells":256}

Input is bounded to 64 KiB, degree 12 per coordinate, depth 8, at most
1024 visited cells, canonical rational strings of at most 96 characters.
Only CERTIFIED returns exit 0; counterexample or inconclusive returns 1;
malformed input returns 2. The lower bound is recomputed, not trusted from
the input. The checker records neither upstream mapping nor full proof
verification. Independent mathematical review and integration with the real
certificate are still required.
